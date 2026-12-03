"""Run the thesis cases against the existing and separately copied RC1 executable."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import runpy
import sys
import zlib

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from keygen import generate_hybrid_key_pair
from utils import parse_signature_pair
from vault import create_vault
from vault_crypto import unseal_key_pair
from verify import verify_bytes


def write_pdf(path, pages, *, image=False):
    page_ids = [4 + 2 * i for i in range(pages)]
    objects = [
        b'<< /Type /Catalog /Pages 2 0 R >>',
        f'<< /Type /Pages /Count {pages} /Kids [{ " ".join(f"{i} 0 R" for i in page_ids)}] >>'.encode('ascii'),
        b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
    ]
    image_id = 4 + 2 * pages
    for index, page_id in enumerate(page_ids, start=1):
        resource = f' /XObject << /Im0 {image_id} 0 R >>' if image else ''
        objects.append(
            f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] '
            f'/Resources << /Font << /F1 3 0 R >>{resource} >> /Contents {page_id+1} 0 R >>'.encode('ascii')
        )
        label = 'Generated image fixture' if image else 'Generated text fixture'
        stream = f'BT /F1 20 Tf 72 700 Td ({label} - page {index} of {pages}) Tj ET\n'.encode('ascii')
        if image:
            stream += b'q 336 0 0 224 72 412 cm /Im0 Do Q\n'
        objects.append(f'<< /Length {len(stream)} >>\nstream\n'.encode('ascii') + stream + b'endstream')
    if image:
        image_bytes = bytearray()
        for row in range(64):
            for col in range(96):
                image_bytes.extend((60 + col, 85 + row * 2, 85 if (row // 8 + col // 8) % 2 else 190))
        compressed = zlib.compress(image_bytes)
        objects.append(
            b'<< /Type /XObject /Subtype /Image /Width 96 /Height 64 '
            b'/ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /FlateDecode '
            + f'/Length {len(compressed)} >>\nstream\n'.encode('ascii')
            + compressed + b'\nendstream'
        )
    data = bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n')
    offsets = []
    for number, obj in enumerate(objects, start=1):
        offsets.append(len(data))
        data.extend(f'{number} 0 obj\n'.encode('ascii') + obj + b'\nendobj\n')
    xref = len(data)
    data.extend(f'xref\n0 {len(offsets) + 1}\n0000000000 65535 f \n'.encode('ascii'))
    for offset in offsets:
        data.extend(f'{offset:010d} 00000 n \n'.encode('ascii'))
    data.extend(
        f'trailer\n<< /Size {len(offsets)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n'.encode('ascii')
    )
    with path.open('xb') as stream:
        stream.write(data)


def public_pair(vault, password):
    data = vault.read_bytes()
    authenticated = unseal_key_pair(data, password)
    pair = authenticated.key_pair
    assert authenticated.metadata.key_id == pair.key_id
    assert len(data) == 2416
    assert pair.ed25519_private_seed not in data
    assert pair.falcon_private_key not in data
    return pair.public_keys


def verify_independent(path, keys, expected):
    result = verify_bytes(path.read_bytes(), keys.ed25519_public_key, keys.falcon_public_key)
    assert len(result) == 11 and result[0] is expected


def run_main(args, native):
    kind = native['ControlType']
    selection = native['SelectionItemPattern']
    unavailable = native['ElementNotAvailableException']

    class DesktopProbe(native['Probe']):
        def wait(self, action, timeout=25):
            def read_current_state():
                try:
                    return action()
                except unavailable:
                    # A native picker can close while UIA is reading its title.
                    return None

            return super().wait(read_current_state, timeout)

    probe = DesktopProbe(args.bundle, args.documents, args.screenshots)
    work, shots = args.documents, args.screenshots
    work.mkdir()
    case_log = shots.parent / 'desktop-cases.jsonl'
    if case_log.exists() or any(shots.iterdir()):
        raise FileExistsError('Use fresh test output paths.')
    vault, alternate = work / 'vault-a.hvault', work / 'vault-b.hvault'
    unsigned, signed, altered = (work / name for name in ('sample.pdf', 'signed-sample.pdf', 'changed-sample.pdf'))
    unsigned.write_bytes((ROOT / 'demo_assets/sample-unsigned.pdf').read_bytes())
    source_bytes = unsigned.read_bytes()
    records = []
    current = 'startup'

    def mark(case, screenshot=None, **fields):
        if screenshot:
            probe.capture(screenshot)
        record = {'test': case, 'status': 'PASS',
                  'method': 'automated packaged RC1 with native Windows dialogs',
                  'screenshot': screenshot, **fields}
        records.append(record)
        with case_log.open('a', encoding='ascii') as stream:
            stream.write(json.dumps(record, ensure_ascii=True) + '\n')
        print(case, 'PASS', flush=True)

    def light():
        probe.go('Settings')
        radio = probe.wait(lambda: probe.find('Light', kind.RadioButton))
        radio.GetCurrentPattern(selection.Pattern).Select()
        probe.wait(lambda: probe.find('Light', kind.RadioButton).GetCurrentPattern(
            selection.Pattern).Current.IsSelected)

    def lock():
        probe.stage = 'lock vault and confirm page state'
        if not probe.present('Manage your signing keys'):
            probe.go('Key Vault')

        def idle_unlocked():
            return (probe.find('Refresh status', kind.Button, enabled=True) and
                    probe.find('Lock Vault', kind.Button, enabled=True) and probe.present('Unlocked'))

        def locked():
            return (probe.find('Unlock Vault', kind.Button, enabled=True) and
                    probe.present('Locked') and not probe.find('Lock Vault', kind.Button, enabled=True))

        probe.wait(idle_unlocked)
        probe.click('Lock Vault')
        try:
            probe.wait(locked, timeout=4)
        except AssertionError:
            # At most one repeat, only if the same process still shows an idle unlocked vault.
            if not probe.process or probe.process.poll() is not None or not idle_unlocked():
                raise
            print('Retry click: idle unlocked vault after first action', flush=True)
            probe.click('Lock Vault')
            probe.wait(locked)

    def expect_key_id(expected):
        if not probe.present(expected):
            assert probe.key_id() == expected

    def ready_for_file():
        probe.go('Sign Document')
        if probe.find('Start another signing operation', kind.Button, enabled=True):
            probe.click('Start another signing operation')
        if not probe.find('Choose PDF', kind.Button, enabled=True) and probe.find('Back', kind.Button, enabled=True):
            probe.click('Back')
        probe.click('Choose PDF')

    def select_source(path):
        ready_for_file()
        probe.file('Choose unsigned PDF', path)

    def reject_signing_while_locked():
        select_source(unsigned)
        review = probe.wait(lambda: probe.find('Continue to review', kind.Button))
        submit = probe.wait(lambda: probe.find('Sign PDF', kind.Button))
        assert not review.Current.IsEnabled and not submit.Current.IsEnabled
        assert probe.find('Unlock Vault', kind.Button, enabled=True)

    def sign_here(path, output):
        select_source(path)
        probe.click('Continue to review')
        probe.click('Sign PDF')
        probe.file('Save signed PDF', output, saving=True)
        probe.wait(lambda: output.is_file() and probe.present('Signed PDF saved'))
        assert probe.present('Both signatures verified')

    try:
        probe.start()
        light()
        probe.go('Dashboard')
        probe.capture('dashboard.png')

        current = 'KT01'
        probe.create_vault(vault)
        key_a = public_pair(vault, probe.password)
        mark(current, 'KT01-vault-created.png', vault_bytes=vault.stat().st_size,
             state='Locked', encrypted_roundtrip=True, private_keys_not_present_as_plaintext=True)

        current = 'KT02'
        probe.unlock(vault)
        expect_key_id(key_a.key_id)
        lock()
        probe.unlock(vault)
        expect_key_id(key_a.key_id)
        mark(current, 'KT02-vault-unlocked.png', same_hybrid_key_id=True)

        current = 'KT03'
        lock()
        before = sha256(vault.read_bytes()).hexdigest()
        probe.click('Unlock Vault')
        probe.file('Open encrypted vault', vault)
        probe.password_dialog(wrong=True)
        message = 'Check the password and try again. A damaged vault can also prevent unlocking.'
        probe.wait(lambda: probe.present(message))
        assert probe.find('Unlock Vault', kind.Button, enabled=True)
        assert probe.present('Locked')
        probe.capture('KT03-wrong-password.png')
        reject_signing_while_locked()
        assert sha256(vault.read_bytes()).hexdigest() == before
        records.append({'test': current, 'status': 'PASS',
                        'method': 'automated packaged RC1 with native Windows dialogs',
                        'screenshot': 'KT03-wrong-password.png', 'message': message,
                        'signing_blocked_for_selected_pdf': True, 'vault_sha256_preserved': True})
        with case_log.open('a', encoding='ascii') as stream:
            stream.write(json.dumps(records[-1]) + '\n')
        print(current, 'PASS', flush=True)
        probe.go('Key Vault')
        probe.unlock(vault)

        current = 'KT04'
        sign_here(unsigned, signed)
        assert unsigned.read_bytes() == source_bytes and signed.read_bytes().startswith(source_bytes)
        verify_independent(signed, key_a, True)
        mark(current, 'KT04-signed.png', original_preserved=True,
             independently_verified=True, output_size=signed.stat().st_size)

        current = 'KT05'
        probe.verify(signed, 'VALID', authenticated=True)
        mark(current, 'KT05-valid.png', result='HYBRID VALID')

        current = 'KT06'
        original_pdf = signed.read_bytes()
        pair = parse_signature_pair(original_pdf)
        assert source_bytes.count(b'APPROVED') == 1
        offset = source_bytes.index(b'APPROVED')
        assert offset + 8 < min(pair.ed25519.gap_start, pair.falcon.gap_start)
        altered_bytes = original_pdf[:offset] + b'REJECTED' + original_pdf[offset + 8:]
        assert parse_signature_pair(altered_bytes) == pair
        assert original_pdf[pair.ed25519.marker_start:] == altered_bytes[pair.ed25519.marker_start:]
        altered.write_bytes(altered_bytes)
        probe.verify(altered, 'INVALID', authenticated=True)
        verify_independent(altered, key_a, False)
        mark(current, 'KT06-tampered.png', result='HYBRID INVALID', changed_start=offset,
             changed_span_bytes=8, both_signature_containers_preserved=True)

        current = 'KT07'
        create_vault(alternate, generate_hybrid_key_pair(), probe.password)
        key_b = public_pair(alternate, probe.password)
        assert key_a.ed25519_public_key != key_b.ed25519_public_key
        assert key_a.falcon_public_key != key_b.falcon_public_key
        probe.go('Verify Signature')
        probe.click('Choose signed PDF')
        probe.file('Choose signed PDF', signed)
        probe.click('Choose encrypted vault')
        probe.file('Open encrypted vault', alternate)
        probe.wait(lambda: probe.present('UNAUTHENTICATED'))
        assert probe.modal('Unlock encrypted vault') is None
        probe.click('Verify PDF')
        probe.wait(lambda: probe.present('HYBRID INVALID'))
        verify_independent(signed, key_b, False)
        mark(current, 'KT07-wrong-key.png', result='HYBRID INVALID', both_public_keys_differ=True)

        current = 'KT08'
        lock()
        reject_signing_while_locked()
        old_pid = probe.process.pid
        probe.stop()
        probe.start()
        assert old_pid != probe.process.pid
        light()
        probe.go('Key Vault')
        probe.unlock(vault)
        expect_key_id(key_a.key_id)
        probe.capture('KT08-recovered.png')
        probe.verify(signed, 'VALID', authenticated=True)
        records.append({'test': current, 'status': 'PASS',
                        'method': 'automated packaged RC1 with native Windows dialogs',
                        'screenshot': 'KT08-recovered.png', 'new_process': True,
                        'same_hybrid_key_id': True, 'signed_before_restart_verified': True,
                        'signing_blocked_when_locked': True})
        with case_log.open('a', encoding='ascii') as stream:
            stream.write(json.dumps(records[-1]) + '\n')
        print(current, 'PASS', flush=True)

        current = 'KT09'
        probe.verify(unsigned, 'INVALID', authenticated=True)
        verify_independent(unsigned, key_a, False)
        mark(current, 'KT09-unsigned.png', result='HYBRID INVALID')

        current = 'KT12'
        structures = []
        for name, pages, image in (('text-single', 1, False), ('text-multi', 3, False), ('image', 1, True)):
            original = work / f'{name}.pdf'
            output = work / f'{name}-signed.pdf'
            write_pdf(original, pages, image=image)
            original_bytes = original.read_bytes()
            sign_here(original, output)
            probe.verify(output, 'VALID', authenticated=True)
            verify_independent(output, key_a, True)
            assert original.read_bytes() == original_bytes and output.read_bytes().startswith(original_bytes)
            structures.append({'original': original.name, 'signed': output.name, 'pages_expected': pages,
                               'contains_image': image, 'original_bytes': len(original_bytes),
                               'signed_bytes': output.stat().st_size, 'original_preserved': True,
                               'native_valid': True, 'independent_valid': True})
        mark(current, 'KT12-image-valid.png', pdfs=structures)
        probe.stop()
        return records
    except Exception as error:
        print('Stopped at', current, '| driver stage', probe.stage, flush=True)
        if probe.process and probe.process.poll() is None and hasattr(probe, 'window'):
            try:
                probe.capture(f'diagnostic-{current}.png')
            except Exception as capture_error:
                error.add_note(f'Diagnostic capture failed: {type(capture_error).__name__}')
            try:
                probe.stop()
            except Exception as close_error:
                error.add_note(f'Closing the disposable app failed: {type(close_error).__name__}')
                if probe.process.poll() is None:
                    probe.process.kill()
                    probe.process.wait(timeout=10)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('driver', 'bundle', 'documents', 'screenshots'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    assert all(p.is_absolute() for p in (args.driver, args.bundle, args.documents, args.screenshots))
    results = run_main(args, runpy.run_path(str(args.driver)))
    print(json.dumps(results, indent=2, ensure_ascii=True))


if __name__ == '__main__':
    main()

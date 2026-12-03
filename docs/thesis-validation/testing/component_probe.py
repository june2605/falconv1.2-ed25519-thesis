"""Measure component outcomes with public data from disposable desktop fixtures."""

import argparse
from hashlib import shake_256
from itertools import product
import json
from pathlib import Path
import sys
from unittest.mock import patch

from nacl.exceptions import BadSignatureError
from nacl.signing import VerifyKey
from pqcrypto.sign import falcon_512

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from utils import SignatureFormatError, parse_signature_pair
from vault_format import parse_vault
import verify


def covered_bytes(data, container):
    offset_a, length_a, offset_b, length_b = container.byte_range
    return data[offset_a:offset_a + length_a] + data[offset_b:offset_b + length_b]


def signature(data, container):
    start = container.contents_start
    return bytes.fromhex(data[start:start + container.signature_length].decode('ascii'))


def observed_verification(document, public_ed, public_falcon):
    events = []

    class ObservedEd25519:
        def __init__(self, public_key):
            self.key = VerifyKey(public_key)

        def verify(self, message, signed):
            try:
                result = self.key.verify(message, signed)
            except BadSignatureError:
                events.append(('ed25519', False))
                raise
            events.append(('ed25519', True))
            return result

    native_falcon = falcon_512.verify

    def observe_falcon(public_key, message, signed):
        try:
            result = native_falcon(public_key, message, signed)
        except (ValueError, TypeError):
            events.append(('falcon_512', False))
            raise
        events.append(('falcon_512', result is True))
        return result

    with patch.object(verify, 'VerifyKey', ObservedEd25519), \
            patch.object(falcon_512, 'verify', observe_falcon):
        result = verify.verify_bytes(document, public_ed, public_falcon)
    assert len(result) == 11 and type(result[0]) is bool
    return result[0], dict(events), [name for name, _ in events]


def assess(document, public_ed, public_falcon):
    try:
        pair = parse_signature_pair(document)
    except SignatureFormatError as error:
        result, observations, order = observed_verification(document, public_ed, public_falcon)
        assert not result and not observations and not order
        return {'structure': error.code, 'ed25519': None, 'falcon_512': None,
                'hybrid': False, 'native_call_order': []}

    ed_input = covered_bytes(document, pair.ed25519)
    falcon_input = shake_256(covered_bytes(document, pair.falcon)).digest(64)
    assert ed_input == verify.compute_sha512_digest_for_byte_range(document, pair.ed25519.byte_range)
    assert falcon_input == verify.compute_shake256_digest_for_byte_range(document, pair.falcon.byte_range)
    try:
        VerifyKey(public_ed).verify(ed_input, signature(document, pair.ed25519))
        ed_ok = True
    except BadSignatureError:
        ed_ok = False
    falcon_ok = falcon_512.verify(public_falcon, falcon_input, signature(document, pair.falcon)) is True
    result, observations, order = observed_verification(document, public_ed, public_falcon)
    assert order == ['ed25519', 'falcon_512']
    assert observations == {'ed25519': ed_ok, 'falcon_512': falcon_ok}
    assert result is (ed_ok and falcon_ok)
    return {'structure': 'accepted', 'ed25519': ed_ok, 'falcon_512': falcon_ok,
            'hybrid': result, 'native_call_order': order}


def run(signed, unsigned, original_public, alternate_public):
    assert original_public.ed25519_public_key != alternate_public.ed25519_public_key
    assert original_public.falcon_public_key != alternate_public.falcon_public_key
    assert signed[:len(unsigned)] == unsigned
    records = []
    for ed_ok, falcon_ok in product((True, False), repeat=2):
        ed = original_public if ed_ok else alternate_public
        falcon = original_public if falcon_ok else alternate_public
        case = assess(signed, ed.ed25519_public_key, falcon.falcon_public_key)
        assert (case['ed25519'], case['falcon_512']) == (ed_ok, falcon_ok)
        records.append({'matching_ed25519': ed_ok, 'matching_falcon_512': falcon_ok, **case})

    public = original_public.ed25519_public_key, original_public.falcon_public_key
    structural = assess(unsigned, *public)
    assert structural['structure'] == 'pair.markers'
    pair = parse_signature_pair(signed)
    ed, falcon = pair.ed25519, pair.falcon
    assert len(unsigned) <= ed.marker_start < ed.marker_end == falcon.marker_start
    assert ed.marker_end <= falcon.gap_start and falcon.marker_end == len(signed)
    start = ed.contents_start
    changed_character = b'1' if signed[start:start + 1] == b'0' else b'0'
    changed = signed[:start] + changed_character + signed[start + 1:]
    assert len(signed) == len(changed)
    assert parse_signature_pair(changed) == pair
    assert covered_bytes(signed, ed) == covered_bytes(changed, ed)
    assert signature(signed, falcon) == signature(changed, falcon)
    before_hash = shake_256(covered_bytes(signed, falcon)).digest(64)
    after_hash = shake_256(covered_bytes(changed, falcon)).digest(64)
    assert before_hash != after_hash
    linked_pair = assess(changed, *public)
    assert linked_pair['ed25519'] is linked_pair['falcon_512'] is linked_pair['hybrid'] is False
    return {
        'key_matrix': records,
        'missing_containers': structural,
        'ed25519_container_control': {
            'changed_byte_offset': start,
            'ed25519_message_unchanged': True,
            'falcon_native_signature_unchanged': True,
            'falcon_prehash_changed': True,
            'falcon_prehash_bytes': len(after_hash),
            **linked_pair,
        },
        'sample_layout': {
            'original_bytes': len(unsigned),
            'signed_bytes': len(signed),
            'ed25519': {'range': ed.byte_range, 'gap': [ed.gap_start, ed.gap_end],
                        'end': ed.marker_end, 'native_signature_bytes': ed.signature_length // 2},
            'falcon_512': {'range': falcon.byte_range, 'gap': [falcon.gap_start, falcon.gap_end],
                           'end': falcon.marker_end, 'native_signature_bytes': falcon.signature_length // 2},
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('signed', 'unsigned', 'original_vault', 'alternate_vault'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    data = run(args.signed.read_bytes(), args.unsigned.read_bytes(),
               parse_vault(args.original_vault.read_bytes()).metadata.public_keys,
               parse_vault(args.alternate_vault.read_bytes()).metadata.public_keys)
    print(json.dumps(data, indent=2, ensure_ascii=True))


if __name__ == '__main__':
    main()

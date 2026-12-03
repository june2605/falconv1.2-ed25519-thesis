"""Render and compare all pages in the three generated desktop test pairs."""

import argparse
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageChops


def render(pdf, directory):
    result = subprocess.run(
        ['powershell.exe', '-NoProfile', '-File', str(Path(__file__).with_name('render-fixture.ps1').resolve()),
         '-Pdf', str(pdf), '-Output', str(directory)],
        check=True, capture_output=True, text=True, timeout=90,
    )
    metadata = json.loads(result.stdout)
    pages = [directory / f'page-{index:02}.png' for index in range(1, metadata['Pages'] + 1)]
    assert set(directory.glob('*.png')) == set(pages)
    return pages


def compare(source, signed, render_root, expected_pages):
    original_pages = render(source, render_root / source.stem)
    signed_pages = render(signed, render_root / signed.stem)
    assert len(original_pages) == len(signed_pages) == expected_pages
    dimensions = []
    for left, right in zip(original_pages, signed_pages, strict=True):
        with Image.open(left) as original, Image.open(right) as candidate:
            before, after = original.convert('RGB'), candidate.convert('RGB')
            assert before.size == after.size
            assert any(lo < hi for lo, hi in before.getextrema()), 'Blank page'
            assert ImageChops.difference(before, after).getbbox() is None, 'Page pixels changed'
            dimensions.append(list(before.size))
    unsigned_data, signed_data = source.read_bytes(), signed.read_bytes()
    assert signed_data.startswith(unsigned_data)
    return {'original': source.name, 'signed': signed.name, 'pages': expected_pages,
            'original_bytes': len(unsigned_data), 'signed_bytes': len(signed_data),
            'added_bytes': len(signed_data) - len(unsigned_data), 'page_pixels_identical': True,
            'rendered_dimensions': dimensions}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('documents', type=Path)
    parser.add_argument('render_root', type=Path)
    args = parser.parse_args()
    args.render_root.mkdir()
    records = [compare(args.documents.resolve() / f'{stem}.pdf',
                       args.documents.resolve() / f'{stem}-signed.pdf',
                       args.render_root.resolve(), pages)
               for stem, pages in (('text-single', 1), ('text-multi', 3), ('image', 1))]
    print(json.dumps({'reader': 'Windows.Data.Pdf', 'pdfs': records}, indent=2))


if __name__ == '__main__':
    main()

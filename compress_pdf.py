"""Losslessly deduplicate a compiled atlas while preserving native PDF controls.

Usage: python compress_pdf.py build/election-atlas.pdf election-atlas.pdf
Requires pypdf 6.21.4 (see requirements-compression.txt).
"""

import argparse
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def structure(reader):
    """Protect the page, named-field, and annotation inventories."""
    return (
        len(reader.pages),
        tuple(sorted((reader.get_fields() or {}).keys())),
        tuple(len(page.get("/Annots", [])) for page in reader.pages),
    )


def compress(source, destination):
    if source.resolve() == destination.resolve():
        raise ValueError("Use different input and output paths to preserve the original.")
    original = PdfReader(source)
    expected = structure(original)
    writer = PdfWriter(clone_from=original)
    # A merged font stream makes its descriptors identical on the next pass;
    # fonts and resource dictionaries become identical on later passes.
    for _ in range(5):
        writer.compress_identical_objects()
    intermediate = BytesIO()
    writer.write(intermediate)
    intermediate.seek(0)
    # Cloning the deduplicated document compacts the unused object-number slots.
    compact = PdfWriter(clone_from=PdfReader(intermediate))
    output = BytesIO()
    compact.write(output)
    output.seek(0)
    if structure(PdfReader(output)) != expected:
        raise ValueError("Compression changed the page, field, or annotation inventory.")
    result = output.getvalue()
    if len(result) >= source.stat().st_size:
        raise ValueError("This file did not get smaller; the original is unchanged.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(result)
    before = source.stat().st_size
    print(f"{before:,} -> {len(result):,} bytes ({100 * (1 - len(result) / before):.1f}% smaller)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    compress(args.input, args.output)

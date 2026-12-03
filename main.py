#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Writes the AI-generated kitten picture to /output/entry.png.

The picture ships in this repository as kitten.jpg: a 1024x1024 JPEG
(161,073 bytes) of a tiny ginger kitten tangled in golden yarn, looking
up with huge amber eyes. The program copies it byte-for-byte, so every
run produces an identical file.
"""

import hashlib
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "kitten.jpg"
MAX_BYTES = 1_048_576


def main() -> None:
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"kitten.jpg is {len(data)} bytes, over the 1 MiB gate")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {target} ({len(data)} bytes, sha256 {digest})")


def verify() -> None:
    """Smoke-test mode: check the shipped picture against the gate."""
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"verify failed: {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(b"\xff\xd8\xff"):
        raise SystemExit("verify failed: kitten.jpg is not a JPEG")
    print(f"verify ok: {len(data)} bytes, JPEG, within gate 1-1048576")


if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify()
    else:
        main()

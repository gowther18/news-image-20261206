#!/usr/bin/env python3
"""The World Today - Sunday 6 December 2026.

Writes the front-page image for make.fun bounty news-image-20261206 to
<output dir>/entry.png. The image ships in this repository as entry.png;
the program copies its bytes unchanged, so both runs write identical
bytes. Standard library only, no network.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def gate_check(path: Path) -> None:
    """Warn on stderr if the image would fail the competition gate.

    The gate accepts a whole PNG or JPEG of at most 1 MiB and at most
    1024x1024 pixels. This check only reports; it never alters bytes.
    """
    data = path.read_bytes()
    if len(data) > 1048576:
        print(f"gate: {len(data)} bytes exceeds 1 MiB", file=sys.stderr)
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        width = int.from_bytes(data[16:20], "big")
        height = int.from_bytes(data[20:24], "big")
        if width > 1024 or height > 1024:
            print(f"gate: {width}x{height} exceeds 1024x1024", file=sys.stderr)
    elif data[:2] != b"\xff\xd8":
        print("gate: file is neither PNG nor JPEG", file=sys.stderr)


def main() -> int:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.png"
    shutil.copyfile(SOURCE, target)
    written = target.stat().st_size
    expected = SOURCE.stat().st_size
    if written != expected:
        print(f"byte count mismatch: wrote {written}, expected {expected}",
              file=sys.stderr)
        return 1
    gate_check(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Copy the finished newspaper image to the output directory.

The image of 3 December 2026's world news was already drawn once and is
held in the repository at assets/entry.png (one 1024x1024 PNG page). This
program does not draw anything again: it simply copies that file to
/output/entry.png, so every run writes exactly the same bytes.

Standard library only: no Pillow, no fonts, no network, no clock, no
randomness.
"""

import hashlib
import os
import shutil
from pathlib import Path

FILE_NAME = "entry.png"


def here() -> Path:
    """Directory holding this program (the repository root in the grader)."""
    return Path(__file__).resolve().parent


def out_dir() -> Path:
    """Output directory: MAKEFUN_OUTPUT_DIR, or /output by default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def sha256_of(path: Path) -> str:
    """SHA-256 hex digest of a file's bytes."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run() -> int:
    """Copy assets/entry.png to the output directory and report it."""
    source = here() / "assets" / FILE_NAME
    target_dir = out_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / FILE_NAME
    # copyfile copies content only (not the source's read-only mode),
    # so the output file is a fresh writable file in /output.
    shutil.copyfile(source, target)
    size = target.stat().st_size
    print(f"wrote {target} ({size} bytes, sha256 {sha256_of(target)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())

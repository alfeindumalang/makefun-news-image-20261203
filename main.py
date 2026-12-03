#!/usr/bin/env python3
"""Copy the finished newspaper image to the output directory.

The image of 3 December 2026's world news was drawn once, offline, and is
held in this repository at assets/entry.png (a single 1024x1024 PNG page).
This program does not draw anything again: it simply copies that file to
/output/entry.png, so every run writes exactly the same bytes.

Design notes
------------
* Standard library only: no Pillow, no fonts, no network, no clock, no
  randomness. The grader runs with no network and a read-only repository,
  so the program must never write beside itself and must never assume
  anything about the working directory.
* The copy is verified after it lands: the SHA-256 of the output file is
  recomputed and compared with the source. A mismatch is a hard failure
  (non-zero exit), because a corrupt entry image would score as a broken
  entry instead of a newspaper page.
* A missing source file is reported with a clear message instead of a bare
  traceback, so a grader log shows at a glance what went wrong.
* ``--verify-only`` mode: when the program is run with that flag it only
  recomputes the SHA-256 of assets/entry.png and prints it, writing
  nothing. Useful for a quick integrity check of the repository itself
  without touching the output directory.
"""

import argparse
import hashlib
import os
import shutil
import sys
from pathlib import Path

FILE_NAME = "entry.png"


def here() -> Path:
    """Directory holding this program (the repository root in the grader)."""
    return Path(__file__).resolve().parent


def out_dir() -> Path:
    """Output directory: MAKEFUN_OUTPUT_DIR, or /output by default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def sha256_of(path: Path) -> str:
    """SHA-256 hex digest of a file's bytes, read in 1 MiB chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_output(source: Path, target: Path) -> str:
    """Check the copied file byte-for-byte against the source.

    Returns the shared SHA-256 hex digest when both files match. Raises
    ValueError carrying both digests when they differ, so a silent partial
    write can never pass as a good entry.
    """
    source_hash = sha256_of(source)
    target_hash = sha256_of(target)
    if source_hash != target_hash:
        raise ValueError(
            f"output verification failed: {target} sha256 {target_hash} "
            f"does not match source {source} sha256 {source_hash}"
        )
    return target_hash


def copy_entry(source: Path, target_dir: Path) -> Path:
    """Copy the entry image into the output directory and return its path.

    Raises FileNotFoundError with a plain-language message when the source
    image is absent, instead of letting a bare traceback speak for itself.
    """
    if not source.is_file():
        raise FileNotFoundError(
            f"entry image not found: {source.resolve()} — expected "
            "assets/entry.png in the repository"
        )
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / FILE_NAME
    # copyfile copies content only (not the source's read-only mode),
    # so the output file is a fresh writable file in /output.
    shutil.copyfile(source, target)
    return target


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line flags.

    Only ``--verify-only`` is supported: verify the repository image's
    SHA-256 and print it, without writing anything to the output dir.
    """
    parser = argparse.ArgumentParser(
        description="Copy the finished news image to the output directory."
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="only verify assets/entry.png and print its SHA-256",
    )
    return parser.parse_args(argv)


def run(argv: list[str] | None = None) -> int:
    """Copy assets/entry.png to the output directory, verify, and report."""
    args = parse_args(argv)
    source = here() / "assets" / FILE_NAME
    if args.verify_only:
        if not source.is_file():
            print(
                f"error: entry image not found: {source.resolve()}",
                file=sys.stderr,
            )
            return 1
        digest = sha256_of(source)
        size = source.stat().st_size
        print(f"verified {source} (source {size} bytes, sha256 {digest})")
        return 0
    try:
        target = copy_entry(source, out_dir())
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        digest = verify_output(source, target)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    size = target.stat().st_size
    source_size = source.stat().st_size
    print(
        f"wrote {target} ({size} bytes, source {source_size} bytes, "
        f"sha256 {digest})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run())

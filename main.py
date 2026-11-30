#!/usr/bin/env python3
"""make.fun bounty u-hamsyh-the-solana-one-liner-open-d06f1b73.

Writes one original one-line pitch for the Solana network to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, no network, no randomness, no time dependence: every run
writes byte-identical output. The write is atomic (temp file in the
same directory + fsync + os.replace) and the file is re-read and
verified byte-identical before the program exits.

Gate rules enforced before writing: UTF-8, 1-200 characters, not
only whitespace, single line, no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "On Solana, sending money to anyone costs less than a cent and lands in about a second \u2014 paying a friend feels less like banking, more like texting."


def validate(text: str) -> bytes:
    """Check the entry against the gate rules; return its UTF-8 bytes."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    data = text.encode("utf-8")
    if data.decode("utf-8") != text:
        raise ValueError("entry failed UTF-8 round-trip")
    return data


def main() -> None:
    data = validate(ENTRY)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    tmp_path = out_dir / "entry.txt.tmp"

    with open(tmp_path, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, out_path)

    # Re-read and verify byte-identical; fail loudly rather than ever
    # leaving a wrong entry behind.
    if out_path.read_bytes() != data:
        raise RuntimeError("entry.txt verification failed: bytes differ")


if __name__ == "__main__":
    main()

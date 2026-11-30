"""The Solana One-Liner Open — make.fun entry.

Writes exactly one line of copy to ``<OUTPUT_DIR>/entry.txt``:
a plain-language pitch for the Solana network, for someone who has
never used it. Python 3 standard library only, no network, no input
files, deterministic output.
"""

import os
import sys

ENTRY = (
    "On Solana, sending money to anyone costs less than a cent and "
    "lands in about a second \u2014 paying a friend feels less like "
    "banking, more like texting."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Check the entry against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        raise ValueError("entry must not contain control characters")
    if text.endswith(("\n", "\r")):
        raise ValueError("entry must not end with a trailing newline")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = entry.encode("utf-8")

    # Atomic write: temp file in the same directory, then replace.
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(data)
    os.replace(tmp_path, path)

    # Verify the written file byte for byte before exiting.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("verification failed: written bytes differ")

    print("wrote %s (%d bytes)" % (path, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

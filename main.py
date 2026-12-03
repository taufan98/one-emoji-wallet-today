#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt: the low-battery emoji,
the wallet running on empty. Deterministic, no network, no randomness,
no reads outside this repository.
"""

import os
import unicodedata

# U+1FAAB LOW BATTERY — one emoji, one code point, no ZWJ sequence.
ENTRY = "\U0001faab"


def validate_entry(text: str) -> str:
    """Check the entry: exactly one emoji, 1-280 chars, not whitespace."""
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if len(text) != 1:
        raise ValueError(f"entry must be exactly one emoji, got {len(text)} chars")
    if unicodedata.category(text) != "So":
        raise ValueError(f"entry must be a single symbol emoji, got category {unicodedata.category(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must contain no newline")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)

    out_dirs = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out_dirs.append(env_dir)

    for out_dir in out_dirs:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(entry)


if __name__ == "__main__":
    main()

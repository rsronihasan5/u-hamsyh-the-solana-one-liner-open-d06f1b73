#!/usr/bin/env python3
"""The Solana One-Liner Open.

Writes one line - a pitch for the Solana network to someone who has
never used it - to /output/entry.txt. Standard library only; no input,
no network, deterministic output.
"""

import os

LINE = "On Solana, sending money costs less than a cent and lands in under a second \u2014 like texting, but it's cash."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line must be 1-200 chars, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    if not LINE.strip():
        raise ValueError("entry line must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

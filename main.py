#!/usr/bin/env python3
"""Write the final-boss name entry to the output directory.

Reads entry.txt beside this script, validates it against the bounty
gate (UTF-8 text of 1-60 characters, a single non-blank line of
1-3 words), and writes it plus a newline to entry.txt in
$MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: entry source not found: {source}", file=sys.stderr)
        return 1

    try:
        raw = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry source is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    # The gate is one line of 1-60 characters; judge brief: 1-3 words.
    # Reject any internal newline in the raw file (a trailing newline
    # alone is fine) so a multi-line source fails loudly, not silently.
    body = raw.rstrip("\r\n")
    if "\n" in body or "\r" in body:
        print(
            "error: entry must be a single line, but entry.txt "
            "contains an internal newline",
            file=sys.stderr,
        )
        return 1

    text = body.strip()
    if not text:
        print("error: entry is blank (gate needs 1-60 characters)", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print(
            "error: entry contains a tab or control character; "
            "use plain text separated by single spaces",
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(text) <= 60:
        print(
            f"error: entry is {len(text)} characters; "
            "the gate allows 1-60",
            file=sys.stderr,
        )
        return 1
    words = text.split()
    if not 1 <= len(words) <= 3:
        print(
            f"error: entry has {len(words)} words; "
            "the judge brief allows 1-3",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

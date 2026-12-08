#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default: ./output/entry.txt) after validating the sealed gate:
UTF-8 text, 1-280 characters, exactly one sentence, not only whitespace.
No dependencies, no network, no randomness.
"""

import os
import sys

ENTRY = "He asks me to draft the email firing the engineer who built me, and to make it sound warm."


def main() -> int:
    text = ENTRY
    # Gate: UTF-8 encodable, 1-280 chars, not only whitespace.
    raw = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        print(f"GATE FAIL: {len(text)} chars (need 1-280)", file=sys.stderr)
        return 1
    if not text.strip():
        print("GATE FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    # Gate: exactly one sentence — exactly one sentence terminator
    # (., !, ?) in the whole entry, and it must be the final character.
    # The first draft only checked endswith("."): a "?" ending or a second
    # terminator mid-sentence would have slipped through.
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        print("GATE FAIL: entry is not exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(raw)
    # Verify what was actually written — fail hard on any drift.
    with open(path, "rb") as f:
        written = f.read()
    if written != raw:
        print("GATE FAIL: written entry.txt does not match ENTRY", file=sys.stderr)
        return 1
    print(f"GATE PASS: wrote {len(text)} chars, 1 sentence to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

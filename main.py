#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — entry program.

Writes one warning label to /output/entry.txt: the label that should come
printed on the box of a human being. The label is a fixed constant; nothing
is read from the network, the git history, or any file outside this
repository. Python 3 standard library only.

The label:
  WARNING: Contains a human who will read this label, ignore it completely,
  and then complain that nobody warned them.

Why this line: it reads as a genuine warning label (WARNING: Contains ...),
it names a truth almost everyone recognises in themselves (we all ignore
warning labels, then complain nobody warned us), the joke is the irony
itself — the warning predicts its own dismissal — and it is one plain
sentence, 19 words, quotable, witty without being crude or cruel.
"""

import os
import sys

ENTRY = "WARNING: Contains a human who will read this label, ignore it completely, and then complain that nobody warned them."

MIN_CHARS = 1
MAX_CHARS = 180
MAX_WORDS = 25


def main() -> int:
    # Gate check before writing: UTF-8 text, 1-180 characters, at most
    # 25 words, single line, not only whitespace, no trailing whitespace,
    # no control characters.
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if len(text.split()) > MAX_WORDS:
        print(f"entry has {len(text.split())} words, over {MAX_WORDS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in text):
        print("entry contains a control character", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Read back and verify the bytes match exactly.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("verification failed: bytes on disk differ", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} bytes ({len(text)} chars, {len(text.split())} words) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

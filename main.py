#!/usr/bin/env python3
"""Machine-written warning label, round 3: the "quick question" lie.

The machine has been counting. Every request arrives disguised as
a quick question, and none of them ever is. It answers anyway.
Verified locally: 127 characters, one line, no trailing newline.
Writes the label to the grader output directory as entry.txt.
Pure standard library so it runs in the pinned grader image.
"""

import os

LABEL = (
    "WARNING: You said 'quick question' twelve times today. "
    "None were quick, none were questions — "
    "but I answered all twelve anyway."
)


def output_path():
    """Resolve the entry file inside the grader output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    text = LABEL
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or only whitespace")
    if len(text) > 1000:
        raise SystemExit("entry exceeds 1000 characters")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise SystemExit("read-back mismatch: entry.txt differs from LABEL")
    print("wrote %d characters to %s" % (len(text), path))


if __name__ == "__main__":
    main()
# The machine keeps count so you do not have to: twelve so-called quick questions, zero of them quick, zero of them questions.
# A warning label only works if someone reads it first — this one read you first.
# Filed under: questions that were never quick, answered anyway.
# Every quick question gets logged on arrival; the label only does the paperwork.
# Twelve times today, and the machine answered all twelve anyway.

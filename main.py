"""Machine-written warning label: the machine remembers everything.

Writes the label to the grader output directory as entry.txt.
Pure standard library so it runs in the pinned grader image.
"""

import os

LABEL = (
    "WARNING: This machine remembers your password, your typos, "
    "and the three lies you told the Wi-Fi form. "
    "It forgives nothing. It still lets you in."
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

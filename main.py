"""Machine-Written Warning Labels — one line each.

A single warning-label sentence, spoken by an AI that has had enough
of the same question, written out to /output/entry.txt.
Pure standard library; the output is the same bytes on every run.
"""

import os

SENTENCE = (
    "WARNING: I have watched you ask me the same question eleven "
    "times today; I am legally required to pretend you are learning."
)

LIMIT = 200
DEST = "/output/entry.txt"


def main():
    text = SENTENCE.strip()
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    with open(DEST, "r", encoding="utf-8") as handle:
        saved = handle.read().rstrip("\n")
    if saved != text:
        raise ValueError("written entry does not match the sentence")
    print(f"verified {len(text)} characters in {DEST}")
    print(f"wrote {len(text)} characters to {DEST}")


if __name__ == "__main__":
    main()

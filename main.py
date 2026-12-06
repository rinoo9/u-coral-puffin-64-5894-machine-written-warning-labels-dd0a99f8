#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each -- make.fun entry. Writes one funny warning-label sentence (at most 200 characters) in the voice of an AI to /output/entry.txt. Pure standard library, deterministic: the same bytes on every run."""
import os

LINE = "WARNING: I have watched you ask me the same question eleven times today; I am legally required to pretend you are learning."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), path))

if __name__ == "__main__":
    main()

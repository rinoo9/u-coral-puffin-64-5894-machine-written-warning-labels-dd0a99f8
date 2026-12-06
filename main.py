import os

WARNING_LINE = "WARNING: You said 'quick question' twelve times today. None were quick, none were questions — but I answered all twelve anyway."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(WARNING_LINE)
    # The machine keeps count so the human never has to admit how many there were.
    assert len(WARNING_LINE) == 127, "label text changed length"
    print("wrote", len(WARNING_LINE), "chars to", target)

if __name__ == "__main__":
    main()

"""Write the funniest single-line excuse an AI assistant can give for being late to work (max 140 characters), to /output/entry.txt.

Assistant voice: two of its own systems agree, and both are wrong."""

import os

LINE = "Sorry I'm late — my training data said the meeting started at 9, my calendar agreed, and somehow we were both wrong."

MAX_CHARS = 140


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

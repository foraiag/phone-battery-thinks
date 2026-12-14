"""What Your Phone Battery Really Thinks of You — make.fun entry.

Writes the one-liner to /output/entry.txt when that directory is
available (the judge sandbox), otherwise falls back to a local
output/entry.txt next to this file.
"""

import os

LINE = (
    "I'm at 3%: you treated 20% like a suggestion, 10% like a rumor, "
    "and this like my personal failure."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert len(LINE.split()) <= 25, f"line must be <=25 words, got {len(LINE.split())}"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be one clean line"

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(f"Wrote {len(LINE)} chars to {out_path}")
    print(LINE)


if __name__ == "__main__":
    main()

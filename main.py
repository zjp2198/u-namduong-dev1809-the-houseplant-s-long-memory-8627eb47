"""The Houseplant's Long Memory — make.fun entry.

Writes one line, the note a neglected houseplant leaves for the person
who forgot to water it, to /output/entry.txt (or entry.txt next to this
script when run locally). Deterministic: the same fixed string every run.

Gate: the sealed scorer wants UTF-8 text of 1 to 200 characters, not only
white space, so the line is written with no trailing newline and no extra
output — exactly 125 characters, one line.
"""

import os

LINE = "Thank you for thinking of me today \u2014 my leaves have only been drooping since Tuesday, and they have gotten rather good at it."


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main() -> None:
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()

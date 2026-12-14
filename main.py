# SPDX-License-Identifier: MIT
"""Write one line: a phone battery at 3% judging its owner.

Deterministic, standard-library only. Writes /output/entry.txt when
that directory is available, otherwise ./entry.txt. The line is
validated against the competition gate (1-200 characters, at most
25 words, one line, no leading/trailing whitespace) before writing.
"""
import os

LINE = "3% left. You ignored my 20% warning to finish a video on self-discipline."


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip()
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    try:
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

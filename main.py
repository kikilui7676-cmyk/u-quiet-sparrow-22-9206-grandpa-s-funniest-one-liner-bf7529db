"""Grandpa's Funniest One-Liner entry.

Writes one line of text: the funniest text a grandpa would send.
Deterministic, no input, standard library only.
"""

import os

LINE = (
    "I taped your name to the good ladder in the garage for when I'm "
    "gone. Your cousins have their eye on it. Don't tell them. "
    "Love, Grandpa"
)


def write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        write_entry(os.path.join(out_dir, "entry.txt"))
    try:
        write_entry("/output/entry.txt")
    except OSError:
        pass


if __name__ == "__main__":
    main()

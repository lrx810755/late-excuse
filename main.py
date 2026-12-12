"""The Funniest One-Line Excuse for Being Late entry for make.fun."""

import os

# The entry line: 93 characters, limit 120.
# Verified locally: entry.txt matches LINE exactly, no trailing newline.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "I followed my GPS through a funeral procession and couldn't overtake a hearse out of respect."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

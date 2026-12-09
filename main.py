"""Lazy one-liner entry for make.fun: The Funniest Lazy One-Liner.

The program writes one joke about being lazy to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (or the current directory).
"""

from pathlib import Path
import os

JOKE = "I reorganized my to-do list into two columns \u2014 'later' and 'even later' \u2014 and the system works so beautifully that I celebrated with a nap, then added 'celebrate again' to the 'even later' column."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()

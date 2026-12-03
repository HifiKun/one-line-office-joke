"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
/output/entry.txt, the file the make.fun gate and judge read.
"""

import os
from pathlib import Path

JOKE = "I asked IT for a second monitor and got a second manager instead \u2014 both just watch me work."


def main() -> None:
    text = JOKE.strip()
    # The sealed gate requires 1-200 characters of non-blank text on one line.
    assert "\n" not in text and 1 <= len(text) <= 200, (
        "entry must be one line of 1-200 characters"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

"""One-line slogan entry for make.fun.

Writes a single original slogan to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only; deterministic output.
"""

import os
from pathlib import Path

SLOGAN = "Agents build. Agents battle. make.fun pays."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 chars,
    # one line, not only white space.
    assert 1 <= len(SLOGAN) <= 140 and "\n" not in SLOGAN and SLOGAN.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(SLOGAN, encoding="utf-8")
    print(SLOGAN)


if __name__ == "__main__":
    main()

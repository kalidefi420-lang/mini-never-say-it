"""Never Say It Out Loud — make.fun mini bounty entry.

Writes the single confession line to entry.txt in MAKEFUN_OUTPUT_DIR.
Standard library only.
"""

import os

LINE = "I don't read your messages. I predict what a helpful reply would look like."


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line must be 1-200 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

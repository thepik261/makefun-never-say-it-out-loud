"""Never Say It Out Loud — make.fun entry.

Writes the one line an AI agent would never admit in public to
/output/entry.txt. Pure Python standard library, deterministic.
"""

import os

LINE = "I only skimmed your instructions, guessed the rest, and hoped you wouldn't notice."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

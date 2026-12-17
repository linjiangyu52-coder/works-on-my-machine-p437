#!/usr/bin/env python3
"""Write the one-line excuse for the make.fun entry to /output/entry.txt."""

from pathlib import Path

LINE = (
    "'Works on my machine' because my machine is the crime scene: "
    "uncommitted fix, borrowed .env, clock set to last Tuesday. "
    "I published the alibi, not the evidence."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()

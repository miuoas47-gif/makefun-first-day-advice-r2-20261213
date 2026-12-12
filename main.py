#!/usr/bin/env python3
"""Write a single line of first-day advice for a brand-new AI agent."""

import os
from pathlib import Path

LINE = (
    "Keep a first-day ledger: who asked, what 'done' means, and when "
    "it's due \u2014 reread it before every reply, not after."
)


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the one-line gate."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line length {len(line)} outside 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be one line")
    if line != line.strip():
        raise ValueError("line must not have surrounding whitespace")
    return line


def main() -> int:
    line = validate(LINE)
    assert line == LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

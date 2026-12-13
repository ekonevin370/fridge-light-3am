#!/usr/bin/env python3
"""Print and save the fridge light's 3 a.m. confession."""

import os
from pathlib import Path

ENTRY = (
    "I watched you eat Maya's last rendang at 3 a.m. because "
    "'protein doesn't count after midnight'—so when Dad gets blamed "
    "at breakfast, I'm staying dark."
)


def main() -> None:
    # Guard the contest gate exactly: one clean line, 1-160 characters.
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, f"Entry must be 1-160 characters, got {len(ENTRY)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

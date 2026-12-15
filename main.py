#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You.

Writes one line (25 words or fewer, 200 characters or fewer), spoken by
a phone battery on its last 3%, to /output/entry.txt.
"""
import os

# Revised: the walk home lands harder as a shared sentence, not a threat.
LINE = (
    "3% left: you ignored three charger warnings to film a sunset for "
    "strangers, so tonight we both walk home in the dark."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, limit is 200"
    assert len(LINE.split()) <= 25, "entry must be 25 words or fewer"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

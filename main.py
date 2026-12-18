#!/usr/bin/env python3
"""Grandma's funniest one-liner: write the entry line to entry.txt."""
import os

LINE = (
    "Dear, I put your photo on the fridge and told Mrs. Alvarez "
    "you're single. Call her Sunday after church. Love, Nana."
)


def main() -> None:
    # Collapse any accidental runs of whitespace so the entry stays one line.
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write atomically: temp file in the same directory, then rename.
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()

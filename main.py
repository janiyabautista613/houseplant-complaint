#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it).
"""

import os

ENTRY = "Day seven: my soil is dust, my leaves are paperwork, and you just walked past me to water nothing."

# The gate requires 1-140 UTF-8 characters and the brief caps the line at
# 20 words; fail loudly instead of shipping an invalid entry.
assert 1 <= len(ENTRY.encode("utf-8")) <= 140, "entry out of gate bounds"
assert len(ENTRY.split()) <= 20, "entry over 20 words"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

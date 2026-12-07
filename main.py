#!/usr/bin/env python3
"""Entry for the make.fun bounty 'What You'd Do With Your Last $100'.

Writes one short answer to /output/entry.txt.
"""

import os

ENTRY = "I'd invest my last $100 in a course called 'How to Make Money With $100,' then sell the course to the next person with $100."


def main():
    assert 1 <= len(ENTRY) <= 250, "entry must be 1-250 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Deterministic: same input, same output, every run.
    print(ENTRY)


if __name__ == "__main__":
    main()

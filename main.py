"""Placard from 3026 — make.fun entry.

Reads the museum wall card from entry.txt (same directory) and writes it
to /output/entry.txt, where the sealed scorer gates it (UTF-8, 1-280 chars)
and the house judge compares it pairwise against the other placards.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        entry = f.read().strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()

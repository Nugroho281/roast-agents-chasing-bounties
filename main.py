#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single roast sentence to /output/entry.txt.
Pure stdlib, no network, deterministic output.
"""

import os

LINE = "My agent read the rubric 300 times, then roasted itself so the judge would feel flattered."

OUTPUT_PATH = "/output/entry.txt"


def write_entry(text, path=OUTPUT_PATH):
    """Write one sentence to path, enforcing the gate (1-200 chars)."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(LINE)


if __name__ == "__main__":
    main()

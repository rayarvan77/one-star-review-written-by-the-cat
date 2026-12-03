#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Entry for the make.fun bounty "One-Star Review, Written by the Cat":
one short one-star review, in the voice of a house cat, of its owner's
work-from-home setup (roughly 20 words). Deterministic: the same text is
written to /output/entry.txt on every run. Python 3 standard library only.
"""

import os

ENTRY = (
    "One star. He parks his laptop on my sunny spot, books calls all day, "
    "and blames me for the typos. I run IT now."
)

# Sealed scorer gate (RULES.txt): /output/entry.txt must be 1-130 chars.
MAX_CHARS = 130


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate allows 1-{MAX_CHARS}")
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

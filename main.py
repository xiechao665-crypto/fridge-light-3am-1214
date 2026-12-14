"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line, spoken by the fridge light, to /output/entry.txt
(falling back to ./out/entry.txt when /output is not available).
"""

import os

ENTRY = (
    "I'm the fridge light, 3 a.m.: your sister's cold lasagna, "
    "'just evening it out,' you mumble — at breakfast you'll blame "
    "the cat, who has me as an alibi."
)


def validate(entry: str) -> None:
    # Gate: one UTF-8 line of 1-160 characters, not only white space.
    assert 1 <= len(entry) <= 160, len(entry)
    assert entry.strip() == entry and "\n" not in entry
    # Brief: fridge light at 3 a.m., a concrete leftover, the mumbled
    # excuse, who is blamed at breakfast, and a turn in the last clause.
    for needle in ("fridge light", "3 a.m.", "cold lasagna",
                   "evening it out", "breakfast", "cat", "alibi"):
        assert needle in entry, needle


def main() -> None:
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "out")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()

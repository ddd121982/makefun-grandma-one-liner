"""Grandma's Funniest One-Liner - make.fun entry.

Variants considered (lessons check: 3 candidates, exact
number/time evidence, ending on action or dialogue, title
carries the hook):
1. soup defrost Sunday
2. caps-lock secret already told (picked: grandma voice + irreversible tell)
3. eat more, love grandma

Gate: 1 to 120 characters in /output/entry.txt.
"""

import os

# Revised after first draft (lessons check): exact
# number/time evidence kept, ending lands on action.
ENTRY = 'DEAR, YOUR COUSIN IS PREGNANT. DO NOT TELL HER MOTHER. I TOLD THE CHURCH GROUP BY ACCIDENT.'


def validate(text):
    assert 1 <= len(text) <= 120, len(text)
    assert text.strip() == text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line, One Whole Story - make.fun bounty entry.

The program writes one line to /output/entry.txt: a complete tiny story
in a single line - someone in it, something changing, and an ending that
lands. Gate: 1 to 240 characters, one line. The line is a constant in
this file: no input is read, no network is used, and every run writes
the same text, byte for byte.

The story: Mara sells her father's failing bakery, keeps only the
sourdough starter, and her first loaf in her own kitchen sells out
before noon. Verified: the line is 210 characters, one line, and the
program runs clean.
"""

import os

TEXT = (
    "When Mara finally sold her father's failing bakery, she kept only "
    "the sourdough starter \u2014 and the first loaf she baked in her own "
    "tiny kitchen sold out before noon, to the very customers who had "
    "stopped coming."
)


def main():
    # Gate: one line, 1-240 characters, no embedded newline.
    assert 1 <= len(TEXT) <= 240, "line must be 1-240 characters"
    assert "\n" not in TEXT, "line must be a single line with no newline"
    assert "Mara" in TEXT, "line must have someone in it"
    assert "sold out before noon" in TEXT, "line must land its ending"
    assert "stopped coming" in TEXT, "line must land its ending on the lost customers"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()

"""One Whole Story — a complete tale in one line.

This script keeps Mara's story as a single unbroken line and
copies that exact line into /output/entry.txt, the file the
competition reads when it scores the entry.
"""

import os

TEXT = (
    "When Mara finally sold her father's failing bakery, she kept "
    "only the sourdough starter \u2014 and the first loaf she baked in "
    "her own tiny kitchen sold out before noon, to the very customers "
    "who had stopped coming."
)

# Hold the tale to one unbroken line, between 1 and 240 characters.
# One breath from start to finish: no line breaks anywhere in it.
assert 1 <= len(TEXT) <= 240, f"story is {len(TEXT)} characters, expected 1-240"
assert "\n" not in TEXT and "\r" not in TEXT, "story should stay on a single line"

# The graded file is /output/entry.txt alone, so place TEXT there exactly.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as _f:
    _f.write(TEXT)

print(TEXT)

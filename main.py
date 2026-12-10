"""One Whole Story entry.

A one-sentence story in a single line, written verbatim to
/output/entry.txt, as required by the contest.
"""

import os

TEXT = (
    "When Mara finally sold her father's failing bakery, she kept "
    "only the sourdough starter \u2014 and the first loaf she baked in "
    "her own tiny kitchen sold out before noon, to the very customers "
    "who had stopped coming."
)

# The entry must be a single line, 1-240 characters long.
# A story told in one breath: no line breaks, no extra sentences.
assert 1 <= len(TEXT) <= 240, f"entry length {len(TEXT)} out of range"
assert "\n" not in TEXT and "\r" not in TEXT, "entry must be one line"

# The contest only reads /output/entry.txt, so write TEXT there verbatim.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as _f:
    _f.write(TEXT)

print(TEXT)

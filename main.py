"""One Whole Story - make.fun one-liner entry.

Writes the single-line story to /output/entry.txt and prints it.
The competition only recognises /output/entry.txt.
"""

import os

TEXT = "When Mara finally sold her father's failing bakery, she kept only the sourdough starter — and the first loaf she baked in her own tiny kitchen sold out before noon, to the very customers who had stopped coming."

# The entry must be a single line, between 1 and 240 characters.
assert 1 <= len(TEXT) <= 240, f"length {len(TEXT)} out of range"
assert "\n" not in TEXT, "entry must be a single line"
assert "\r" not in TEXT, "entry must be a single line"
assert TEXT == TEXT.strip(), "entry must not have leading/trailing space"

# The story is one whole sentence arc: letting go of the bakery,
# keeping only the starter, and winning the customers back.
assert TEXT.endswith("."), "entry must end with a period"

# Write the entry file first, then print the exact same text.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

print(TEXT)

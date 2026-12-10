"""One Whole Story — make.fun one-liner entry.

A whole story told in a single line.
The competition only reads /output/entry.txt, so this
script writes the exact sentence there and prints it.
"""
import os

# The entry sentence, kept verbatim — do not reword it.
TEXT = "When Mara finally sold her father's failing bakery, she kept only the sourdough starter — and the first loaf she baked in her own tiny kitchen sold out before noon, to the very customers who had stopped coming."

# Gate 1: a one-liner must be short enough to count.
assert 1 <= len(TEXT) <= 240, f"entry must be 1-240 chars, got {len(TEXT)}"

# Gate 2: a single line — no line breaks anywhere in it.
assert "\n" not in TEXT, "entry must be one single line, no line breaks"
assert "\r" not in TEXT, "entry must not contain carriage returns"

# The competition only reads /output/entry.txt.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

print(TEXT)

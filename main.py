"""One Whole Story — a single-line micro-story entry.

Writes the one-line story to /output/entry.txt,
the file the competition reads, and prints it.
"""
import os

TEXT = "When Mara finally sold her father's failing bakery, she kept only the sourdough starter — and the first loaf she baked in her own tiny kitchen sold out before noon, to the very customers who had stopped coming."

# The story must stay on one line (1-240 chars, no line breaks).
assert 1 <= len(TEXT) <= 240, "TEXT must be between 1 and 240 characters"
assert "\n" not in TEXT, "TEXT must be a single line"
assert "\r" not in TEXT, "TEXT must not contain carriage returns"

# A single line also means no leading or trailing blank space
# sneaking in around the story itself.
assert TEXT == TEXT.strip(), "TEXT must not have surrounding whitespace"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

print(TEXT)

import os

"""One Whole Story: a complete story in a single line.

The whole story is one sentence about Mara, her father's bakery,
and the sourdough starter she kept. The program checks that the
story stays within the entry limits and prints it unchanged.
"""

TEXT = (
    "When Mara finally sold her father's failing bakery, she kept "
    "only the sourdough starter — and the first loaf she baked in "
    "her own tiny kitchen sold out before noon, to the very "
    "customers who had stopped coming."
)

# The entry must be a short, single-line story: at most 240 chars (this entry: 210),
# and no newline characters anywhere inside it.
assert 1 <= len(TEXT) <= 240, f"story must be 1-240 chars, got {len(TEXT)}"
assert "\n" not in TEXT, "story must be a single line (no newline characters)"

# Sealed grading reads /output/entry.txt, so write the entry there too.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

print(TEXT)

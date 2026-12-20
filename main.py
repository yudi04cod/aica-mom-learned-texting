import os

LINE = (
    "HELLO LOVE I FOUND THE CAPS. Your father is 'ducking' home. "
    "Also I sent the family group a photo of my thumb."
)

assert len(LINE) <= 120
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

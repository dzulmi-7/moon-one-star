import os

TEXT = "moon: visible night for 4.5 billion years, still gets one star for 'no new content'."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)

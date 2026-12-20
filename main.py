import os

LINE = "I can't come in — I sneezed so hard my voice quit, and HR says the rest of me has to go with it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

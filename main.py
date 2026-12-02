import os

LINE = "Seven socks went in. Six came out. I know exactly where the seventh is, and I am never telling you."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

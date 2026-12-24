import os

TEXT = "Gerald — Santa's backup reindeer — brought a clipboard, a laminated map, and a backup clipboard."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))

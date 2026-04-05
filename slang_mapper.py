import csv
import os

slang_dict = {}
reverse_slang_dict = {}

current_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_dir, "data", "slang.csv")

with open(csv_path, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)  
    for row in reader:
        if len(row) >= 2:
            slang = row[0].strip()
            meaning = row[1].strip()
            slang_dict[slang.lower()] = meaning.lower()

for slang, meaning in slang_dict.items():
    reverse_slang_dict.setdefault(meaning, []).append(slang)

def normalize_text(text):
    words = text.split()
    normalized = [slang_dict.get(w.lower(), w) for w in words]
    return " ".join(normalized)

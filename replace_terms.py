import os
import json
import re
from pathlib import Path

INPUT_DIR = "raw_docs"
OUTPUT_DIR = "knowledge_base"
TERMS_FILE = "terms_map.json"

ALLOWED_EXT = [".txt", ".md"]

# -----------------------------
# Загрузка словаря
# -----------------------------
with open(TERMS_FILE, "r", encoding="utf-8") as f:
    terms = json.load(f)

# Сортировка по длине ключа (ВАЖНО)
terms_sorted = sorted(terms.items(), key=lambda x: len(x[0]), reverse=True)

print(f"Loaded {len(terms_sorted)} terms")


# -----------------------------
# Компиляция regex
# -----------------------------
patterns = []

for old, new in terms_sorted:
    pattern = re.compile(rf"\b{re.escape(old)}\b", re.IGNORECASE)
    patterns.append((pattern, new, old))


# -----------------------------
# Замена терминов
# -----------------------------
def replace_terms(text):
    total_replacements = 0

    for pattern, new, old in patterns:
        text, count = pattern.subn(new, text)
        if count > 0:
            print(f"  replaced '{old}' → '{new}' ({count})")
            total_replacements += count

    return text, total_replacements


# -----------------------------
# Обработка файлов
# -----------------------------
def process_file(in_path, out_path):
    with open(in_path, "r", encoding="utf-8") as f:
        text = f.read()

    new_text, count = replace_terms(text)

    os.makedirs(out_path.parent, exist_ok=True)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(new_text)

    print(f"✓ {in_path.name}: {count} replacements")


def process_all():
    files = list(Path(INPUT_DIR).rglob("*"))

    total = 0

    for file in files:
        if file.suffix.lower() not in ALLOWED_EXT:
            continue

        rel_path = file.relative_to(INPUT_DIR)
        out_file = Path(OUTPUT_DIR) / rel_path

        print(f"\nProcessing {file}")
        process_file(file, out_file)
        total += 1

    print("\nDone.")
    print(f"Processed {total} files")
    print(f"Output dir: {OUTPUT_DIR}")


# -----------------------------
if __name__ == "__main__":
    process_all()

"""
Finds rows in the inventory CSV that likely belong to the same publisher,
so a planner doesn't double-count reach across them.

How it works: strip each name down to just its letters/numbers (lowercase,
no spaces, punctuation or "app"/"www"/".com" noise), then group rows that
end up with the same stripped name.
"""

import csv
import re

INPUT_FILE = "cleaned_inventory.csv"

def normalize(name):
    name = name.lower()
    name = re.sub(r"\.(com|in|info)$", "", name)          # drop domain suffix
    name = re.sub(r"\b(app|website|short news app)\b", "", name)  # drop noise words
    name = re.sub(r"[^a-z0-9]", "", name)                  # drop spaces/punctuation
    return name

def main():
    with open(INPUT_FILE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    groups = {}
    for row in rows:
        key = normalize(row["site_or_app"])
        groups.setdefault(key, []).append(row["site_or_app"])

    print("Possible duplicate publishers found:\n")
    for key, names in groups.items():
        if len(names) > 1:
            print(f"- {', '.join(names)}")

if __name__ == "__main__":
    main()

import csv
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).parent
DATA = BASE / "data"
OUTPUT = BASE / "output"


def load_csv(file_name):
    with open(DATA / file_name, encoding="utf-8") as file:
        return list(csv.DictReader(file))


def load_clean_csv(file_name):
    with open(OUTPUT / file_name, encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_csv(file_name, rows):
    OUTPUT.mkdir(exist_ok=True)
    with open(OUTPUT / file_name, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def is_valid_date(text):
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        return False

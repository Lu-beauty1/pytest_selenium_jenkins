import csv
from pathlib import Path
data_dir = Path(__file__).parent.parent / "data"

def read_csv(filename):
    with open(data_dir / filename, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i in reader:
            yield list(i.values())
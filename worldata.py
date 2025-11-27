import csv
import os

CSV_PATH = os.path.join(os.path.dirname(__file__), 'world-data-2023.csv')

def read_csv():
    with open(CSV_PATH, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def parse_numeric(raw):
    if not raw:
        return 0
    val = raw.strip()
    for ch in ['$', '%']:
        val = val.replace(ch, '')
    val = val.replace(',', '')
    if not val:
        return 0
    return float(val)

def get_countries(data):
    return [row['Country'] for row in data]

import json
import time
from pathlib import Path

import pandas as pd
import requests

# 1. Lokalizacja projektu i plików
# Folder, w którym znajduje się  skrypt
PROJECT_DIR = Path(__file__).resolve().parent

# Plik JSON z danymi PSE
INPUT_FILE = PROJECT_DIR / "response_1795031072563.json"

# Plik wynikowy CSV
OUTPUT_FILE = PROJECT_DIR / "rdn_2025_raw.csv"


# 2. Wczytanie pobranego pliku JSON
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

# 3. Pierwsze 1000 rekordów
all_records = data["value"]

# 4. Adres następnej strony API
next_url = data.get("nextLink")

page = 1

# 5. Pobieranie kolejnych stron
while next_url:
    response = requests.get(next_url, timeout=60)
    response.raise_for_status()

    result = response.json()

    all_records.extend(result.get("value", []))
    next_url = result.get("nextLink")

    page += 1

    print(
        f"Strona {page}: "
        f"łącznie {len(all_records)} rekordów"
    )

    time.sleep(0.2)

# 6. Konwersja do DataFrame
df = pd.DataFrame(all_records)

# 7. Kontrola zakresu danych
print("\nPODSUMOWANIE")
print("Liczba rekordów:", len(df))
print("Liczba dni:", df["business_date"].nunique())
print("Pierwsza data:", df["business_date"].min())
print("Ostatnia data:", df["business_date"].max())

# 8. Zapis do CSV
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(OUTPUT_FILE, index=False)

print("\nZapisano plik:", OUTPUT_FILE)
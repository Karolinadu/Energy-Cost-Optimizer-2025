
import pandas as pd
from pathlib import Path

# Lokalizacja pliku CSV
PROJECT_DIR = Path(__file__).resolve().parent
FILE = PROJECT_DIR / "rdn_2025_raw.csv"

# Wczytanie danych
df = pd.read_csv(FILE)

# Podstawowe informacje
print("WYMIARY DANYCH:")
print(df.shape)

print("\nPIERWSZE 5 WIERSZY:")
print(df.head())

print("\nTYPY DANYCH:")
print(df.dtypes)

print("\nBRAKUJĄCE WARTOŚCI:")
print(df.isnull().sum())

print("\nDUPLIKATY CAŁYCH WIERSZY:")
print(df.duplicated().sum())

print("\nLICZBA UNIKALNYCH DNI:")
print(df["business_date"].nunique())

print("\nREKORDY NA DZIEŃ:")
print(
    df.groupby("business_date")
      .size()
      .value_counts()
      .sort_index()
)
print("\nKOMPLETNOŚĆ DANYCH")

print("Liczba rekordów:", len(df))

print(
    "Liczba dni:",
    df["business_date"].nunique()
)

print(
    "Zakres dat:",
    df["business_date"].min(),
    "-",
    df["business_date"].max()
)

print("\nLiczba rekordów na dzień:")
print(
    df.groupby("business_date")
      .size()
      .value_counts()
      .sort_index()
)

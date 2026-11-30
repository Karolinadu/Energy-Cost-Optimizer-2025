
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

# Wczytanie cen energii
df = pd.read_csv(
    PROJECT_DIR / "rdn_2025_raw.csv"
)

# Konwersja dat
df["business_date"] = pd.to_datetime(
    df["business_date"]
)

# Godzina lokalna z przedziału period
df["hour"] = (
    df["period"]
    .str.slice(0, 2)
    .astype(int)
)

# Dzień tygodnia:
# 0 = poniedziałek, 6 = niedziela
df["weekday"] = df["business_date"].dt.day_of_week

# Czy zakład prowadzi produkcję?
df["production"] = (
    (df["weekday"] < 5) &
    (df["hour"] >= 6) &
    (df["hour"] < 22)
)

# Moc bazowa: 100 kW
# Moc produkcyjna: dodatkowe 300 kW
df["power_kw"] = 100 + (
    df["production"].astype(int) * 300
)

# Energia w 15 minut = moc * 0.25 h
df["consumption_mwh"] = (
    df["power_kw"] * 0.25 / 1000
)

# Koszt energii w danym okresie
df["energy_cost_pln"] = (
    df["consumption_mwh"] * df["csdac_pln"]
)

print("ROCZNE ZUŻYCIE ENERGII:")
print(round(df["consumption_mwh"].sum(), 2), "MWh")

print("\nROCZNY KOSZT ENERGII:")
print(round(df["energy_cost_pln"].sum(), 2), "PLN")

# Zapis danych
df.to_csv(
    PROJECT_DIR / "energy_consumption_2025.csv",
    index=False
)

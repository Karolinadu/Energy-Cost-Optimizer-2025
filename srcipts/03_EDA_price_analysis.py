
import pandas as pd
from pathlib import Path

# 1. Wczytanie danych
PROJECT_DIR = Path(__file__).resolve().parent
FILE = PROJECT_DIR / "rdn_2025_raw.csv"

df = pd.read_csv(FILE)

# 2. Konwersja dat
df["business_date"] = pd.to_datetime(
    df["business_date"]
)

df["dtime_utc"] = pd.to_datetime(
    df["dtime_utc"],
    utc=True
)

# 3. Dodanie miesiąca
df["month"] = df["business_date"].dt.month

# 4. Podstawowe statystyki cen
print("STATYSTYKI CEN ENERGII")
print(df["csdac_pln"].describe())

# 5. Średnia cena w poszczególnych miesiącach
monthly_prices = (
    df.groupby("month")["csdac_pln"]
    .mean()
    .round(2)
)

print("\nŚREDNIE CENY MIESIĘCZNE:")
print(monthly_prices)

# 6. Liczba okresów z cenami ujemnymi
negative_prices = (df["csdac_pln"] < 0).sum()

print("\nLiczba okresów z ceną ujemną:",
      negative_prices)

print(
    "Udział cen ujemnych:",
    round(negative_prices / len(df) * 100, 2),
    "%"
)

# WYKRESY

import matplotlib.pyplot as plt
import seaborn as sns

# Ustawienie stylu wykresów
sns.set_theme(style="whitegrid")

# 1. Średnie ceny miesięczne
plt.figure(figsize=(12, 6))

sns.barplot(
    x=monthly_prices.index,
    y=monthly_prices.values,
    color="steelblue"
)

plt.title("Średnie miesięczne ceny energii - 2025")
plt.xlabel("Miesiąc")
plt.ylabel("Cena [PLN/MWh]")

plt.tight_layout()
plt.show()

# 2. Rozkład cen energii
plt.figure(figsize=(12, 6))

sns.histplot(
    df["csdac_pln"],
    bins=80,
    kde=True
)

plt.title("Rozkład cen energii - 2025")
plt.xlabel("Cena [PLN/MWh]")
plt.ylabel("Liczba okresów 15-minutowych")

plt.tight_layout()
plt.show()




# ANALIZA GODZINOWA

# Wyodrębnienie godziny z kolumny period
df["hour"] = (
    df["period"]
    .str.slice(0, 2)
    .astype(int)
)

# Średnia cena dla każdej godziny
hourly_prices = (
    df.groupby("hour")["csdac_pln"]
    .mean()
)

print("\nŚREDNIE CENY WEDŁUG GODZINY:")
print(hourly_prices.round(2))

# Wykres
plt.figure(figsize=(12, 6))

sns.lineplot(
    x=hourly_prices.index,
    y=hourly_prices.values,
    marker="o"
)

plt.title("Średnie ceny energii według godziny - 2025")
plt.xlabel("Godzina")
plt.ylabel("Średnia cena [PLN/MWh]")
plt.xticks(range(24))
plt.grid(True)

plt.tight_layout()
plt.show()

# HEATMAPA CEN ENERGII

# Tabela: miesiące i godziny
heatmap_data = df.pivot_table(
    index="hour",
    columns="month",
    values="csdac_pln",
    aggfunc="mean"
)

# Rysowanie heatmapy
plt.figure(figsize=(14, 8))

sns.heatmap(
    heatmap_data,
    cmap="RdYlGn_r",
    annot=True,
    fmt=".0f",
    linewidths=0.3,
    cbar_kws={"label": "Cena [PLN/MWh]"}
)

plt.title(
    "Średnie ceny energii według godziny i miesiąca - 2025"
)

plt.xlabel("Miesiąc")
plt.ylabel("Godzina")

plt.tight_layout()
plt.show()

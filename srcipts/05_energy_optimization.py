
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

df = pd.read_csv(
    PROJECT_DIR / "energy_consumption_2025.csv"
)

# Przygotowanie danych
df["business_date"] = pd.to_datetime(
    df["business_date"]
)

df["optimized_mwh"] = df["consumption_mwh"].copy()

# Parametry modelu
FLEXIBLE_KW = 60
MAX_POWER_KW = 500
INTERVAL_H = 0.25

# Energia, którą można odjąć z okresu produkcji
flexible_mwh = FLEXIBLE_KW * INTERVAL_H / 1000

# Maksymalna energia w jednym okresie
max_interval_mwh = MAX_POWER_KW * INTERVAL_H / 1000

# Optymalizacja osobno dla każdego dnia

# OPTYMALIZACJA DZIENNEGO ZUŻYCIA

INTERVAL_H = 0.25
MIN_PRODUCTION_KW = 340
MAX_POWER_KW = 500

df["optimized_mwh"] = df["consumption_mwh"].copy()

for date, day in df.groupby("business_date"):

    production = day[day["production"] == True]

    if production.empty:
        continue

    # Całkowite zużycie energii podczas produkcji
    daily_energy = production["consumption_mwh"].sum()

    # Minimalne zużycie w okresach produkcji
    min_interval_mwh = (
        MIN_PRODUCTION_KW * INTERVAL_H / 1000
    )

    max_interval_mwh = (
        MAX_POWER_KW * INTERVAL_H / 1000
    )

    # Przypisanie minimalnego zużycia
    df.loc[production.index, "optimized_mwh"] = (
        min_interval_mwh
    )

    # Energia pozostająca do rozdzielenia
    remaining = (
        daily_energy -
        len(production) * min_interval_mwh
    )

    # Sortowanie od najtańszych okresów
    cheapest = production.sort_values(
        "csdac_pln"
    )

    # Przydzielanie energii do najtańszych okresów
    for idx in cheapest.index:

        available_capacity = (
            max_interval_mwh -
            df.loc[idx, "optimized_mwh"]
        )

        allocation = min(
            available_capacity,
            remaining
        )

        df.loc[idx, "optimized_mwh"] += allocation

        remaining -= allocation

        if remaining <= 1e-10:
            break

    if abs(remaining) > 1e-8:
        raise ValueError(
            f"Nie udało się rozdzielić energii: {date}"
        )


# Obliczenie kosztów
df["optimized_cost_pln"] = (
    df["optimized_mwh"] * df["csdac_pln"]
)

baseline_cost = df["energy_cost_pln"].sum()
optimized_cost = df["optimized_cost_pln"].sum()

savings = baseline_cost - optimized_cost
savings_pct = savings / baseline_cost * 100

print("KOSZT BAZOWY:", round(baseline_cost, 2), "PLN")
print("KOSZT PO OPTYMALIZACJI:",
      round(optimized_cost, 2), "PLN")
print("OSZCZĘDNOŚCI:", round(savings, 2), "PLN")
print("OSZCZĘDNOŚCI [%]:",
      round(savings_pct, 2), "%")

# Kontrola zachowania zużycia energii
print(
    "Różnica zużycia [MWh]:",
    round(
        df["consumption_mwh"].sum() -
        df["optimized_mwh"].sum(), 8
    )
)

df.to_csv(
    PROJECT_DIR / "energy_optimized_2025.csv",
    index=False
)


# KONTROLA POPRAWNOŚCI OPTYMALIZACJI

# 1. Zachowanie energii w każdym dniu
daily_check = df.groupby("business_date").agg(
    baseline=("consumption_mwh", "sum"),
    optimized=("optimized_mwh", "sum")
)

daily_check["difference"] = (
    daily_check["optimized"] -
    daily_check["baseline"]
)

print("\nMaksymalna dzienna różnica [MWh]:")
print(daily_check["difference"].abs().max())

# 2. Maksymalna moc
df["optimized_power_kw"] = (
    df["optimized_mwh"] * 1000 / 0.25
)

print("\nMaksymalna moc po optymalizacji [kW]:")
print(df["optimized_power_kw"].max())

# 3. Minimalna moc
print("\nMinimalna moc po optymalizacji [kW]:")
print(df["optimized_power_kw"].min())

# 4. Czy występują ujemne wartości zużycia?
print("\nLiczba ujemnych wartości zużycia:")
print((df["optimized_mwh"] < 0).sum())

# 5. Czy koszty faktycznie spadły?
print("\nCzy optymalizacja obniżyła koszty?")
print(optimized_cost <= baseline_cost)

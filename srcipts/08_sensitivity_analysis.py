
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

df = pd.read_csv(
    PROJECT_DIR / "energy_consumption_2025.csv"
)

df["business_date"] = pd.to_datetime(
    df["business_date"]
)

# Parametry modelu
BASE_POWER_KW = 100
PRODUCTION_POWER_KW = 300
MAX_POWER_KW = 500
INTERVAL_H = 0.25

baseline_cost = df["energy_cost_pln"].sum()

results = []

# Analiza trzech poziomów elastyczności
for flexibility in [0.10, 0.20, 0.30]:

    scenario = df.copy()

    scenario["optimized_mwh"] = (
        scenario["consumption_mwh"].copy()
    )

    min_power_kw = (
        BASE_POWER_KW
        + PRODUCTION_POWER_KW * (1 - flexibility)
    )

    min_mwh = min_power_kw * INTERVAL_H / 1000
    max_mwh = MAX_POWER_KW * INTERVAL_H / 1000

    for date, day in scenario.groupby("business_date"):

        production = day[
            day["production"] == True
        ]

        if production.empty:
            continue

        daily_energy = (
            production["consumption_mwh"].sum()
        )

        scenario.loc[
            production.index, "optimized_mwh"
        ] = min_mwh

        remaining = (
            daily_energy
            - len(production) * min_mwh
        )

        cheapest = production.sort_values(
            "csdac_pln"
        )

        for idx in cheapest.index:

            capacity = (
                max_mwh
                - scenario.loc[idx, "optimized_mwh"]
            )

            allocation = min(capacity, remaining)

            scenario.loc[idx, "optimized_mwh"] += allocation
            remaining -= allocation

            if remaining <= 1e-10:
                break

        if abs(remaining) > 1e-8:
            raise ValueError(
                f"Nie zachowano energii: {date}"
            )

    # Koszt po optymalizacji
    optimized_cost = (
        scenario["optimized_mwh"]
        * scenario["csdac_pln"]
    ).sum()

    savings = baseline_cost - optimized_cost

    results.append({
        "flexibility_pct": flexibility * 100,
        "optimized_cost_pln": optimized_cost,
        "savings_pln": savings,
        "savings_pct": savings / baseline_cost * 100
    })

# Tabela wyników
results_df = pd.DataFrame(results)

print("\nANALIZA WRAŻLIWOŚCI:")
print(results_df.round(2).to_string(index=False))

# Wykres
plt.figure(figsize=(10, 6))

plt.bar(
    results_df["flexibility_pct"].astype(str) + "%",
    results_df["savings_pln"]
)

plt.title(
    "Potencjalne oszczędności a elastyczność zużycia"
)
plt.xlabel("Elastyczność produkcji")
plt.ylabel("Roczne oszczędności [PLN]")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()

# Zapis wyników
results_df.to_csv(
    PROJECT_DIR / "sensitivity_analysis_2025.csv",
    index=False
)

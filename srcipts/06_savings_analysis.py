
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Wczytanie danych
PROJECT_DIR = Path(__file__).resolve().parent

df = pd.read_csv(
    PROJECT_DIR / "energy_optimized_2025.csv"
)

# 2. Konwersja dat
df["business_date"] = pd.to_datetime(
    df["business_date"]
)

# 3. Dodanie miesiąca
df["month"] = df["business_date"].dt.month

# 4. Agregacja kosztów miesięcznych
monthly = df.groupby("month").agg(
    baseline_cost=("energy_cost_pln", "sum"),
    optimized_cost=("optimized_cost_pln", "sum")
)

# 5. Obliczenie oszczędności
monthly["savings_pln"] = (
    monthly["baseline_cost"] -
    monthly["optimized_cost"]
)

monthly["savings_pct"] = (
    monthly["savings_pln"] /
    monthly["baseline_cost"] * 100
)

print("\nOSZCZĘDNOŚCI MIESIĘCZNE:")
print(monthly.round(2))

# 6. Wykres miesięcznych oszczędności
plt.figure(figsize=(12, 6))

plt.bar(
    monthly.index,
    monthly["savings_pln"]
)

for month, value in monthly["savings_pln"].items():
    plt.text(
        month,
        value + 80,
        f"{value:,.0f} zł",
        ha="center",
        fontsize=9
    )

plt.title("Potencjalne miesięczne oszczędności kosztów zakupu energii – 2025")
plt.xlabel("Miesiąc")
plt.ylabel("Oszczędności [PLN]")
plt.xticks(range(1, 13))
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()

# 7. Zapis wyników
monthly.to_csv(
    PROJECT_DIR / "monthly_savings_2025.csv"
)

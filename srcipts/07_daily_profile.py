
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

df = pd.read_csv(
    PROJECT_DIR / "energy_optimized_2025.csv"
)

# Wybieramy przykładowy dzień roboczy
selected_date = "2025-06-18"

day = df[
    df["business_date"] == selected_date
].copy()

# Obliczenie mocy przed i po optymalizacji
day["baseline_kw"] = (
    day["consumption_mwh"] * 1000 / 0.25
)

day["optimized_kw"] = (
    day["optimized_mwh"] * 1000 / 0.25
)

# Kolejność okresów według czasu
day = day.sort_values("dtime_utc")

# Wykres porównawczy

# Wykres mocy i cen energii

fig, ax1 = plt.subplots(figsize=(15, 7))

x = range(len(day))

# Moc przed optymalizacją
line1 = ax1.step(
    x,
    day["baseline_kw"],
    where="post",
    label="Moc przed optymalizacją",
    linewidth=2,
    color="steelblue"
)

# Moc po optymalizacji
line2 = ax1.step(
    x,
    day["optimized_kw"],
    where="post",
    label="Moc po optymalizacji",
    linewidth=2,
    color="darkorange"
)

ax1.set_xlabel("Godzina")
ax1.set_ylabel("Moc [kW]")
ax1.set_ylim(0, 600)
ax1.grid(alpha=0.25)

# Druga oś - cena energii
ax2 = ax1.twinx()

line3 = ax2.plot(
    x,
    day["csdac_pln"],
    label="Cena energii",
    color="forestgreen",
    alpha=0.75,
    linewidth=1.5
)

ax2.set_ylabel("Cena energii [PLN/MWh]")

# Etykiety godzin na osi X
tick_positions = list(range(0, len(day), 8))
tick_labels = (
    day.iloc[tick_positions]["period"]
    .str.slice(0, 5)
)

ax1.set_xticks(tick_positions)
ax1.set_xticklabels(tick_labels)

# Wspólna legenda
lines = (
    line1[0], line2[0], line3[0]
)
labels = [line.get_label() for line in lines]

ax1.legend(lines, labels, loc="upper left")

plt.title(
    f"Profil mocy i ceny energii - {selected_date}"
)

plt.tight_layout()
plt.show()

# Koszty dla wybranego dnia
baseline = day["energy_cost_pln"].sum()
optimized = day["optimized_cost_pln"].sum()

print("Data:", selected_date)
print("Koszt bazowy:", round(baseline, 2), "zł")
print("Koszt zoptymalizowany:", round(optimized, 2), "zł")
print("Oszczędności:", round(baseline - optimized, 2), "zł")

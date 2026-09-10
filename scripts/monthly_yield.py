"""Monthly energy yield and soiling loss from data/generation_2026.csv."""
import csv
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(root / "data" / "generation_2026.csv")))

monthly = defaultdict(float)
for r in rows:
    monthly[r["date"][:7]] += float(r["energy_kwh"])

# specific yield = kWh per kWh/m2 of irradiation, clean vs dusty days
clean = [float(r["energy_kwh"]) / float(r["irradiation_kwh_m2"]) for r in rows if r["array_state"] == "clean"]
dusty = [float(r["energy_kwh"]) / float(r["irradiation_kwh_m2"]) for r in rows if r["array_state"] == "dusty"]
loss = 1 - (sum(dusty) / len(dusty)) / (sum(clean) / len(clean))

(root / "results").mkdir(exist_ok=True)
with open(root / "results" / "monthly.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["month", "energy_kwh"])
    for m, e in sorted(monthly.items()):
        w.writerow([m, round(e, 1)])
    w.writerow(["soiling_loss", f"{loss:.1%}"])
print(f"results/monthly.csv written; soiling loss {loss:.1%}")

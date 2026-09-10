# Rooftop solar for the Roumieh campus — INFO102 project

Ninety-two days of measured generation from a 38 kWp rooftop photovoltaic
array (180 m² of modules), June–August 2026, with the question every building
in Lebanon asks: how much of the generator bill can the roof replace, and what
did the July dust storm cost us?

## Contents

| Folder | What is in it |
|---|---|
| `data/` | `generation_2026.csv` — one row per day: irradiation, energy, ambient max, array state |
| `scripts/` | `monthly_yield.py` — monthly energy and the soiling loss |
| `report/` | `main.tex`, `refs.bib`, `figures/` — the LaTeX report |
| `AI_usage_log.xlsx` | every AI-assisted step and how it was verified |

## How to run

```bash
python scripts/monthly_yield.py       # writes results/monthly.csv
cd report && latexmk -pdf main.tex    # builds report/main.pdf
```

## Units and conventions

- Dates are ISO 8601 (`2026-06-01`). Energy in kWh, irradiation in kWh/m², temperature in °C.
- Never edit `data/generation_2026.csv` by hand; cleaning lives in `scripts/`.
- One task per commit; the message says *what* and *why*.

## Sources

Standards, datasheets and papers are cited in `report/refs.bib`.

# SRS-MONOCEF1g — Batch Creation Calculator

Automates batch calculation for **Ceftriaxone for Injection IP 1 g (Monocef 1 g)** based on raw material potency and batch quantity.

## Calculation Rules
1. **Fill Weight per Vial (mg):** `(Strength in mg × 1000) / Potency (mcg/mg)` — rounded to **3 decimal places**.
2. **Theoretical Vials:** `(Batch Size in Kg × 1000 × 1000) / Fill Weight` — rounded to the nearest **natural number**.
3. **Min & Max Fill Weight (mg):** `Fill Weight ± Range %` (default `± 2%`) — rounded to **3 decimal places**.

## Requirements
- Python 3.6+ (Uses only standard built-in libraries; no `pip install` needed).

## How to Run
```bash
python batch_calculator.py

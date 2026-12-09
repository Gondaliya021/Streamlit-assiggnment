import numpy as np
import pandas as pd

np.random.seed(42)

months = pd.date_range("2024-01-01", periods=24, freq="MS")
base = {"A": 1800, "B": 2100, "C": 2400, "D": 2600}

rows = []
for block in ["A", "B", "C", "D"]:
    for month in months:
        units = base[block]
        if month.month in [4, 5, 6]:
            units = units + 300          # summer months use more power
        units = round(units + np.random.normal(0, 80), 1)
        rows.append([month, block, units, round(units * 7.5, 2)])

df = pd.DataFrame(rows, columns=["month", "block", "units_kwh", "bill_inr"])
df.to_csv("society_power.csv", index=False)
print("Saved society_power.csv with shape", df.shape)

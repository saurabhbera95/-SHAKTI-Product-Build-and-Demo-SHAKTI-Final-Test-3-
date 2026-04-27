import pandas as pd
import numpy as np

np.random.seed(42)

devices = ["S1","S2","S3","S4","S5"]
regions = {"S1":"North","S2":"South","S3":"West","S4":"East","S5":"Central"}

rows = []
ts = pd.date_range("2026-01-01", periods=120, freq="h")

for t in ts:
    for d in devices:
        supply = np.random.randint(80, 160)
        demand = supply + np.random.randint(-30, 40)
        renewable = np.random.randint(10, 80)

        rows.append({
            "timestamp": t,
            "device_id": d,
            "region": regions[d],
            "supply": supply,
            "demand": demand,
            "renewable": renewable
        })

df = pd.DataFrame(rows)
df.to_csv("data/energy.csv", index=False)

print("Dataset created")
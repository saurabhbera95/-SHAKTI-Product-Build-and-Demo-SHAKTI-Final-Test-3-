def compute_metrics(row):
    efficiency = (row["supply"] - row["demand"]) / max(row["supply"], 1)
    renewable_ratio = row["renewable"] / max(row["supply"], 1)
    return efficiency, renewable_ratio
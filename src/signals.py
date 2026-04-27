def classify_grid(row):
    if row["supply"] < row["demand"]:
        return "DEFICIT"
    elif row["supply"] > row["demand"]:
        return "SURPLUS"
    return "BALANCED"

def band(val, low, medium):
    if val < low:
        return "LOW"
    elif val < medium:
        return "MEDIUM"
    return "HIGH"

def generate_signals(row, prev, cfg):
    signals = {}

    signals["grid_state"] = classify_grid(row)

    signals["efficiency_band"] = band(
        row["efficiency"],
        cfg["bands"]["efficiency"]["low"],
        cfg["bands"]["efficiency"]["medium"]
    )

    signals["renewable_band"] = band(
        row["renewable_ratio"],
        cfg["bands"]["renewable"]["low"],
        cfg["bands"]["renewable"]["medium"]
    )

    if prev is not None:
        spike = (row["demand"] - prev["demand"]) / max(prev["demand"], 1)
        signals["demand_spike"] = spike > cfg["thresholds"]["spike_pct"]
    else:
        signals["demand_spike"] = False

    return signals

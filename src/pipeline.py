from .validation import validate
from .metrics import compute_metrics
from .signals import generate_signals
from .routing import route
from .trace import build_trace

def run_pipeline(df, cfg):
    results = []
    prev_map = {}

    for _, row in df.iterrows():
        row = row.copy()

        status, reasons = validate(row, cfg)

        if status == "REJECT":
            results.append({
                "timestamp": str(row["timestamp"]),
                "status": status,
                "reasons": reasons,
                "signals": {},
                "actions": [],
                "trace": build_trace(row, status, reasons, {})
            })
            continue

        eff, ren = compute_metrics(row)
        row["efficiency"] = eff
        row["renewable_ratio"] = ren

        prev = prev_map.get(row["device_id"])

        signals = generate_signals(row, prev, cfg)
        actions = route(row, signals)

        results.append({
            "device_id": row["device_id"],
            "status": status,
            "signals": signals,
            "actions": actions,
            "trace": build_trace(row, status, reasons, signals)
        })

        prev_map[row["device_id"]] = row

    return results
def build_trace(row, status, reasons, signals):
    data = row.to_dict()

    if "timestamp" in data:
        data["timestamp"] = str(data["timestamp"])

    return {
        "input": data,
        "status": status,
        "reasons": reasons,
        "signals": signals
    }
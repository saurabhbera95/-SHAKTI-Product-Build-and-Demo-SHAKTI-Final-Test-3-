def validate(row, cfg):
    reasons = []

    if row["supply"] <= 0 or row["demand"] <= 0:
        reasons.append("NON_POSITIVE_VALUES")

    if row["supply"] > cfg["validation"]["max_supply"]:
        reasons.append("EXTREME_SUPPLY")

    if row["demand"] > cfg["validation"]["max_demand"]:
        reasons.append("EXTREME_DEMAND")

    if reasons:
        return "REJECT", reasons

    if row["supply"] < row["demand"]:
        return "FLAG", ["DEFICIT"]

    return "ALLOW", []
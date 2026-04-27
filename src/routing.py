def route(row, signals):
    actions = []

    if signals["grid_state"] == "DEFICIT":
        actions.append(f"GRID_OPERATOR_{row['region']}")

    if signals["efficiency_band"] == "LOW":
        actions.append("MAINTENANCE_TEAM")

    if signals["renewable_band"] == "LOW":
        actions.append("SUSTAINABILITY_TEAM")

    if signals["demand_spike"]:
        actions.append("CONTROL_ROOM")

    return actions
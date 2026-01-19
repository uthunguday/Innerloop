def compute_daily_risk(entry, baseline):
    risk = 0

    for key in ["energy", "focus", "sleep"]:
        deviation = abs(entry[key] - baseline[key]["mean"])
        if deviation > baseline[key]["std"]:
            risk += deviation

    if entry["avoidance"]:
        risk += 1.5

    return risk

print("risk.py loaded")

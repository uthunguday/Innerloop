def explain(entry, baseline):
    reasons = []

    for key in ["energy", "focus", "sleep"]:
        if abs(entry[key] - baseline[key]["mean"]) > baseline[key]["std"]:
            reasons.append(f"{key} deviated from personal baseline")

    if entry["avoidance"]:
        reasons.append("avoidance behavior detected")

    return reasons

print("explain.py loaded")

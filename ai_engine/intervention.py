def decide_intervention(tsi, change_points, improvement):
    if tsi > 60:
        return None

    if not change_points:
        return None

    if improvement < 3:
        return None

    return {
        "message": "Trajectory instability detected. A small stabilizing action now can help.",
        "action": "Prioritize consistent sleep tonight (even 30–60 mins earlier).",
        "confidence": "High"
    }

print("intervention.py loaded")

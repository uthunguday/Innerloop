def compute_tsi(risk_history):
    max_risk = 20  # normalization cap
    total_risk = sum(risk_history)
    tsi = 100 - min((total_risk / max_risk) * 100, 100)
    return round(tsi, 2)

print("tsi.py loaded")

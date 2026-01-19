from copy import deepcopy
from ai_engine.risk import compute_daily_risk
from ai_engine.tsi import compute_tsi

def simulate_counterfactual(data, baseline, change):
    modified_data = deepcopy(data)

    # Apply change to last day only
    for key, value in change.items():
        modified_data[-1][key] = value

    risk_history = []
    for day in modified_data:
        risk = compute_daily_risk(day, baseline)
        risk_history.append(risk)

    return compute_tsi(risk_history)

print("counterfactual.py loaded")

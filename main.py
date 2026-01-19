print("MAIN FILE STARTED")

import json
from ai_engine.baseline import build_baseline
from ai_engine.risk import compute_daily_risk
from ai_engine.tsi import compute_tsi
from ai_engine.explain import explain
from ai_engine.change_point import detect_change_point, detect_sustained_drift
from ai_engine.counterfactual import simulate_counterfactual
from ai_engine.intervention import decide_intervention


with open("data/sample_data.json") as f:
    data = json.load(f)

baseline = build_baseline(data)

risk_history = []
change_points = []

for day in data:
    risk = compute_daily_risk(day, baseline)
    risk_history.append(risk)

    if detect_change_point(risk_history) or detect_sustained_drift(risk_history):
        change_points.append(day["day"])


tsi = compute_tsi(risk_history)

print("Trajectory Stability Index (TSI):", tsi)
print("\nExplanation for last day:")
for reason in explain(data[-1], baseline):
    print("-", reason)

print("\nCounterfactual Analysis:")

better_sleep_tsi = simulate_counterfactual(
    data,
    baseline,
    {"sleep": 7}
)

print("If sleep was 7 hrs → TSI:", better_sleep_tsi)
print("Improvement:", round(better_sleep_tsi - tsi, 2))

intervention = decide_intervention(
    tsi,
    change_points,
    better_sleep_tsi - tsi
)

if intervention:
    print("\nINTERVENTION SUGGESTED:")
    print("Message:", intervention["message"])
    print("Action:", intervention["action"])
    print("Confidence:", intervention["confidence"])
else:
    print("\nNo intervention needed at this time.")

print("\nChange points detected on days:", change_points)
#debuging
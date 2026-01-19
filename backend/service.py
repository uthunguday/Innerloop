from ai_engine.baseline import build_baseline
from ai_engine.risk import compute_daily_risk
from ai_engine.tsi import compute_tsi
from ai_engine.explain import explain
from ai_engine.change_point import detect_change_point, detect_sustained_drift
from ai_engine.counterfactual import simulate_counterfactual
from ai_engine.intervention import decide_intervention

def analyze(entries):
    data = [e.dict() for e in entries]

    baseline = build_baseline(data)

    risk_history = []
    change_points = []

    for day in data:
        risk = compute_daily_risk(day, baseline)
        risk_history.append(risk)

        if detect_change_point(risk_history) or detect_sustained_drift(risk_history):
            change_points.append(day["day"])

    tsi = compute_tsi(risk_history)
    explanation = explain(data[-1], baseline)

    better_sleep_tsi = simulate_counterfactual(
        data, baseline, {"sleep": 7}
    )

    intervention = decide_intervention(
        tsi,
        change_points,
        better_sleep_tsi - tsi
    )

    return {
        "tsi": tsi,
        "reasons": explanation,
        "change_points": change_points,
        "counterfactual_sleep_tsi": better_sleep_tsi,
        "intervention": intervention
    }

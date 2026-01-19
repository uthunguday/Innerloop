import statistics

def build_baseline(data, days=3):
    baseline = {}
    for key in ["energy", "focus", "sleep"]:
        values = [d[key] for d in data[:days]]
        baseline[key] = {
            "mean": statistics.mean(values),
            "std": statistics.pstdev(values) or 0.1
        }
    return baseline

print("baseline.py loaded")
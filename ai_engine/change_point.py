def detect_change_point(history, window=3, threshold=1.2):
    if len(history) < window * 2:
        return False

    recent = history[-window:]
    previous = history[-window*2:-window]

    recent_avg = sum(recent) / window
    previous_avg = sum(previous) / window

    return (recent_avg - previous_avg) > threshold


def detect_sustained_drift(history, window=3):
    if len(history) < window:
        return False

    recent = history[-window:]
    increasing = all(recent[i] <= recent[i+1] for i in range(len(recent)-1))

    return increasing and sum(recent) > 3

print("change_point.py loaded")

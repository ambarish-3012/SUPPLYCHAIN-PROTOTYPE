from datetime import datetime

def _time_weight(days_until_eta: int) -> float:
    if days_until_eta <= 5:
        return 1.5
    if days_until_eta <= 14:
        return 1.2
    return 0.8

def score_risk(event, shipments):
    severity = int(event.get("severity", 3))
    scored = []
    for s in shipments:
        try:
            value = float(s.get("value", 0))
        except Exception:
            value = 0.0

        if value <= 200000:
            vw = 0.7
        elif value <= 400000:
            vw = 1.0
        else:
            vw = 1.3

        try:
            eta = datetime.strptime(str(s["eta_planned"]), "%Y-%m-%d").date()
            days = (eta - datetime.utcnow().date()).days
        except Exception:
            days = 14
        tw = _time_weight(days)

        score = round(severity * vw * tw, 2)
        s_out = {**s, "risk_score": score, "days_to_eta": days}
        scored.append(s_out)
    return scored

def analyze_row(row):
    factors = []

    speed = row["speed"]
    ttc = row["ttc"]
    brake = row["brake_force"]
    weather = row["weather"]

    # TTC-based risk
    if ttc < 1.0:
        risk = "High"
        factors.append("Critical TTC")
    elif ttc < 2.0:
        risk = "Medium"
        factors.append("Low TTC")
    else:
        risk = "Low"

    # Speed impact
    if speed > 50:
        factors.append("High speed")

    # Brake behavior
    if ttc < 1.5 and brake < 0.3:
        factors.append("Insufficient braking")

    # Weather
    if weather in ["rain", "fog"]:
        factors.append("Reduced visibility")

    # Alerts
    if row["fcw"] == 1:
        factors.append("FCW triggered")

    if row["fca"] == 1:
        factors.append("FCA active")

    return {
        "risk_level": risk,
        "factors": list(set(factors))
    }


def classify_scenario(row, analysis):
    if analysis["risk_level"] == "High":
        return "Collision Risk"
    elif "High speed" in analysis["factors"]:
        return "Aggressive Driving"
    else:
        return "Normal Driving"
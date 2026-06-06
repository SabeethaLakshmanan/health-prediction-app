def predict_health(glucose, haemoglobin, cholesterol):
    risks = []

    if glucose > 140:
        risks.append("Diabetes Risk")

    if cholesterol > 240:
        risks.append("High Cholesterol")

    if haemoglobin < 10:
        risks.append("Anemia")

    if not risks:
        return "Healthy"

    return ", ".join(risks)
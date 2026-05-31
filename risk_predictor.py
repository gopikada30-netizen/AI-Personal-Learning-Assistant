def predict_risk(score, total):

    percentage = (score / total) * 100

    if percentage >= 80:
        return "Low Risk"

    elif percentage >= 50:
        return "Medium Risk"

    else:
        return "High Risk"
   
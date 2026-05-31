def learning_recommendation(score, total):

    percentage = (score / total) * 100

    if percentage >= 80:
        return "Excellent! Revise after 10 days."

    elif percentage >= 50:
        return "Good! Revise after 5 days."

    else:
        return "Weak topic detected. Study again and take another quiz."
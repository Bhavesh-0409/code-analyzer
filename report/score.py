def calculate_code_score(reports):
    score = 100

    for _, data in reports.items():
        if data["complexity"] > 5:
            score -= (data["complexity"] - 5) * 2

        score -= len(data["security"]) * 10

        score -= len(data["performance"]) * 5

        score -= len(data["dead_code"]) * 3

    return max(score, 0)

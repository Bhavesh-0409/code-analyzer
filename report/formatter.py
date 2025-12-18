from report.score import calculate_code_score

def print_report(reports):
    for fn, data in reports.items():
        print(f"\n🔍 Function: {fn}")
        print(f"  Complexity: {data['complexity']}")

        if data["security"]:
            print("  ⚠ Security:")
            for s in data["security"]:
                print("   -", s)

        if data["performance"]:
            print("  ⚡ Performance:")
            for p in data["performance"]:
                print("   -", p)

        if data["dead_code"]:
            print("  ☠ Dead Code:")
            for d in data["dead_code"]:
                print("   -", d)

    # ---- CODE SCORE ----
    score = calculate_code_score(reports)

    if score >= 85:
        grade = "Excellent"
    elif score >= 70:
        grade = "Good"
    else:
        grade = "Needs Improvement"

    print("\n📊 Overall Code Score:", score, "/ 100", f"({grade})")

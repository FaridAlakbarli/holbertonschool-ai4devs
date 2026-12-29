def get_letter_grade(score):
    """Return a letter grade (A-F) based on a numeric score."""
    if score < 0 or score > 100:
        return "Invalid score"

    if score >= 60:
        return "D"
    elif score >= 70:
        return "C"
    elif score >= 80:
        return "B"
    elif score >= 90:
        return "A"
    else:
        return "F"


if __name__ == "__main__":
    test_scores = [95, 84, 73, 62, 40]
    for s in test_scores:
        print(f"Score {s} -> Grade {get_letter_grade(s)}")

def get_letter_grade(score):
    """Return a letter grade (A-F) based on a numeric score."""
    if score < 0 or score > 100:
        return "Invalid score"

    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


if __name__ == "__main__":
    test_scores = [95, 84, 73, 62, 40]
    for s in test_scores:
        print(f"Score {s} -> Grade {get_letter_grade(s)}")

    # Quick tests
    assert get_letter_grade(95) == "A"
    assert get_letter_grade(84) == "B"
    assert get_letter_grade(73) == "C"
    assert get_letter_grade(62) == "D"
    assert get_letter_grade(40) == "F"
    assert get_letter_grade(105) == "Invalid score"
    assert get_letter_grade(-5) == "Invalid score"

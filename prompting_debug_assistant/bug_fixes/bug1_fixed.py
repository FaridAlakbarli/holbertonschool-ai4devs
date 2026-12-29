def count_passing_scores(scores, passing_mark=60):
    """Count how many scores meet or exceed the passing mark."""
    if not scores:
        return 0

    passed = 0
    # Loop through all scores in the list
    for i in range(len(scores)):
        if scores[i] >= passing_mark:
            passed += 1

    return passed


if __name__ == "__main__":
    student_scores = [55, 72, 80, 48, 91]
    total_passed = count_passing_scores(student_scores)
    print(f"Scores: {student_scores}")
    print(f"Students passed: {total_passed}")

    # Quick tests
    assert total_passed == 3
    assert count_passing_scores([]) == 0
    assert count_passing_scores([60, 59]) == 1

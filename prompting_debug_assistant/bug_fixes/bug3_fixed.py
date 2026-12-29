def calculate_average(numbers):
    """Calculate and return the average of a list of numbers."""
    if not numbers:
        return 0

    total = 0
    for num in numbers:
        total += num

    average = total / len(numbers)
    return round(average, 2)


def print_report(label, values):
    """Print a short summary report for a list of values."""
    avg = calculate_average(values)
    print(f"{label}: count={len(values)}, average={avg}")


if __name__ == "__main__":
    monday_sales = [120, 85, 200, 145]
    tuesday_sales = []

    print_report("Monday", monday_sales)
    print_report("Tuesday", tuesday_sales)

    # Quick tests
    assert calculate_average(monday_sales) == 137.5
    assert calculate_average(tuesday_sales) == 0

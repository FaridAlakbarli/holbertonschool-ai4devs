Bug Reports

This document summarizes the debugging process, root causes, resolutions, and lessons learned for all five buggy code snippets in prompting_debug_assistant/bug_snippets/.

Bug Report – bug1.py

File Name: bug1.py

Summary: Off-by-one error in the for loop.

Root Cause: The loop used range(len(scores) - 1), which stopped one index too early and skipped the last item (91) in the list. For [55, 72, 80, 48, 91], it returned 2 instead of 3.

Resolution:

AI Suggestion: Remove - 1 so the loop runs across range(len(scores)).

Manual Edits: None.

Before:

for i in range(len(scores) - 1):


After:

for i in range(len(scores)):


Lesson Learned: Always double-check loop boundaries and test with the last element of a list to catch off-by-one errors.

Bug Report – bug2.py

File Name: bug2.py

Summary: Logical error caused by incorrect order of if/elif conditions.

Root Cause: Python evaluates if/elif statements from top to bottom and stops at the first true condition. Because score >= 60 was checked first, every passing score (95, 84, 73, 62) matched >= 60 and returned "D".

Resolution:

AI Suggestion: Reorder the conditions from highest (>= 90) down to lowest (>= 60).

Manual Edits: None.

Before:

if score >= 60:
    return "D"
elif score >= 70:
    return "C"
elif score >= 80:
    return "B"
elif score >= 90:
    return "A"


After:

if score >= 90:
    return "A"
elif score >= 80:
    return "B"
elif score >= 70:
    return "C"
elif score >= 60:
    return "D"


Lesson Learned: When using overlapping if/elif thresholds, always order conditions from most specific (highest) to least specific (lowest).

Bug Report – bug3.py

File Name: bug3.py

Summary: Runtime exception (ZeroDivisionError) on empty input.

Root Cause: calculate_average divided total by len(numbers) without checking whether the list was empty. Passing tuesday_sales = [] caused a division by zero crash.

Resolution:

AI Suggestion: Add an empty-list guard at the start of calculate_average returning 0.

Manual Edits: None.

Before:

def calculate_average(numbers):
    """Calculate and return the average of a list of numbers."""
    total = 0


After:

def calculate_average(numbers):
    """Calculate and return the average of a list of numbers."""
    if not numbers:
        return 0

    total = 0


Lesson Learned: Always validate edge cases like empty lists before performing division or other risky operations.

Bug Report – bug4.js

File Name: bug4.js

Summary: Misuse of data types resulting in string concatenation instead of addition.

Root Cause: Each item's price was stored as a string ("12.50", "2.50", "30.00"). In JavaScript, using + with a string joins text together instead of adding numbers, turning the total into "012.502.5030.00".

Resolution:

AI Suggestion: Convert each item.price to a number using Number(item.price) inside the loop and format the printed total with .toFixed(2).

Manual Edits: None.

Before:

total = total + item.price;


After:

total = total + Number(item.price);


Lesson Learned: Always verify data types before doing math in JavaScript, because + behaves differently for strings and numbers.

Bug Report – bug5.sh

File Name: bug5.sh

Summary: Syntax error in Bash conditional block.

Root Cause: The if ... else block was missing its required closing fi keyword before echo "Check complete.", causing Bash to stop with syntax error: unexpected end of file.

Resolution:

AI Suggestion: Add the missing fi keyword right after echo "Please create $TARGET_FILE first.".

Manual Edits: None.

Before:

else
    echo "File not found."
    echo "Please create $TARGET_FILE first."

echo "Check complete."


After:

else
    echo "File not found."
    echo "Please create $TARGET_FILE first."
fi

echo "Check complete."


Lesson Learned: In Bash, always make sure every if block is properly closed with fi before running the script.

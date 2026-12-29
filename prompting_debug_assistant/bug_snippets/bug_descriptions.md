# Bug Descriptions

This file describes the 5 buggy code snippets saved in `bug_snippets/`. All code snippets are kept in separate files and each one contains one intentional bug.

## Bug 1 – bug1.py
**Intended Behavior**: Count how many student scores in a list are greater than or equal to the passing mark (60).
**Issue Type**: Off-by-one error (loop logic).
**Notes**: The loop uses `range(len(scores) - 1)`, which skips the last item (`91`). For `[55, 72, 80, 48, 91]`, it returns `2` instead of `3`.

## Bug 2 – bug2.py
**Intended Behavior**: Convert a numeric score (0–100) into the correct letter grade (`A` for 90+, `B` for 80+, `C` for 70+, `D` for 60+, `F` below 60).
**Issue Type**: Logical error.
**Notes**: The `if/elif` checks go from lowest (`>= 60`) to highest (`>= 90`), so any passing score matches `>= 60` first and returns `"D"` (for example, `95` returns `"D"` instead of `"A"`).

## Bug 3 – bug3.py
**Intended Behavior**: Calculate and print the average daily sales for a list of sale amounts, safely handling days with no sales.
**Issue Type**: Runtime exception (`ZeroDivisionError`).
**Notes**: Works for `monday_sales`, but crashes on `tuesday_sales = []` when dividing `total` by `len(numbers)` (0).

## Bug 4 – bug4.js
**Intended Behavior**: Add up the prices of all items in the shopping cart and print the numeric total (`45.00`).
**Issue Type**: Misuse of data types.
**Notes**: Each item's `price` is stored as a string (`"12.50"`, `"2.50"`, `"30.00"`). In JavaScript, `+` joins text instead of adding numbers when one side is a string, so the output becomes `"012.502.5030.00"`.

## Bug 5 – bug5.sh
**Intended Behavior**: Check whether `notes.txt` exists, print its line count if found (or a message if missing), and then print `"Check complete."`.
**Issue Type**: Syntax error (intentional).
**Notes**: The closing `fi` keyword at the end of the `if ... else` block was intentionally removed to create a syntax error. Bash stops with `syntax error: unexpected end of file` before running the script.

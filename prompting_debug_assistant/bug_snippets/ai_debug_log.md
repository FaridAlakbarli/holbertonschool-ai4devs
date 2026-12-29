# AI Debug Log

Prompt used for each snippet:
> "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

## Bug 1 – bug1.py
**AI Diagnosis**: Off-by-one error. The loop uses `range(len(scores) - 1)`, which stops one item too early and skips the last score (`91`). For `[55, 72, 80, 48, 91]`, it returns `2` instead of `3`.
**Suggested Fix**: Change `for i in range(len(scores) - 1):` to `for i in range(len(scores)):`.
**Alternative Fixes Tested**: Replaced the index loop with `for score in scores:` and `if score >= passing_mark:`. Both fixes return `3`.
**Result**: Fix works as expected. Output shows `Students passed: 3`.

## Bug 2 – bug2.py
**AI Diagnosis**: Logical error. Python checks `if/elif` lines from top to bottom and stops at the first true condition. Because `score >= 60` is checked first, every passing score (`95`, `84`, `73`, `62`) matches `>= 60` and returns `"D"`.
**Suggested Fix**: Reorder the conditions from highest to lowest: `>= 90` returns `"A"`, `>= 80` returns `"B"`, `>= 70` returns `"C"`, `>= 60` returns `"D"`, and `else` returns `"F"`.
**Alternative Fixes Tested**: Used explicit number ranges (such as `elif 80 <= score < 90:`). Both fixes return the right grades; ordering from highest to lowest is simpler to read.
**Result**: Fix works as expected (`95 -> A`, `84 -> B`, `73 -> C`, `62 -> D`, `40 -> F`).

## Bug 3 – bug3.py
**AI Diagnosis**: Runtime exception (`ZeroDivisionError`). When `calculate_average` receives an empty list (`tuesday_sales = []`), `len(numbers)` is `0`, so `total / len(numbers)` crashes the program.
**Suggested Fix**: Add an empty-list check at the top of `calculate_average`:
`if not numbers: return 0`.
**Alternative Fixes Tested**: Wrapped `average = total / len(numbers)` in a `try / except ZeroDivisionError:` block returning `0`. Both stop the crash; checking `if not numbers:` first is cleaner.
**Result**: Fix works as expected (`Monday: count=4, average=137.5` and `Tuesday: count=0, average=0`).

## Bug 4 – bug4.js
**AI Diagnosis**: Misuse of data types. Each `price` is stored as a string (`"12.50"`, `"2.50"`, `"30.00"`) instead of a number. In JavaScript, `+` joins text when one side is a string, so the result becomes `"012.502.5030.00"` instead of `45.00`.
**Suggested Fix**: Convert each price to a number inside the loop with `total = total + Number(item.price);` and print `finalTotal.toFixed(2)` to format the output as `45.00`.
**Alternative Fixes Tested**: Removed the quotes around each price in `cart` (for example, `price: 12.50`) and also tested `parseFloat(item.price)`. Using `Number(item.price)` works even if prices arrive as strings.
**Result**: Fix works as expected (`Actual total: 45.00`).

## Bug 5 – bug5.sh
**AI Diagnosis**: Syntax error (intentional bug). In Bash, every `if` block must end with `fi`. The closing `fi` keyword is missing before `echo "Check complete."`, so Bash stops with `syntax error: unexpected end of file`.
**Suggested Fix**: Add `fi` on a new line right after `echo "Please create $TARGET_FILE first."` and before `echo "Check complete."`.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected. The script runs without syntax errors and prints the file check message followed by `Check complete.`.

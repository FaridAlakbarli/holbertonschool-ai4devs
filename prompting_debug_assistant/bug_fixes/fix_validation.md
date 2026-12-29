# Fix Validation

## Bug 1 – bug1_fixed.py
**Input**: `[55, 72, 80, 48, 91]`, passing mark = `60`
**Expected Output**: `Students passed: 3`
**Actual Output**: `Students passed: 3` 
**Extra Checks**: `count_passing_scores([])` returned `0`, and `count_passing_scores([60, 59])` returned `1` (all `assert` checks passed).
**Manual Tweaks**: Added quick `assert` checks under `if __name__ == "__main__":` for testing.

## Bug 2 – bug2_fixed.py
**Input**: `[95, 84, 73, 62, 40]` (plus edge cases `105` and `-5`)
**Expected Output**: `95 -> A`, `84 -> B`, `73 -> C`, `62 -> D`, `40 -> F`, and `"Invalid score"` for out-of-range scores
**Actual Output**: `95 -> A`, `84 -> B`, `73 -> C`, `62 -> D`, `40 -> F` (`assert` checks passed for `105` and `-5`) 
**Manual Tweaks**: Added quick `assert` checks under `if __name__ == "__main__":` for testing.

## Bug 3 – bug3_fixed.py
**Input**: `monday_sales = [120, 85, 200, 145]`, `tuesday_sales = []`
**Expected Output**: `Monday: count=4, average=137.5` and `Tuesday: count=0, average=0` (no crash)
**Actual Output**: `Monday: count=4, average=137.5` and `Tuesday: count=0, average=0` 
**Manual Tweaks**: Added quick `assert` checks under `if __name__ == "__main__":` for testing.

## Bug 4 – bug4_fixed.js
**Input**: `cart` with string prices `"12.50"`, `"2.50"`, `"30.00"` (plus empty cart `[]`)
**Expected Output**: `Actual total:   45.00` (and `0` for empty cart)
**Actual Output**: `Actual total:   45.00` (`console.assert` checks passed for `45` and `0`) 
**Manual Tweaks**: Added `.toFixed(2)` when printing so JavaScript displays `45.00` instead of `45`, plus `console.assert` checks for testing.

## Bug 5 – bug5_fixed.sh
**Input**: Case 1: `notes.txt` missing. Case 2: `notes.txt` present with 2 lines.
**Expected Output**: Case 1 prints `File not found.`, `Please create notes.txt first.`, and `Check complete.`. Case 2 prints `File found!`, `Total lines: 2`, and `Check complete.`.
**Actual Output**: Both cases ran without syntax errors and printed the expected messages and `Total lines: 2` 
**Manual Tweaks**: None beyond adding the missing `fi`.

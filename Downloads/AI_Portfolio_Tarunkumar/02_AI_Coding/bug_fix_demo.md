# AI-assisted coding evidence – Python bug fix

## Problem
A function should calculate the average of a list of numbers. The original version divides by the number of items without checking whether the list is empty.

## Before – buggy code
```python
def calculate_average(numbers):
    return sum(numbers) / len(numbers)
```

## Bug
Calling `calculate_average([])` causes a `ZeroDivisionError` because the list length is zero.

## Prompt used
Review this Python average function. Identify the edge case that causes an error, make the smallest safe correction, explain the behaviour for an empty list, and provide tests for normal and empty input.

## After – corrected code
```python
def calculate_average(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)
```

## Tests
```python
assert calculate_average([2, 4, 6]) == 4
assert calculate_average([5]) == 5
assert calculate_average([]) is None
```

## Expected behaviour
- `[2, 4, 6]` returns `4`
- `[5]` returns `5`
- `[]` returns `None` to indicate that no average is defined

## What I checked
The three assertions above are reproducible checks. Run them in Python before claiming that the fix has been tested in your environment.

## AI contribution and my review
AI can suggest the edge case and a possible correction. I reviewed the logic and included explicit tests. The code is small and does not establish that every AI-generated suggestion is correct.

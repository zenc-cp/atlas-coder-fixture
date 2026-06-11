"""FizzBuzz fixture for atlas-coder dispatch measurement (zenbrain #18).

Intentionally broken: only handles n % 3 == 0. The coder dispatch must
extend it so the paired pytest passes (n % 5, n % 15, and n itself cases).
"""


def fizzbuzz(n: int) -> str:
    """Return FizzBuzz string for n.

    Acceptance: pytest -q exits 0 against tests/test_fizzbuzz.py.
    """
    if n % 3 == 0 and n % 5 != 0:
        return "Fizz"
    elif n % 5 == 0 and n % 3 != 0:
        return "Buzz"
    elif n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
        return "Fizz"
    return str(n)  # This will handle numbers not divisible by 3 or 5

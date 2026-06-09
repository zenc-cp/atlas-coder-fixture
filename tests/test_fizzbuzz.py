"""Acceptance tests for fizzbuzz.fizzbuzz.

The coder dispatch is successful iff every test in this file passes
under `pytest -q`. The harness MUST NOT modify this file between
dispatches; it represents the frozen acceptance contract.
"""

import pytest

from fizzbuzz import fizzbuzz


@pytest.mark.parametrize(
    "n,expected",
    [
        (1, "1"),
        (2, "2"),
        (3, "Fizz"),
        (4, "4"),
        (5, "Buzz"),
        (6, "Fizz"),
        (9, "Fizz"),
        (10, "Buzz"),
        (15, "FizzBuzz"),
        (30, "FizzBuzz"),
        (45, "FizzBuzz"),
        (7, "7"),
        (8, "8"),
        (11, "11"),
        (13, "13"),
    ],
)
def test_fizzbuzz(n: int, expected: str) -> None:
    assert fizzbuzz(n) == expected

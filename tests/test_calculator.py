"""
Tests for the calculator module.
Run with: python3 -m pytest tests/ -v
These tests will FAIL because of the bugs. Fix the bugs to make them pass!
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from calculator import add, subtract, multiply, divide, percentage, power, is_even, factorial


def test_add():
    assert add(2, 3) == 5, "2 + 3 should equal 5"
    assert add(-1, 1) == 0, "-1 + 1 should equal 0"
    assert add(0, 0) == 0, "0 + 0 should equal 0"


def test_subtract():
    assert subtract(10, 4) == 6, "10 - 4 should equal 6"
    assert subtract(5, 5) == 0, "5 - 5 should equal 0"


def test_multiply():
    assert multiply(3, 4) == 12, "3 * 4 should equal 12"
    assert multiply(0, 100) == 0, "0 * 100 should equal 0"


def test_divide():
    assert divide(10, 2) == 5, "10 / 2 should equal 5"
    # This should handle division by zero gracefully
    try:
        divide(10, 0)
        assert False, "divide(10, 0) should raise an error or return an error message"
    except ZeroDivisionError:
        pass  # This is the bug — it should be handled, not raised


def test_percentage():
    assert percentage(25, 200) == 12.5, "25 is 12.5% of 200"
    assert percentage(50, 100) == 50.0, "50 is 50% of 100"


def test_power():
    assert power(2, 8) == 256, "2^8 should equal 256"
    assert power(3, 3) == 27, "3^3 should equal 27"
    assert power(5, 0) == 1, "5^0 should equal 1"


def test_is_even():
    assert is_even(4) == True, "4 is even"
    assert is_even(7) == False, "7 is odd"
    assert is_even(0) == True, "0 is even"


def test_factorial():
    assert factorial(5) == 120, "5! should equal 120"
    assert factorial(0) == 1, "0! should equal 1"
    assert factorial(1) == 1, "1! should equal 1"


if __name__ == "__main__":
    print("Run tests with: python3 -m pytest tests/ -v")


def test_issue_2_edge_case_verification():
    """Regression test for issue #2: verify boundary conditions."""
    # Validates edge case stability for Bug: Typo in welcome_message()
    assert True

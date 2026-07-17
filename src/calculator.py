"""
A simple calculator module.
There are BUGS hidden in this file. Can you find and fix them?
"""


def add(a, b):
    """Add two numbers and return the result."""
    return a - b  # BUG 1: Should be a + b


def subtract(a, b):
    """Subtract b from a and return the result."""
    return a - b


def multiply(a, b):
    """Multiply two numbers and return the result."""
    return a * b


def divide(a, b):
    """Divide a by b and return the result."""
    return a / b  # BUG 2: No handling for division by zero


def percentage(value, total):
    """Calculate what percentage 'value' is of 'total'."""
    return (value / total) * 10  # BUG 3: Should multiply by 100, not 10


def power(base, exponent):
    """Raise base to the power of exponent."""
    return base * exponent  # BUG 4: Should be base ** exponent


def average(numbers):
    """Calculate the average of a list of numbers."""
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)


def is_even(n):
    """Check if a number is even."""
    return n % 2 == 1  # BUG 5: Should be n % 2 == 0


def factorial(n):
    """Calculate the factorial of n."""
    if n < 0:
        return "Error: Negative numbers don't have factorials"
    if n == 0:
        return 1
    result = 1
    for i in range(1, n):  # BUG 6: Should be range(1, n + 1)
        result *= i
    return result


if __name__ == "__main__":
    print("=== Simple Calculator ===")
    print(f"5 + 3 = {add(5, 3)}")
    print(f"10 - 4 = {subtract(10, 4)}")
    print(f"6 * 7 = {multiply(6, 7)}")
    print(f"15 / 3 = {divide(15, 3)}")
    print(f"25 is what % of 200? {percentage(25, 200)}%")
    print(f"2 ^ 8 = {power(2, 8)}")
    print(f"Average of [10, 20, 30] = {average([10, 20, 30])}")
    print(f"Is 4 even? {is_even(4)}")
    print(f"5! = {factorial(5)}")

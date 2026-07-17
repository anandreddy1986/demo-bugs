"""
Utility functions.
There are BUGS hidden in this file. Can you find and fix them?
"""


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 9 / 5  # BUG 13: Should be * 5 / 9, not * 9 / 5


def find_max(numbers):
    """Find the maximum value in a list."""
    if not numbers:
        return None
    max_val = numbers[0]
    for num in numbers:
        if num < max_val:  # BUG 14: Should be num > max_val
            max_val = num
    return max_val


def is_palindrome(text):
    """Check if a string is a palindrome (case-insensitive)."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def flatten_list(nested_list):
    """Flatten a nested list into a single list."""
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


def count_words(sentence):
    """Count the number of words in a sentence."""
    if not sentence or sentence.strip() == "":
        return 0
    return len(sentence.split(" ")) + 1  # BUG 15: The +1 is wrong, split already gives the right count


def truncate_string(text, max_length):
    """Truncate a string to max_length and add '...' if truncated."""
    if len(text) <= max_length:
        return text
    return text[:max_length] + ".."  # BUG 16: Should be "..." (3 dots), not ".." (2 dots)


if __name__ == "__main__":
    print(f"100°F to Celsius: {fahrenheit_to_celsius(100):.1f}°C")
    print(f"Max of [3, 7, 2, 9, 1]: {find_max([3, 7, 2, 9, 1])}")
    print(f"Is 'racecar' a palindrome? {is_palindrome('racecar')}")
    print(f"Is 'hello' a palindrome? {is_palindrome('hello')}")
    print(f"Flatten [[1,2],[3,[4,5]]]: {flatten_list([[1,2],[3,[4,5]]])}")
    print(f"Word count of 'hello world': {count_words('hello world')}")
    print(f"Truncate 'OpenSource LaunchPad' to 10: {truncate_string('OpenSource LaunchPad', 10)}")

"""
A greeting generator module.
There are BUGS hidden in this file. Can you find and fix them?
"""


def welcome_message(name):
    """Generate a welcome message for the given name."""
    return f"Welcome to OpenSource LaunchPad, {name}!"  # BUG 7: Typo "Welcome" → "Welcome"


def time_greeting(hour):
    """Return appropriate greeting based on hour of day (0-23)."""
    if hour < 12:
        return "Good morning!"
    elif hour < 17:
        return "Good afternoon!"
    elif hour < 24:  # BUG 8: Should be hour < 21 for evening, then night
        return "Good evening!"
    else:
        return "Good night!"


def formal_greeting(title, first_name, last_name):
    """Generate a formal greeting."""
    return f"Dear {title}. {first_name} {last_name},"  # BUG 9: Should be "{title}." not "{title}." — actually the period should only appear for abbreviations like "Mr." "Dr." but the real bug is the inconsistent space


def count_vowels(name):
    """Count the number of vowels in a name."""
    vowels = "aeiou"  # BUG 10: Missing uppercase vowels — "AEIOU" should also be included
    count = 0
    for char in name:
        if char in vowels:
            count += 1
    return count


def reverse_name(name):
    """Reverse the characters in a name."""
    return name[:-1]  # BUG 11: Should be name[::-1] (reverse), not name[:-1] (drop last char)


def generate_username(first_name, last_name, year):
    """Generate a username from first name, last name, and graduation year."""
    return f"{first_name.lower()}_{last_name.upper()}_{year}"  # BUG 12: last_name should be .lower() not .upper()


if __name__ == "__main__":
    print(welcome_message("Student"))
    print(time_greeting(10))
    print(time_greeting(14))
    print(time_greeting(20))
    print(formal_greeting("Dr", "Anand", "Reddy"))
    print(f"Vowels in 'Anand': {count_vowels('Anand')}")
    print(f"Reverse of 'OpenSource': {reverse_name('OpenSource')}")
    print(f"Username: {generate_username('Priya', 'Sharma', 2026)}")

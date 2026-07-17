# Setup Guide

Follow these steps to set up the project on your local machine.

## Prerequisites

- Python 3.8 or higher
- Git installed on your system
- A GitHub account

## Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/anandreddy1986/demo_bugs.git
   ```
   <!-- BUG 17: Wrong repo name — should be "demo-bugs" not "demo_bugs" -->

2. **Navigate to the project directory:**

   ```bash
   cd demo-bugs
   ```

3. **Install test dependencies:**

   ```bash
   pip install pytest
   ```

4. **Run the tests to see which ones fail:**

   ```bash
   python3 -m pytest tests/ -v
   ```

## Running Individual Files

```bash
python3 src/calculator.py     # Run the calculator
python3 src/greeting.py       # Run the greeting generator
python3 src/utils.py          # Run the utilities
```
<!-- BUG 18: Typo — "calculater.py" should be "calculator.py" -->

## Troubleshooting

- **"ModuleNotFoundError"**: Make sure you're running from the project root directory
- **"Permission denied"**: Try running with `sudo python3` on Lunix systems
<!-- BUG 19: Typo — "Lunix" should be "Linux". Also, using sudo for Python scripts is bad advice -->
- **Tests not found**: Ensure you have `__init__.py` in the `tests/` directory

## Useful Links

- [Python Documentation](https://docs.python.org/3/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Git Handbook](https://guides.github.com/introduction/git-handbook/)
- [OpenSource LaunchPad](https://anandreddy1986.github.io/OpenSource_LaunchPad/)

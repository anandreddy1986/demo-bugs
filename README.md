# Demo Bugs

**A practice repository for the [OpenSource LaunchPad](https://anandreddy1986.github.io/OpenSource_LaunchPad/) workshop.**

This repo has **intentional bugs** planted across multiple files. Your mission: find them, fix them, and submit a Pull Request — just like you would on a real open source project.

## The Rules

1. **Pick an issue** from the [Issues tab](https://github.com/anandreddy1986/demo-bugs/issues)
2. **Fork** this repo and clone your fork
3. **Create a branch** for your fix: `git checkout -b fix/issue-number`
4. **Fix the bug** and test your change
5. **Commit** with a clear message: `git commit -m "Fix #1: correct typo in welcome message"`
6. **Push** and open a **Pull Request**
7. Reference the issue in your PR description (e.g., "Fixes #1")

## What's Inside

```
demo-bugs/
├── README.md            ← You are here
├── src/
│   ├── calculator.py    ← A simple calculator with logic bugs
│   ├── greeting.py      ← A greeting generator with typos and logic errors
│   └── utils.py         ← Utility functions with edge case bugs
├── docs/
│   ├── setup.md         ← Setup guide with broken links and wrong commands
│   └── faq.md           ← FAQ with outdated and incorrect information
├── tests/
│   └── test_calculator.py  ← Tests that reveal the bugs
└── CONTRIBUTING.md      ← How to contribute
```

## Difficulty Levels

| Level | What to Expect | Good For |
|-------|---------------|----------|
| Easy | Typos, broken links, wrong formatting | True beginners |
| Medium | Logic errors, off-by-one bugs, wrong return values | Students with some coding experience |
| Hard | Edge cases, missing validation, incorrect algorithms | Confident coders |

## Getting Started

```bash
# Fork this repo first, then:
git clone https://github.com/YOUR_USERNAME/demo-bugs.git
cd demo-bugs
python3 src/calculator.py    # Try running it — does it work correctly?
python3 -m pytest tests/     # Run the tests — which ones fail?
```

## After You're Done

Head back to the [OpenSource LaunchPad](https://anandreddy1986.github.io/OpenSource_LaunchPad/) and explore real open source projects with beginner-friendly issues.

---

*This repo is part of the OpenSource LaunchPad college outreach program by [Anand Reddy](https://github.com/anandreddy1986).*

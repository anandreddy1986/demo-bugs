# Frequently Asked Questions

## General

**Q: What is this repo for?**
A: This is a practice repository for the OpenSource LaunchPad workshop. It contains intentional bugs for you to find and fix.

**Q: Do I need to be an expert programmer?**
A: Not at all! The bugs range from simple typos to logic errors. Start with the ones labeled "Easy" in the issues tab.

**Q: What language is this project in?**
A: The project is written in Python.
<!-- BUG 20: Wrong language — the project is written in Python, not Java -->

## Contributing

**Q: How do I submit my fix?**
A: Fork the repo, fix the bug on a new branch, and open a Pull Request. See [CONTRIBUTING.md](../CONTRIBUTING.md) for details.

**Q: Can I fix multiple bugs in one PR?**
A: We recommend one bug fix per PR. This makes it easier to review and helps you practice the PR workflow multiple times.

**Q: What if someone already fixed the bug I was working on?**
A: Check the open PRs before starting. If your bug is already fixed, pick another issue from the tracker!

## Technical

**Q: How do I run the tests?**
A: From the project root, run:
```bash
python3 -m pytest tests/ -v
```

**Q: How many bugs are there in total?**
A: There are approximately 20 bugs spread across the source files and documentation. Some are obvious, some are subtle. Can you find them all?

**Q: I found a bug that isn't listed in the issues. What should I do?**
A: Great catch! Open a new issue describing the bug, and then submit a PR to fix it. That's exactly how real open source works.

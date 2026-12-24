# Campus Event Registration

Run: `python main.py`
Test: `python -m pytest -v`

## Security review
1. Unsafe input: names and titles are limited to 100 printable characters.
2. Excessive permissions: the CI workflow has read-only repository access.

Known limitation: the admin option has no login because this is a local prototype.

## AI-use declaration
An AI assistant helped with the code, tests, defect diagnosis and CI workflow.
Manually checked item: the GitHub Actions workflow, using its failing and passing runs.

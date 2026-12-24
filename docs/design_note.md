# Design and AI Review

Design principle: Single Responsibility. models.py holds data, service.py holds rules, main.py handles input and output.

Accepted AI suggestion: use type(capacity) is not int, because True passed the isinstance check.
Rejected AI suggestion: replace the self._events dictionary with SQLite, because the task needs only a small prototype and EventService works in memory.

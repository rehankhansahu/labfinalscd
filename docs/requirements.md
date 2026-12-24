# Requirements Register

| ID | Type | Requirement |
|----|------|-------------|
| FR1 | Functional | Students can view events with seats left. |
| FR2 | Functional | Students can register for an event. |
| FR3 | Functional | Students can cancel a registration. |
| FR4 | Functional | An administrator can add an event. |
| FR5 | Functional | Empty names and invalid event IDs are rejected. |
| FR6 | Functional | Duplicate registrations are rejected. |
| FR7 | Functional | Registrations beyond capacity are rejected. |
| NFR1 | Non-functional | Every rejected action shows a clear message. |
| NFR2 | Non-functional | Code is modular and testable. |

## Measurable rewrites
1. "Clear feedback": each rejected action prints "Error:" with the reason and the menu appears again. Test: try each invalid input.
2. "Maintainable": data, rules and input/output are in separate modules and all tests pass. Test: inspect the files and run pytest.

## Ambiguity
The scenario does not say how a student is identified, so two students with the same name look like duplicates.
Question: Should registration use the university registration number?
Current assumption: the name is used, ignoring case and extra spaces.

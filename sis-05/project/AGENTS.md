
# AGENTS.md

## 1. Purpose
This project is a simple Student Grade Manager application.
It stores student names and grades and calculates average grades.
The main goal is to keep the application simple, readable, and reliable.

## 2. Architecture
- `main.py` contains the main application logic.
- `add_student()` stores student information.
- `calculate_average()` calculates the average grade.
- `main()` creates sample students and displays their information.
- `tests/test_grade_manager.py` contains automated tests.

Keep the project structure simple. Do not add unnecessary files or modules.

## 3. Setup
Requirements:
- Python 3

No external packages are required.

To run the application:
`python main.py`

To run tests:
`python -m unittest discover -s tests -v`

## 4. Safe Commands
The following commands are allowed:
- `python main.py`
- `python -m unittest discover -s tests -v`
- `python --version`
- `git status`
- `git diff`
- `git log`

Ask for human approval before running commands that modify files or Git history.

## 5. Coding Conventions
- Use clear and simple Python code.
- Use descriptive function and variable names.
- Follow standard Python naming conventions.
- Use four spaces for indentation.
- Keep functions small and focused.
- Add comments when they help explain the code.
- Do not add unnecessary dependencies.

## 6. Test Expectations
- Run all existing tests after every code change.
- Add tests for new functionality.
- Check normal inputs and invalid inputs.
- Do not claim that tests passed unless they were actually executed.
- Do not remove or change existing tests just to make them pass.

## 7. Forbidden Actions
The assistant must never:
1. Read, copy, or expose secrets, passwords, API keys, or personal data.
2. Deploy the application to production.
3. Run destructive commands that delete project files or data.
4. Change dependencies without human review and approval.
5. Commit or push changes without human approval.
6. Modify files outside the project directory without approval.
7. Hide failing tests or report unverified results as successful.

## 8. Final Review
Before finishing any task:
- Explain which files were changed.
- Show the important changes.
- Run the relevant tests.
- Report any remaining problems.
- Wait for human approval before committing or pushing.

## Forbidden Actions

- Never expose, store, or commit secrets, passwords, API keys, or tokens.
- Never perform production deployments.
- Never run destructive commands that delete or overwrite project data without explicit approval.
- Never add new dependencies without human approval.
- Never commit or push changes without human approval.
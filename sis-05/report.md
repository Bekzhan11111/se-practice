# SIS #05 — Report

**Name:**
**Group:**
**Date:**

Fill in every section. **Do not delete, rename or renumber the headings.** The checker and the
grader find your answers by them. You can add rows to any table, but never remove its header.

---

## 1. Setup and the project

| | |
| --- | --- |
| Project (Student Grade Manager — a program that stores student grades and calculates averages.) | |
| Language and stack | |
| Where it comes from (My own project, created for SIS #05) | |
| Baseline commit — the project brought in unchanged (22bc21a) | |
| Assistant (tool) | |
| Exact model (ChatGPT6) | |
| Where I ran the commands (My computer (Windows, VS Code terminal)) | |

---

## 2. Task 1 — baseline and context

### 2.1 Repository map

Real paths in `project/`.

| Part | Where (paths) and what it does |
| --- | --- |
| Entry points (project/main.py — starts the application)| |
| Modules (project/main.py — contains student management and average calculation functions)| |
| Dependencies (Python 3 standard library; no external dependencies) | |
| Tests(project/tests/test_grade_manager.py — tests adding students and calculating averages) | |
| Build / run scripts(No build script; python main.py runs the program) | |

### 2.2 Commands

At least three. **Kind:** `test`, `lint`, `type`, `build` or `run`. **Exists:** `yes` / `no`.
**Result:** `pass`, `fail`, `missing` or `not run` (say why in the note).

| Command | Kind | Exists | Result | Note |
| --- | --- | --- | --- | --- |
| python -m unittest discover -s sis-05/project/tests -v| test|yes |pass | |
| python -m py_compile sis-05/project/main.py|type |no |missing | |
| python sis-05/project/main.py|run |yes |pass | |

### 2.3 Baseline output

The **real** output of the baseline test run (or of running the program, if there were no tests):

```text
(test_add_student (test_grade_manager.TestGradeManager) ... ok
test_calculate_average (test_grade_manager.TestGradeManager) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK)
```

### 2.4 Weaknesses and missing checks

At least three. **Evidence:** a file and line, or a command and its output. **Kind:** `fact` (you saw
it) or `assumption` (not yet shown).

| # | Weakness or missing check | Evidence | Kind |
| --- | --- | --- | --- |
| 1 | The calculate_average() function does not check whether the grades list is empty. It can cause a ZeroDivisionError.|project/main.py, line 9: return sum(grades) / len(grades) |fact |
| 2 |The add_student() function does not check whether a student ID already exists. Adding a student with the same ID overwrites the previous student. |project/main.py, lines 1–6: the function assigns data directly to students[student_id]. |fact |
| 3 |The application does not validate grades. For example, it does not check whether grades are numbers or within an allowed range. |project/main.py, lines 1–5 and 8–9: grades are stored and calculated without validation. |fact |

### 2.5 Acceptance criteria

Three to five things that must still be true after every change, and how you check each one.

| ID | Must remain true | How I check it (a test, a command, a step) |
| --- | --- | --- |
| AC1 |The application must start and display student information. |Run python main.py |
| AC2 |The application must calculate the correct average grade. |Run python -m unittest discover -s tests -v |
| AC3 | The application must correctly store a student's name and grades.|Run test_add_student using the unittest command |

---

## 3. Task 2 — agent instructions

### 3.1 The file and how the assistant reads it

| | |
| --- | --- |
| File (`project/AGENTS.md` or `project/CLAUDE.md`) |project/AGENTS.md |
| Created or improved? |Created |
| Does the assistant load it by itself? (`yes` / `no, I pasted it` / `not sure, I pasted it`) |no,I passed it |

### 3.2 What it covers

Where each topic is in the file (the heading, or the line).

| Topic | Where in the file |
| --- | --- |
| Purpose | Section 1 — Purpose|
| Architecture | Section 2 — Architecture|
| Setup | Section 3 — Setup|
| Safe commands | Section 4 — Safe Commands|
| Coding conventions |Section 5 — Coding Conventions |
| Test expectations |Section 6 — Test Expectations |
| Forbidden actions |Section 7 — Forbidden Actions |

---

## 4. Task 3 — a focused pattern decision

### 4.1 The maintainability problem

<!-- One problem: the file and lines, and why it makes the code harder to change. Write below this line -->
The main maintainability problem is that main.py contains several responsibilities in one file. It stores student information, calculates average grades, and displays the results. If the application becomes larger, changing the calculation or output logic may make the file harder to maintain.


### 4.2 The pattern I evaluated

<!-- Strategy, Adapter, or another you can name; what it would change for this problem. Write below this line -->
I evaluated the Strategy design pattern. This pattern allows different calculation algorithms to be used without changing the main application logic. For example, the application could have different strategies for calculating simple averages or weighted averages.


### 4.3 My decision, before and after

**Decision:** applied / not warranted

<!-- Why, and the structure before and after (functions, modules, or a diagram in a code block). Write below this line -->

I decided not to apply the Strategy pattern because the current application has only one simple average calculation method. There are no different grading algorithms that need to be changed or selected. Adding Strategy now would create unnecessary classes and make the project more complicated.

Before: main.py contains add_student(), calculate_average(), and main().

After: The project structure remains unchanged. I kept the original functions because they are simple and sufficient for the current requirements.

### 4.4 The acceptance criteria still hold

The real output of the same checks, run after the decision:

```text
(test_add_student (test_grade_manager.TestGradeManager.test_add_student) ... ok
test_calculate_average (test_grade_manager.TestGradeManager.test_calculate_average) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK)
```

---

## 5. Task 4 — read-only AI risk review

### 5.1 The review

How you made sure the assistant could not modify files, and what it was given:

<!-- Write below this line -->

I used ChatGPT in read-only mode. I provided the project code and asked the assistant to review it without modifying any files. The assistant had no direct access to my local repository or file system. I reviewed the suggestions and planned to verify each finding manually using the source code and terminal commands.

What you sent, exactly:

```text
(
Review my Student Grade Manager project in read-only mode.

Project files:
- main.py
- tests/test_grade_manager.py
- README.md
- AGENTS.md

Do not modify, create, or delete any files.
Do not suggest that you have executed commands unless you actually did.
Do not assume that missing features are bugs without explaining why.

Find at least five potential findings across these categories:
- correctness
- maintainability
- security
- dependency
- agent operations

For each finding, provide:
1. A short description.
2. The affected file and code location.
3. Why it could be a problem.
4. How I can verify it manually.
5. Whether it is confirmed or only a possibility.

Keep the review focused on this small Python project.
)
```

The answer, pasted unedited:

```text
(
1. Empty grades list can cause a ZeroDivisionError.
File: main.py, calculate_average()
Reason: The function divides the sum of grades by the number of grades without checking whether the list is empty.
Verification: Call calculate_average([]).

2. Duplicate student IDs overwrite existing student records.
File: main.py, add_student()
Reason: The function assigns a new value to students[student_id] without checking whether that ID already exists.
Verification: Add two students using the same ID and inspect the dictionary.

3. Grades are not validated.
File: main.py, add_student()
Reason: The function accepts grades without checking their type or range.
Verification: Try adding grades containing a string or a value outside the expected grading range.

4. The application logic is kept in one module.
File: main.py
Reason: Student storage, grade calculation, and output are in the same file. This may become harder to maintain as the project grows.
Verification: Inspect the functions in main.py.

5. There are no tests for important edge cases.
File: tests/test_grade_manager.py
Reason: The current tests cover a normal average and adding a student, but do not test empty grades, duplicate IDs, or invalid grades.
Verification: Open the test file and inspect its test methods.
)
```

### 5.2 The findings, investigated

At least **five**, across at least **three** categories: `correctness`, `maintainability`, `security`,
`dependency`, `agent operations`. **Label:** `confirmed`, `plausible` or `unsupported`.

| # | Finding (short) | Category | What I opened or ran | Label | Evidence or why not |
| --- | --- | --- | --- | --- | --- |
| 1 |Empty grades can cause ZeroDivisionError. | correctness|Opened main.py, checked calculate_average(). |confirmed | The function divides by len(grades) without checking for an empty list.|
|2	Duplicate student IDs overwrite records.	correctness	Opened main.py, checked add_student().	confirmed	The function directly assigns a value to students[student_id].
|3	Grades are not validated.	correctness	Opened main.py, checked add_student().	confirmed	There are no checks for grade type or range.
|4	All application logic is in one file.	maintainability	Opened main.py.	plausible	This is manageable now, but may become difficult as the project grows.
|5	There are no edge-case tests.	agent operations	Opened tests/test_grade_manager.py.	confirmed	Only two tests exist, and neither checks invalid or empty input. |


---

## 6. Task 5 — risk register

### 6.1 The register

At least five risks, at least two `confirmed`. **Component:** a path in `project/`, or
`missing: <check>`. **Score = L × I.**

| ID | Category | Cause → event → consequence | Component | Evidence | Status | L | I | Score | Mitigation | Owner | Verification plan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | correctness	Empty grades → division by zero → application error	project/main.py	calculate_average() divides by len(grades)	confirmed	2	2	4	Check for empty grades	Developer	Test empty list|
| R2 | correctness	Duplicate ID → existing record overwritten → student data lost	project/main.py	add_student() assigns directly to dictionary	confirmed	2	2	4	Reject duplicate IDs	Developer	Test duplicate ID|
| R3 |correctness	Invalid grades → incorrect data stored → incorrect average	project/main.py	No grade validation in add_student()	confirmed	2	2	4	Validate grade values	Developer	Test invalid grades |
| R4 | agent operations	Missing edge-case tests → problems remain unnoticed → unreliable changes	project/tests/test_grade_manager.py	Only two test methods are present	confirmed	3	2	6	Add edge-case tests	Developer	Run unittest|
| R5 |agent operations	No CI workflow → changes are not automatically tested → failing code may be merged	missing: CI workflow	No CI workflow has been created or verified	confirmed	2	2	4	Add automated CI checks	Developer	Check GitHub Actions|

### 6.2 The top two for action

Two confirmed risks, highest score first, each with the evidence that justifies its score.

1. **R?** —1. R4 — Missing edge-case tests. Score: 6.
The project has only two tests, which do not cover empty grades, duplicate student IDs, or invalid grades. This creates a risk that incorrect behaviour will not be detected.


2. **R?** — R1 — Empty grades can cause a division by zero error. Score: 4.
The calculate_average() function divides by the number of grades without checking whether the list is empty. This can cause the application to stop with an error.

---

## 7. Task 6 — agent-readiness audit

### 7.1 The rows

`yes` or `no`, and the evidence (README §10).

| Row | What | yes / no | Evidence |
| --- | --- | --- | --- |
|a	Tests, one command	yes	python -m unittest discover -s tests -v runs two tests successfully.
1b	Lint or type check	no	No linting or type-checking tool is configured.
1c	Build or run from a clean copy	no	A clean-copy test has not been performed.
1d	Pinned dependencies	no	No dependency lock or pinned dependency file exists.
2a	README accurate	yes	project/README.md describes the application and commands.
2b	Reproducible setup	yes	Python 3 is required and no external packages are needed.
2c	AGENTS.md with safe commands and forbidden actions	yes	project/AGENTS.md, sections 4 and 7.
3a	CI	no	No CI workflow has been configured.
3b	Logging an agent can read	no	The application uses print statements and has no logging configuration.
3c	Security safeguards	no	No dedicated security checks are configured.
3d	Review gate before merge	no	No required review or branch protection has been configured.|

### 7.2 The level and the missing evidence

**Level:** 0(0, 1, 2 or 3 — by the 80% rule)

**Missing evidence for the next level:**

<!-- Name the rows and what would have to exist. -->
-
The project is currently at Level 0 because it does not meet the 80% requirement for Level 1. Only the basic test command is available. The project still needs a lint or type check, a clean-copy run, and evidence of dependency management.

To reach the next level, I need to add a lint or type-check command, verify the application from a clean copy, and document dependency management. I also need to improve the setup and agent instructions.
---

## 8. Task 7 — two mitigations and verification

### 8.1 The first mitigation

**Risk:** R?
r1

**What I changed, and what I rejected from the assistant's proposal:**

I selected R1 because the calculate_average() function does not handle an empty grades list. When the function receives an empty list, it tries to divide by zero and raises a ZeroDivisionError.

I decided to fix this problem by adding an input check. The function now raises a clear ValueError with an understandable error message instead of allowing an unexpected division error.

I also added a unit test to check this situation. The test verifies that an empty list is rejected correctly.

The test that fails before the fix (or why a test is not feasible):

```text
def test_empty_grades(self):
    with self.assertRaises(ValueError):
        calculate_average([])
```

The diff (`git diff`):

```text
def calculate_average(grades):
    if not grades:
        raise ValueError("Grades list cannot be empty")

    return sum(grades) / len(grades)
```

### 8.2 The second mitigation

**Risk:** R?
r2
**What I changed, and what I rejected from the assistant's proposal:**

I selected R2 because the add_student() function allows an existing student ID to be used again. This causes the previous student record to be overwritten.

I decided to add a duplicate ID check before saving a new student. If the ID already exists, the function raises a ValueError and keeps the original student information unchanged.

I also added a unit test to verify that duplicate IDs are rejected.

The test that fails before the fix (or why a test is not feasible):

```text
def test_duplicate_student_id(self):
    students = {}

    add_student(students, 1, "Alex", [80, 90])

    with self.assertRaises(ValueError):
        add_student(students, 1, "John", [70, 80])
```

The diff (`git diff`):

```text
def add_student(students, student_id, name, grades):
    if student_id in students:
        raise ValueError("Student ID already exists")

    students[student_id] = {
        "name": name,
        "grades": grades
    }

    return students[student_id]
```

### 8.3 The final checks

The real output of the final test run (and any other check you ran):

```text
(paste here)
```

Tests and checks I did not run, and why:

<!-- Write below this line. "None" only if it is true. -->

### 8.4 Updated scores and what remains

| ID | L before | I before | Score before | L after | I after | Score after | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | |
| | | | | | | | |

**Remaining limitations and trade-offs:**

<!-- Write below this line -->

---

## 9. Tasks 8–9 — background-agent safeguards and the release decision

### 9.1 A hypothetical background-agent task

| Safeguard | For this project |
| --- | --- |
| The task | |
| Isolation (branch or worktree) | |
| Allowed files | |
| Commands | |
| Time limit | |
| Prohibited operations | |
| Required artifacts | |
| Human approval, failure and rollback | |

### 9.2 Release decision

**Decision:** GO / CONDITIONAL / NO-GO

<!-- Keep one word above. GO is not allowed while any confirmed risk still scores 6 or more.
     Then 80-150 words: the test evidence, the register, the readiness level. Name at least two
     risk IDs. -->

<!-- Write your justification below this line -->

---

## 10. AI reflection

<!-- 200-300 words, in your own words, without the assistant. Answer all four:
     1. Which assistant and model did you use, and what context did it receive?
     2. One useful AI suggestion, and one inaccurate, weak or unverified one.
     3. What did you personally check, and how did the tests change your decisions?
     4. Did AGENTS.md improve the process? What should improve next?
     Worthless: "The AI was very helpful and saved me a lot of time."
     Worth everything: "Claude (claude-sonnet-5-5) got the README, AGENTS.md and the diff. Its R1,
     eval on the shares field, was right: test_R1 failed before the fix. Its claim that the tests
     were flaky was unsupported: ten runs, ten passes." -->

<!-- Write your reflection below this line -->

---

## 11. AI evidence appendix

At least **three** complete exchanges.

### 11.1 Exchange 1

| | |
| --- | --- |
| Tool and date | |
| Exact model | |
| Prompt (summary) | |
| Output I used | |
| Problems I found in it | |
| Changes I made | |
| How I verified it | |

### 11.2 Exchange 2

| | |
| --- | --- |
| Tool and date | |
| Exact model | |
| Prompt (summary) | |
| Output I used | |
| Problems I found in it | |
| Changes I made | |
| How I verified it | |

### 11.3 Exchange 3

| | |
| --- | --- |
| Tool and date | |
| Exact model | |
| Prompt (summary) | |
| Output I used | |
| Problems I found in it | |
| Changes I made | |
| How I verified it | |

### 11.4 Checks I am keeping as FAIL or ERROR

Use the same IDs as `known_fails` in `submission.yml`. Write `none` if the run is clean.

| Check | Why it stays |
| --- | --- |
| | |

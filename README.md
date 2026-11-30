# Exam-Hall Task Scheduler

**Microproject 7** — UCEST105: Algorithmic Thinking with Python  
B.Tech 2024 Scheme · Semester 1 · Department of Computer Science and Engineering  
MEA Engineering College, Perinthalmanna · Academic Year 2026–27 · Batch S1CSE2

> A Python program that schedules revision tasks by selecting the shortest tasks first, helping a student complete as many whole tasks as possible within a fixed amount of available time.

---
github link - https://github.com/naheeltk/Exam-Hall-Task-Scheduler-101-96-104-70-72-93-.git
## Team Members

| No. | Name | Roll Number |
|---:|---|---:|
| 1 | Rasha Fathima K A | 101 |
| 2 | Nazha Sareena K N | 96 |
| 3 | Razana N | 104 |
| 4 | Muhammed Sarfas | 70 |
| 5 | Muhammed Sinan M | 72 |
| 6 | Naheel T K | 93 |

---

## Problem Statement

A student has a fixed amount of free time before an examination and a list of revision tasks. Each task has an estimated duration. The program selects tasks that fit within the available time and provides an order for completing them.

### Inputs
- Available time in minutes
- Number of revision tasks
- Duration of each task in minutes

### Outputs
- Selected tasks (task number and duration), in study order
- Number of tasks selected
- Total time used
- Time remaining

### Rules and Assumptions
- A task fits when its duration is less than or equal to the remaining time.
- Tasks are selected as whole tasks; partial tasks are not allowed.
- Available time may be zero.
- Each task duration must be greater than zero.
- Invalid inputs (negative numbers, decimals, letters, or signs) are rejected and requested again.
- Tasks with equal durations retain their original input order.

---

## Strategy

- **Primary strategy:** Heuristics
- **Selection approach:** Greedy
- **Rule:** Shortest task first


The program sorts tasks by duration in ascending order and selects each task when it fits in the remaining time. This provides a simple scheduling rule intended to maximize the number of whole tasks completed.

---

## How It Works

1. Get and validate the available time and number of tasks.
2. Read and validate each task duration.
3. Handle the case where no tasks were entered.
4. Store each task as a duration and its task number.
5. Sort tasks by duration, from shortest to longest.
6. Select each task if it fits within the remaining time.
7. Calculate the time used and time left.
8. Display the selected tasks and summary.

---
## Requirements

- Python 3.x
- Visual Studio Code (or another Python editor)
- Git (optional, for version control)

No third-party Python packages are required; the project uses the Python standard library.

---
## Run the Program

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Open a terminal in the project folder.
4. Run:

```bash
python main.py
```

On some systems, use `python3 main.py` instead.

---
## Sample Run

### Normal case

```
=== Exam-Hall Task Scheduler ===
Available time (minutes): 60
Number of revision tasks: 4
Duration of task 1 (minutes): 30
Duration of task 2 (minutes): 10
Duration of task 3 (minutes): 25
Duration of task 4 (minutes): 15

Selected tasks (in order of study):
  Task 2 -> 10 min
  Task 4 -> 15 min
  Task 3 -> 25 min
Selected durations = [10, 15, 25]
Tasks completed    = 3
Time used          = 50 of 60 minutes
Time left          = 10 minutes
```

### No task fits

```
Available time (minutes): 5
Number of revision tasks: 2
Duration of task 1 (minutes): 10
Duration of task 2 (minutes): 20

No task fits in the available time.
Tasks completed    = 0
Time used          = 0 of 5 minutes
Time left          = 5 minutes
```

### Invalid input

```
Available time (minutes): -5
Invalid input: enter a non-negative whole number (no signs or letters).
Available time (minutes): 60
```

---
## Test Cases

| No. | Test | Input (summary) | Expected result |
|---:|---|---|---|
| 1 | Normal | 60 minutes; durations 30, 10, 25, 15 | Tasks 2, 4, 3 selected; 3 tasks; 50 minutes used |
| 2 | Exact fit | 40 minutes; durations 10, 30 | Both tasks selected; 40 used; 0 left |
| 3 | Boundary | 30 minutes; one task of 30 | Task 1 selected; 30 used; 0 left |
| 4 | No task fits | 5 minutes; durations 10, 20 | 0 tasks; 0 used; 5 left |
| 5 | Equal durations | 20 minutes; durations 10, 10, 10 | Tasks 1 and 2 selected; 20 used |
| 6 | No tasks | 60 minutes; task count 0 | Inform user no tasks were entered |
| 7 | Zero available time | 0 minutes; durations 5, 5 | No tasks selected |
| 8 | Negative available time | -5 | Reject input and prompt again |
| 9 | Negative duration | -10 | Reject input and prompt again |
| 10 | Zero duration | 0 | Reject input and prompt again |
| 11 | Invalid formats | Letters or decimals (e.g. `abc`, `2.5`) | Reject input and prompt again |

---
## Project Files

- `main.py` — Python program
- `Algorithm` — algorithm document
- `Pseudocode` — pseudocode document
- `flowchart/` — flowchart pdf
- `docs/` — project report and presentation
- `Screenshots/` — execution and project screenshots (if included)
- `README.md` — project documentation

---
## Screenshots

Add the project screenshots in the `Screenshots/` folder and update these links to match the actual filenames.


| Screenshot | Suggested filename |
|---|---|
| Normal execution | `normal_execution.png` |
| All tasks fit | `all_tasks_fit.png` |
| Some tasks fit | `some_tasks_fit.png` |
| Invalid input handling | `invalid_input.png` |
| No tasks entered | `zero_tasks.png` |
| No task fits | `no_task_fits.png` |
| Git commit history | `commits.png` |

---
## Evaluation

- **Correctness:** A task is selected only when its duration fits within the remaining time.
- **Task count:** Selecting the shortest tasks first maximizes the number of tasks that can fit for the stated objective.
- **Time complexity:** `O(n log n)` due to sorting.
- **Space complexity:** `O(n)` for storing task information and selected tasks.
- **Limitations:** The scheduler does not account for task priority, difficulty, deadlines, or importance; it focuses on maximizing the count of tasks.

---
## Future Scope

Possible improvements include adding task priority, difficulty levels, deadlines, or a more flexible scheduling strategy.

---
## Conclusion

The Exam-Hall Task Scheduler applies a shortest-task-first heuristic with a greedy selection process to help schedule revision tasks within a fixed time limit. It validates inputs, selects tasks that fit, and reports the selected tasks and time summary.

---
## Repository Structure

```text
Exam-Hall-Task-Scheduler/
├── main.py
├── README.md
├── Algorithm
├── Pseudocode
├── flowchart/
│   └── (flowchart file)
├── docs/
│   ├── Project_Report
│   └── Presentation
└── Screenshots/
```
---
## Course Information

- **Course:** UCEST105 — Algorithmic Thinking with Python
- **Project:** Microproject 7
- **Strategy:** Heuristics (Greedy selection)
- **Program:** B.Tech CSE, Semester 1 (2024 Scheme)

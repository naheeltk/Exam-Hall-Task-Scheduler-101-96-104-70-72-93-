# Exam-Hall Task Scheduler

**Microproject 7** — UCEST105: Algorithmic Thinking with Python  
B.Tech 2024 Scheme · Semester 1 · Department of Computer Science and Engineering  
MEA Engineering College, Perinthalmanna · Academic Year 2026–27 · Batch S1CSE2

> A Python program that schedules revision tasks by selecting the shortest tasks first, helping a student complete as many whole tasks as possible within a fixed amount of available time.

**GitHub link:** https://github.com/naheeltk/Exam-Hall-Task-Scheduler-101-96-104-70-72-93-

---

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
Tasks completed = 3
Time used = 50 of 60 minutes
Time left = 10 minutes
```

### No task fits

```
Available time (minutes): 5
Number of revision tasks: 2
Duration of task 1 (minutes): 10
Duration of task 2 (minutes): 20

No task fits in the available time.
Tasks completed = 0
Time used = 0 of 5 minutes
Time left = 5 minutes
```

### Invalid input

```
Available time (minutes): -5
Invalid input. Enter a whole number.
Available time (minutes): 60
```

---

## Test Cases

| ID | Test | Input (summary) | Expected result |
|---|---|---|---|
| T1 | Normal | 60 minutes; durations 30, 10, 25, 15 | Tasks 2, 4, 3 selected; 3 tasks; 50 minutes used; 10 left |
| T2 | Normal (all tasks fit) | 100 minutes; durations 10, 20, 30 | All three tasks selected; 60 used; 40 left |
| T3 | Normal (mixed order) | 90 minutes; durations 45, 20, 35, 15, 50 | Tasks 4, 2, 3 selected; 70 used; 20 left |
| T4 | Boundary (exact fit) | 30 minutes; one task of 30 | Task 1 selected; 30 used; 0 left |
| T5 | Equal durations | 20 minutes; durations 10, 10, 10 | Tasks 1 and 2 selected; 20 used |
| T6 | Boundary (sum equals time) | 45 minutes; durations 20, 30, 25 | Tasks 1 and 3 selected; 45 used; 0 left |
| T7 | Zero available time | 0 minutes; durations 5, 5 | No task fits; 0 used |
| T8 | No tasks | 30 minutes; task count 0 | Inform user no tasks were entered |
| T9 | No task fits | 5 minutes; durations 10, 20 | 0 tasks; 0 used; 5 left |
| T10 | Invalid available time | `abc`, then 60 | Reject input and prompt again |
| T11 | Invalid task count | `-3`, then 1 | Reject input and prompt again |
| T12 | Invalid durations | `0`, `-5`, `7.5`, then 15 | Reject each and prompt again; 15 accepted |
| T13 | Limitation | 10 minutes; durations 2, 5, 5 | Tasks 1 and 2 selected; 7 used (shortest-first does not always use all the time) |

---

## Project Files

- `main.py` — Python program
- `algorithmn.txt` — algorithm document
- `pseudocode.txt` — pseudocode document
- `flowchart/` — flowchart PDF
- `screenshots/test cases/` — execution screenshots
- `README.md` — project documentation

---

## Screenshots

### Normal execution
![Normal execution](screenshots/test%20cases/normal_execution.png)

### All tasks fit
![All tasks fit](screenshots/test%20cases/all_tasks_fit.png)

### Some tasks fit
![Some tasks fit](screenshots/test%20cases/some_tasks_fit.png)

### Invalid input handling
![Invalid input handling](screenshots/test%20cases/invalid_input.png)

### No tasks entered
![No tasks entered](screenshots/test%20cases/zero_tasks.png)

### No task fits
![No task fits](screenshots/test%20cases/no_task_fits.png)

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
Exam-Hall-Task-Scheduler-101-96-104-70-72-93-/
├── main.py
├── README.md
├── algorithmn.txt
├── pseudocode.txt
├── flowchart/
│   └── flowchart.pdf
└── screenshots/
    └── test cases/
```

---

## Course Information

- **Course:** UCEST105 — Algorithmic Thinking with Python
- **Project:** Microproject 7
- **Strategy:** Heuristics (Greedy selection)
- **Program:** B.Tech CSE, Semester 1 (2024 Scheme)

# Microproject 7: Exam-Hall Task Scheduler
# Strategy: Heuristics (shortest task first), secondary approach: greedy

print("=== Exam-Hall Task Scheduler ===")

# Read the available time
text = input("Available time (minutes): ").strip()
while text.isdigit() == False:
    print("Invalid input. Enter a whole number.")
    text = input("Available time (minutes): ").strip()
available = int(text)

# Read the number of tasks
text = input("Number of revision tasks: ").strip()
while text.isdigit() == False:
    print("Invalid input. Enter a whole number.")
    text = input("Number of revision tasks: ").strip()
n = int(text)

if n == 0:
    print("No tasks entered. Nothing to schedule.")
else:
    # Store each task as [duration, task number]
    tasks = []
    for i in range(n):
        text = input("Duration of task " + str(i + 1) + " (minutes): ").strip()
        while text.isdigit() == False or int(text) == 0:
            print("Invalid input. Enter a whole number greater than 0.")
            text = input("Duration of task " + str(i + 1) + " (minutes): ").strip()
        tasks.append([int(text), i + 1])

    # Shortest task first (equal durations keep their input order)
    tasks.sort()

    # Greedy selection: take a task if it fits in the remaining time
    remaining = available
    selected = []
    chosen = []
    for task in tasks:
        if task[0] <= remaining:
            selected.append(task)
            chosen.append(task[0])
            remaining = remaining - task[0]

    print()
    if len(selected) == 0:
        print("No task fits in the available time.")
    else:
        print("Selected tasks (in order of study):")
        for task in selected:
            print("Task", task[1], "->", task[0], "min")
        print("Selected durations =", chosen)
    print("Tasks completed =", len(selected))
    print("Time used =", available - remaining, "of", available, "minutes")
    print("Time left =", remaining, "minutes")
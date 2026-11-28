print("=== Exam-Hall Task Scheduler ===")
available = int(input("Available time (minutes): "))
n = int(input("Number of revision tasks: "))


tasks = []
for i in range(n):
    d = int(input("Duration of task " + str(i + 1) + " (minutes): "))
    tasks.append([d, i + 1])


tasks.sort()

remaining = available
selected = []
chosen = []
for task in tasks:
    if task[0] <= remaining:
        selected.append(task)
        chosen.append(task[0])
        remaining = remaining - task[0]

print("Selected tasks (in order of study):")
for task in selected:
    print("Task", task[1], "->", task[0], "min")
print("Selected durations =", chosen)
print("Tasks completed =", len(selected))
print("Time used =", available - remaining)
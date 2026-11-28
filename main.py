print("=== Exam-Hall Task Scheduler ===")
available = int(input("Available time (minutes): "))
n = int(input("Number of revision tasks: "))

durations = []
for i in range(n):
    d = int(input("Duration of task " + str(i + 1) + " (minutes): "))
    durations.append(d)


durations.sort()


remaining = available
selected = []
for d in durations:
    if d <= remaining:
        selected.append(d)
        remaining = remaining - d

print("Selected durations =", selected)
print("Tasks completed =", len(selected))
print("Time used =", available - remaining)

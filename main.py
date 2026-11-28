print("=== Exam-Hall Task Scheduler ===")
available = int(input("Available time (minutes): "))
n = int(input("Number of revision tasks: "))

durations = []
for i in range(n):
    d = int(input("Duration of task " + str(i + 1) + " (minutes): "))
    durations.append(d)


duration.sort()
print("Sorted durations =", durations)
# Q2. Student Marks Analysis

marks = []

print("Enter marks of 10 students:")

for i in range(10):
    m = int(input(f"Student {i+1}: "))
    marks.append(m)

highest = marks[0]
lowest = marks[0]
total = 0
passed = 0
failed = 0

for m in marks:
    total += m

    if m > highest:
        highest = m

    if m < lowest:
        lowest = m

    if m >= 40:
        passed += 1
    else:
        failed += 1

average = total / len(marks)

print("\nHighest Marks =", highest)
print("Lowest Marks =", lowest)
print("Average Marks =", average)
print("Passed Students =", passed)
print("Failed Students =", failed)
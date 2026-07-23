# Q9. Frequency Counter

numbers = []

print("Enter 20 integers:")

for i in range(20):
    numbers.append(int(input(f"Number {i+1}: ")))

visited = []

print("\nFrequency of each unique number:")

for num in numbers:
    found = False

    for value in visited:
        if value == num:
            found = True
            break

    if not found:
        count = 0

        for item in numbers:
            if item == num:
                count += 1

        print(num, "appears", count, "times")
        visited.append(num)
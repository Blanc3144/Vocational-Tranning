# Q28. Mean, Median and Mode

numbers = []

print("Enter 15 integers:")

for i in range(15):
    numbers.append(int(input(f"Number {i+1}: ")))

# Bubble Sort
for i in range(len(numbers)):
    for j in range(len(numbers) - i - 1):
        if numbers[j] > numbers[j + 1]:
            temp = numbers[j]
            numbers[j] = numbers[j + 1]
            numbers[j + 1] = temp

# Mean
total = 0

for num in numbers:
    total += num

mean = total / len(numbers)

# Median
median = numbers[len(numbers) // 2]

# Mode
mode = numbers[0]
max_frequency = 0

for i in range(len(numbers)):
    frequency = 0

    for j in range(len(numbers)):
        if numbers[i] == numbers[j]:
            frequency += 1

    if frequency > max_frequency:
        max_frequency = frequency
        mode = numbers[i]

print("\nSorted List:")
print(numbers)

print("\nMean =", mean)
print("Median =", median)
print("Mode =", mode)
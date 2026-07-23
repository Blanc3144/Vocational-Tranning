# Q5. Perfect Number Finder

numbers = []

print("Enter 15 integers:")

for i in range(15):
    numbers.append(int(input(f"Number {i+1}: ")))

count = 0

print("\nPerfect Numbers:")

for num in numbers:
    if num > 0:
        total = 0

        for i in range(1, num):
            if num % i == 0:
                total += i

        if total == num:
            print(num)
            count += 1

print("Total Perfect Numbers =", count)
# Q6. Armstrong Number Checker

numbers = []

print("Enter 20 integers:")

for i in range(20):
    numbers.append(int(input(f"Number {i+1}: ")))

print("\nArmstrong Numbers:")

for num in numbers:
    temp = abs(num)
    digits = len(str(temp))
    total = 0
    original = temp

    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp = temp // 10

    if original == total:
        print(num)
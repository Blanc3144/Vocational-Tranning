# Q15. Magic Number Checker

numbers = []

print("Enter 15 integers:")

for i in range(15):
    numbers.append(int(input(f"Number {i+1}: ")))

count = 0

print("\nMagic Numbers:")

for num in numbers:
    temp = abs(num)

    while temp > 9:
        digit_sum = 0
        while temp > 0:
            digit_sum += temp % 10
            temp = temp // 10
        temp = digit_sum

    if temp == 1:
        print(num)
        count += 1

print("Total Magic Numbers =", count)
# Q23. Count Digits

numbers = []

print("Enter 20 integers:")

for i in range(20):
    numbers.append(int(input(f"Number {i+1}: ")))

print("\nNumber\tDigits")

for num in numbers:

    temp = abs(num)

    if temp == 0:
        count = 1
    else:
        count = 0
        while temp > 0:
            count += 1
            temp = temp // 10

    print(num, "\t", count)
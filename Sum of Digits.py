# Q24. Sum of Digits

numbers = []

print("Enter 20 integers:")

for i in range(20):
    numbers.append(int(input(f"Number {i+1}: ")))

print("\nNumber\tDigit Sum")

for num in numbers:

    temp = abs(num)
    digit_sum = 0

    while temp > 0:
        digit_sum += temp % 10
        temp = temp // 10

    print(num, "\t", digit_sum)     
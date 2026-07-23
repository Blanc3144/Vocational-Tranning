# Q12. Missing Number

numbers = []

print("Enter 29 numbers from 1 to 30 (one number is missing):")

for i in range(29):
    numbers.append(int(input(f"Number {i+1}: ")))

expected_sum = 0

for i in range(1, 31):
    expected_sum += i

actual_sum = 0

for num in numbers:
    actual_sum += num

missing = expected_sum - actual_sum

print("\nMissing Number =", missing)
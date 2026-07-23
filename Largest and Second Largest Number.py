# Q4. Largest and Second Largest Number

numbers = []

print("Enter 15 integers:")

for i in range(15):
    numbers.append(int(input(f"Number {i+1}: ")))

largest = numbers[0]
second = numbers[0]

for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print("\nLargest Number =", largest)
print("Second Largest Number =", second)
# Q27. Remove Duplicate Elements

numbers = []
unique = []

print("Enter 25 integers:")

for i in range(25):
    numbers.append(int(input(f"Number {i+1}: ")))

for num in numbers:
    if num not in unique:
        unique.append(num)

print("\nOriginal List:")
print(numbers)

print("\nUnique List:")
print(unique)
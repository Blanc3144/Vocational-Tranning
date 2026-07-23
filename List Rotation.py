# Q10. List Rotation

numbers = []

print("Enter 10 integers:")

for i in range(10):
    numbers.append(int(input(f"Number {i+1}: ")))

print("\nOriginal List:")
print(numbers)

rotated = numbers[-3:] + numbers[:-3]

print("\nList after rotating 3 positions to the right:")
print(rotated)
# Q14. Multiplication Table Generator

numbers = []

print("Enter 10 integers:")

for i in range(10):
    numbers.append(int(input(f"Number {i+1}: ")))

for num in numbers:
    print("\nMultiplication Table of", num)

    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
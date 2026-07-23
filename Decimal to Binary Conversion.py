# Q18. Decimal to Binary Conversion

numbers = []
binary_list = []

print("Enter 20 decimal numbers:")

for i in range(20):
    numbers.append(int(input(f"Number {i+1}: ")))

for num in numbers:

    if num == 0:
        binary = "0"

    else:
        temp = num
        binary = ""

        while temp > 0:
            binary = str(temp % 2) + binary
            temp = temp // 2

    binary_list.append(binary)

print("\nDecimal -> Binary")

for i in range(20):
    print(numbers[i], "->", binary_list[i])
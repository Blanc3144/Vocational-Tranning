# Q20. Number Classification

numbers = []

print("Enter 20 integers:")

for i in range(20):
    numbers.append(int(input(f"Number {i+1}: ")))

print("\n--------------------------------------------------------------")
print("No\tPrime/Composite\tEven/Odd\tSquare\tCube")
print("--------------------------------------------------------------")

for num in numbers:

    # Prime / Composite
    if num <= 1:
        prime = "Neither"

    else:
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            prime = "Prime"
        else:
            prime = "Composite"

    # Even / Odd
    if num % 2 == 0:
        even_odd = "Even"
    else:
        even_odd = "Odd"

    # Perfect Square
    square = "No"
    i = 0

    while i * i <= num:
        if i * i == num:
            square = "Yes"
            break
        i += 1

    # Perfect Cube
    cube = "No"
    i = 0

    while i * i * i <= num:
        if i * i * i == num:
            cube = "Yes"
            break
        i += 1

    print(num, "\t", prime, "\t\t", even_odd, "\t\t", square, "\t", cube)
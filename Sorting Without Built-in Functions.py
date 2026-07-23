# Q25. Sorting Without Built-in Functions

numbers = []

print("Enter 20 integers:")

for i in range(20):
    numbers.append(int(input(f"Number {i+1}: ")))

ascending = numbers[:]

for i in range(len(ascending)):
    for j in range(len(ascending) - i - 1):
        if ascending[j] > ascending[j + 1]:
            temp = ascending[j]
            ascending[j] = ascending[j + 1]
            ascending[j + 1] = temp

descending = ascending[::-1]

print("\nAscending Order:")
print(ascending)

print("\nDescending Order:")
print(descending)
# Q22. Reverse Each Number

original_list = []
reversed_list = []

print("Enter 15 integers:")

for i in range(15):
    num = int(input(f"Number {i+1}: "))
    original_list.append(num)

for num in original_list:
    temp = abs(num)
    reverse = 0

    while temp > 0:
        digit = temp % 10
        reverse = reverse * 10 + digit
        temp = temp // 10

    if num < 0:
        reverse = -reverse

    reversed_list.append(reverse)

print("\nOriginal List:")
print(original_list)

print("\nReversed List:")
print(reversed_list)
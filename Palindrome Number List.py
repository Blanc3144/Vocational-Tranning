# Q21. Palindrome Number List

numbers = []

print("Enter 20 integers:")

for i in range(20):
    numbers.append(int(input(f"Number {i+1}: ")))

count = 0

print("\nPalindrome Numbers:")

for num in numbers:

    temp = abs(num)
    reverse = 0
    original = temp

    while temp > 0:
        digit = temp % 10
        reverse = reverse * 10 + digit
        temp = temp // 10

    if original == reverse:
        print(num)
        count += 1

print("Total Palindrome Numbers =", count)
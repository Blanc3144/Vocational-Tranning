# Q8. Even and Odd Statistics

numbers = []

print("Enter 25 integers:")

for i in range(25):
    num = int(input(f"Number {i+1}: "))
    numbers.append(num)

even_count = 0
odd_count = 0
even_sum = 0
odd_sum = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
        even_sum += num
    else:
        odd_count += 1
        odd_sum += num

difference = even_sum - odd_sum

print("\nNumber of Even Numbers =", even_count)
print("Number of Odd Numbers =", odd_count)
print("Sum of Even Numbers =", even_sum)
print("Sum of Odd Numbers =", odd_sum)
print("Difference =", difference)
# Q13. Positive, Negative and Zero Counter

numbers = []

print("Enter 30 integers:")

for i in range(30):
    numbers.append(int(input(f"Number {i+1}: ")))

positive = 0
negative = 0
zero = 0

for num in numbers:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zero += 1

positive_percent = (positive / 30) * 100
negative_percent = (negative / 30) * 100
zero_percent = (zero / 30) * 100

print("\nPositive Numbers =", positive)
print("Negative Numbers =", negative)
print("Zero =", zero)

print("\nPositive Percentage =", positive_percent, "%")
print("Negative Percentage =", negative_percent, "%")
print("Zero Percentage =", zero_percent, "%")
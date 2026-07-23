# Q1. Prime Number Analysis

numbers = []

print("Enter 10 integers:")
for i in range(10):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

prime_count = 0

print("\nPrime Numbers are:")
for num in numbers:
    if num > 1:
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num)
            prime_count += 1

print("Total Prime Numbers =", prime_count) 
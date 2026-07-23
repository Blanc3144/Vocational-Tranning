# Q7. Fibonacci Search

fibonacci = []

a = 0
b = 1

for i in range(30):
    fibonacci.append(a)
    c = a + b
    a = b
    b = c

print("First 30 Fibonacci Numbers:")
print(fibonacci)

search = int(input("\nEnter number to search: "))

found = False

for i in range(len(fibonacci)):
    if fibonacci[i] == search:
        print("Number found at position", i + 1)
        found = True
        break

if not found:
    print("Number not found.")
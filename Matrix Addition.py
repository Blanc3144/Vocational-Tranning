# Q3. Matrix Addition

matrix1 = []
matrix2 = []
result = []

print("Enter First 3x3 Matrix:")

for i in range(3):
    row = []
    for j in range(3):
        value = int(input(f"Element [{i}][{j}]: "))
        row.append(value)
    matrix1.append(row)

print("\nEnter Second 3x3 Matrix:")

for i in range(3):
    row = []
    for j in range(3):
        value = int(input(f"Element [{i}][{j}]: "))
        row.append(value)
    matrix2.append(row)

for i in range(3):
    row = []
    for j in range(3):
        row.append(matrix1[i][j] + matrix2[i][j])
    result.append(row)

print("\nResultant Matrix:")

for row in result:
    print(row)
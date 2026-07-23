# Q16. Inverse of a 2x2 Matrix

matrix = []

print("Enter elements of a 2x2 matrix:")

for i in range(2):
    row = []
    for j in range(2):
        row.append(float(input(f"Element [{i}][{j}]: ")))
    matrix.append(row)

a = matrix[0][0]
b = matrix[0][1]
c = matrix[1][0]
d = matrix[1][1]

determinant = a * d - b * c

if determinant == 0:
    print("\nInverse does not exist.")
else:
    print("\nInverse Matrix:")

    print([d / determinant, -b / determinant])
    print([-c / determinant, a / determinant])
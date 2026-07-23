# Q17. Pascal's Triangle

rows = 10

triangle = []

for i in range(rows):
    row = []

    for j in range(i + 1):
        if j == 0 or j == i:
            row.append(1)
        else:
            value = triangle[i - 1][j - 1] + triangle[i - 1][j]
            row.append(value)

    triangle.append(row)

print("First 10 Rows of Pascal's Triangle:\n")

for row in triangle:
    print(row)
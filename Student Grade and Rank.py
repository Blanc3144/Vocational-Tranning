# Q19. Student Grade and Rank

names = []
marks = []

print("Enter details of 10 students:")

for i in range(10):
    name = input(f"Student {i+1} Name: ")
    mark = int(input("Marks: "))

    names.append(name)
    marks.append(mark)

rank = [1] * 10

for i in range(10):
    for j in range(10):
        if marks[j] > marks[i]:
            rank[i] += 1

print("\nStudent Details\n")

print("Name\tMarks\tGrade\tRank")

for i in range(10):

    if marks[i] >= 90:
        grade = "A"

    elif marks[i] >= 75:
        grade = "B"

    elif marks[i] >= 60:
        grade = "C"

    elif marks[i] >= 40:
        grade = "D"

    else:
        grade = "F"

    print(names[i], "\t", marks[i], "\t", grade, "\t", rank[i])
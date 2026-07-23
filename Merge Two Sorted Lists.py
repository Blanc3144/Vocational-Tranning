# Q26. Merge Two Sorted Lists

list1 = []
list2 = []

print("Enter first sorted list of 10 integers:")

for i in range(10):
    list1.append(int(input(f"List1[{i+1}]: ")))

print("\nEnter second sorted list of 10 integers:")

for i in range(10):
    list2.append(int(input(f"List2[{i+1}]: ")))

merged = []

i = 0
j = 0

while i < len(list1) and j < len(list2):

    if list1[i] <= list2[j]:
        merged.append(list1[i])
        i += 1
    else:
        merged.append(list2[j])
        j += 1

while i < len(list1):
    merged.append(list1[i])
    i += 1

while j < len(list2):
    merged.append(list2[j])
    j += 1

print("\nMerged Sorted List:")
print(merged)
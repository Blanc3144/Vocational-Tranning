# Q11. Common Elements

list1 = []
list2 = []
common = []

print("Enter first list of 15 integers:")

for i in range(15):
    list1.append(int(input(f"List1[{i+1}]: ")))

print("\nEnter second list of 15 integers:")

for i in range(15):
    list2.append(int(input(f"List2[{i+1}]: ")))

for num in list1:
    if num in list2 and num not in common:
        common.append(num)

print("\nCommon Elements:")
print(common)

print("Total Common Elements =", len(common))
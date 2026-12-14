array = [[1, 2, 3],
         [4, 5, 6],
         [7, 8, 9],
         [10, 11, 12],
         [13, 14, 15]]
replace = []

print("Before changes:")
for i in range(len(array)):
    for j in range(len(array[i])):
        print(array[i][j], end=" ")
    print()

for i in range(len(array)):
    if i == len(array) - 1:
        replace = array[i]
        array[i] = array[0]
        array[0] = replace

print("After changes:")
for i in range(len(array)):
    for j in range(len(array[i])):
        print(array[i][j], end=" ")
    print()
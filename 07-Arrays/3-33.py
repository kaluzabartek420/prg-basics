array = [[1, 2, 3],
         [4, 5, 6],
         [7, 8, 9],
         [10, 11, 12],
         [13, 14, 15]]
replace = 0

print("Before changes:")
for i in range(len(array)):
    for j in range(len(array[i])):
        print(array[i][j], end=" ")
    print()

for i in range(len(array)):
    for j in range(len(array[i])):
        if j == len(array[i]) - 1:
            replace = array[i][j]
            array[i][j] = array[i][0]
            array[i][0] = replace

print("After changes:")
for i in range(len(array)):
    for j in range(len(array[i])):
        print(array[i][j], end=" ")
    print()
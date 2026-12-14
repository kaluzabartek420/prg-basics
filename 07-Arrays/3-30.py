array = [[0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0]]

for i in range(len(array)):
    for j in range(len(array[i])):
        print((i + 1) * (j + 1), end=" ")
    print()
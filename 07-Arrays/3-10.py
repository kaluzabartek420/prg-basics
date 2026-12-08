array1 = [4, 36, 12, 28, 9, 44, 5]
array2 = [5, 1, 36]

print("Numbers from the first array that do not appear in the second array: ", end="")
for i in array1:
    if i not in array2:
        print(i, end=" ")
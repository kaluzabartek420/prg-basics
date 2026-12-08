subset = True
arr1 = [2, 3, 4]
arr2 = [5, 1, 4, 2, 3]
print("The first array:",arr1)
print("The second array:",arr2)

for i in arr1:
    if i not in arr2:
        subset = False

if subset:
    print("The first array is a subset of the second one.")
else:
    print("The first array isn't a subset of the second one.")
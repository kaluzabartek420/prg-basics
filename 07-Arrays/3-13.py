def occurs(number, array):
    for i in array:
        if i == number:
            return True
    return False

n = int(input("Number: "))
array = [15, 38, 7, 23, 14]
print("Array: ", end="")
for i in array:
    print(i, end=" ")
if occurs(n, array):
    print("\nResult: number", n, "appears in the array")
else:
    print("\nResult: number", n, "does not appear in the array")
tup = (10, 20, 30, 40, 50)
print("Tuple: ", end="")
for i in tup:
    print(i, end=" ")
print("\nReverse order: ", end="")
for i in range(len(tup)-1, -1, -1):
    print(tup[i], end=" ")
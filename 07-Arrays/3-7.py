array = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]
longest = array[0]
print("Names: ", end="")
for name in array:
    print(name, end=" ")
    if len(name) > len(longest):
        longest = name
print("\nLongest name:", longest)
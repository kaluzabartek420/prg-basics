import MyArrays as ma

array = [7, 3, 8, 5, 2]
print("Numbers: ", end="")
for i in range(len(array)):
    print(array[i], end="")
    if i < len(array) - 1:
        print(",", end="")
print("\nSecond largest number:", ma.second_largest([7, 3, 8, 5, 2]))
print("Median:", ma.median([7, 3, 8, 5, 2]))
print("Smallest and largest number: " + str(ma.smallest_largest([7, 3, 8, 5, 2])[0]) + "," + str(ma.smallest_largest([7, 3, 8, 5, 2])[1]))
print("Numbers as a string:", ma.string_with_minus_signs([7, 3, 8, 5, 2]))
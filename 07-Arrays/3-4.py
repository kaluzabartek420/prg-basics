array = [-15,8,-31,47,-2,19]
maximum = array[0]
minimum = array[0]

for element in array:
    if element > maximum:
        maximum = element
    if element < minimum:
        minimum = element

print("Maximum:", maximum)
print("Minimum:", minimum)
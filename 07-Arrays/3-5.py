array = [15,8,31,47,2,19]
sumarray = 0
elements = 0

for i in range(len(array)):
    sumarray += array[i]
    elements += 1

arithmetic_mean = sumarray / elements

print("Array:", array)
print("Arithmetic mean:", arithmetic_mean)
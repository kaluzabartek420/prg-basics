arr = [7, 9, 2, 4, 5, 6]
even = []
odd = []
array_separated = []

for i in arr:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
for i in even:
    array_separated.append(i)
for i in odd:
    array_separated.append(i)

print("arr =", arr)
print("even =", even)
print("odd =", odd)
print("arr_separated =", array_separated)
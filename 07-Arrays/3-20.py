array1 = [6, 14, 48, 79, 98, 24, 31, 56, 80, 67]
even1 = []
odd1 = []

for i in array1:
    if i % 2 == 0:
        even1.append(i)
    else:
        odd1.append(i)

print("All numbers:", array1)
print("Even numbers:", even1)
print("Odd numbers:", odd1)
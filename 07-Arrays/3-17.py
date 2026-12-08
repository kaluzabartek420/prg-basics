import random

tuple = [50, 20, 40, 50, 30, 50]
value = random.choice(tuple)
count = 0
for i in tuple:
    if i == value:
        count += 1

print("Tuple: ", end="")
for i in tuple:
    print(i, end=" ")
print(f"\nValue: {value}")
print(f"Number of occurrences: {count}")
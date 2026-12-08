array = [6, 14, 48, 79, 98, 24, 31, 56, 80, 67]
greater = 0
number = int(input("Enter a number: "))

for i in array:
    if i > number:
        greater += 1

print("In the array there are", greater, "numbers that are greater than", number)
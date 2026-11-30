i = 0
even = 0
arr = [34,7,19,4,21,8]

while i < len(arr):
    if arr[i] % 2 == 0:
        even += 1
    i += 1

print("Number of even numbers:", even)
i = 0
arr = [15,8,31,47,2,19]
existed = ""
reverse = ""

while i < len(arr):
    existed += str(arr[i]) + " "
    reverse = str(arr[i]) + " " + reverse
    i += 1

print("existed array:", existed)
print("reverse array:", reverse)
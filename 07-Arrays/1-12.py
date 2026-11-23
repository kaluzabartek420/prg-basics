categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]

biggest = expenses[0]
ibiggest = 0
i = 1

while(i < len(expenses)):
    if(expenses[i] > biggest):
        biggest = expenses[i]
        ibiggest = i
    i += 1

print("Most expensive category:", categories[ibiggest])
print("Most expensive category's cost:", expenses[ibiggest])
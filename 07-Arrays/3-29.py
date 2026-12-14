def create_2d_arr(x,y):
    arr = []
    for i in range(x):
        row = []
        for j in range(y):
            row += [0]
        arr += [row]
    return arr

array = create_2d_arr(3,5)
print(array)
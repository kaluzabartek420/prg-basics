array = [[-38, 19],
         [5,40],
         [-7,11],
         [29,16]]
smallest = array[0][0]
row_smallest = 0
column_smallest = 0
largest = array[0][0]
row_largest = 0
column_largest = 0

for i in range(len(array)):
    for j in range(len(array[i])):
        if array[i][j] < array[row_smallest][column_smallest]:
            smallest = array[i][j]
            row_smallest = i
            column_smallest = j
        if array[i][j] > array[row_largest][column_largest]:
            largest = array[i][j]
            row_largest = i
            column_largest = j

print("The smallest value is", smallest, "in row", row_smallest, "and column", column_smallest)
print("The largest value is", largest, "in row", row_largest, "and column", column_largest)
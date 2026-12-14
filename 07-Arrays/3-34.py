def identity_matrix(n):
    array = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row += [1]
            else:
                row += [0]
        array += [row]
    return array

def print_array(array):
    for i in range(len(array)):
        for j in range(len(array[i])):
            print(array[i][j], end=" ")
        print()

print("Identity matrix with dimensions of 3:")
print_array(identity_matrix(3))
print("Identity matrix with dimensions of 5:")
print_array(identity_matrix(5))
print("Identity matrix with dimensions of 8:")
print_array(identity_matrix(8))
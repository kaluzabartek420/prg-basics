square_matrix = [
    [0,0,0],
    [0,0,0],
    [0,0,0]
]

def ones_on_diagonal(matrix):
    for row in range(len(square_matrix)):
        for col in range(len(square_matrix[row])):
            if row == col:
                square_matrix[row][col] = 1
    return matrix

if __name__ == "__main__":
    for row in ones_on_diagonal(square_matrix):
        for col in row:
            print(col, end=' ')
        print(end="\n")
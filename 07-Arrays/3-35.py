def transpose_matrix(m):
    # Get the number of rows and columns of the original matrix
    rows = len(m)
    columns = len(m[0])

    # Create a matrix filled with zeros with swapped dimensions
    transposed = []
    for i in range(columns):
        row = []
        for j in range(rows):
            row.append(0)
        transposed.append(row)

    # Fill the new matrix with the transposed values from the original matrix
    for i in range(rows):
        for j in range(columns):
            transposed[j][i] = m[i][j]

    # Return the transposed matrix
    return transposed

if __name__ == "__main__":
    # Test the transpose_matrix function
    print(transpose_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
    print(transpose_matrix([[1, 2, 3, 4, 5], [6, 7, 8, 9, 0]]))
    print(transpose_matrix([[5, 6, 7, 8]]))
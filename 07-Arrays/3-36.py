def convert_to_1D(array_2D):
    # Create an empty 1D array
    array_1D = []

    # Add every element of the 2D array to our 1D array
    for row in array_2D:
        for element in row:
            array_1D.append(element)

    # Return the filled 1D array
    return array_1D

if __name__ == "__main__":
    # Test the convert_to_1D function
    print(convert_to_1D([[2, 3], [1, 5]]))
    print(convert_to_1D([[5, 0, 3, 7, 5], [9, 0, 9, 1, 2]]))
    print(convert_to_1D([[2, 1], [3, 5], [7, 4], [2, 6]]))
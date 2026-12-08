def bubblesort(array):
    n = len(array)
    for i in range(n):
        for j in range(n-1-i):
            if array[j] > array[j+1]:
                h = array[j]
                array[j] = array[j+1]
                array[j+1] = h
    return array

if __name__ == "__main__":
    array1 = [4, 3, 2, 1]
    array2 = [10, 5, 7, 1, 8]
    array3 = [24, 47, 12, 8, 33, 40]
    print("Original array1:", array1)
    sorted_array1 = bubblesort(array1)
    print("Sorted array1:", sorted_array1)
    print("Original array2:", array2)
    sorted_array2 = bubblesort(array2)
    print("Sorted array2:", sorted_array2)
    print("Original array3:", array3)
    sorted_array3 = bubblesort(array3)
    print("Sorted array3:", sorted_array3)
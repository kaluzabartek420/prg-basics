def same_arrays(array1, array2):
    if len(array1) != len(array2):
        return False
    for i in range(len(array1)):
        if array1[i] != array2[i]:
            return False
    return True

def compare_arrays(array1, array2):
    print("Array 1:", array1)
    print("Array 2:", array2)
    if same_arrays(array1, array2):
        print("Comparison: arrays are the same")
    else:
        print("Comparison: arrays are not the same")

if __name__ == "__main__":
    compare_arrays(["water", "book", "sky"], ["water", "book", "sky"]) 
    compare_arrays([True, False], [True, False, True])
    compare_arrays([5, 3, 1], [5, 3, 1])
    compare_arrays([3, 2, 1], [3, 2])
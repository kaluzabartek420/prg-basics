def unique(array):
    unique_elements = []
    for i in array:
        if i in unique_elements:
            unique_elements.remove(i)
        else:
            unique_elements.append(i)
    return unique_elements

if __name__ == "__main__":
    array = [2, 3, 2, 5, 8, 1, 9, 8]
    print("Array: ", end="")
    for i in array:
        print(i, end=" ")
    print("\nUnique elements: ", end="")
    for i in unique(array):
        print(i, end=" ")
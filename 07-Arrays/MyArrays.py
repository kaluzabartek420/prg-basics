def second_largest(arr):
    if len(arr) < 2:
        return None
    n = len(arr)
    for i in range(n):
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                h = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = h
    return arr[-2]

def largest_smallest_difference(arr):
    if len(arr) < 2:
        return None
    n = len(arr)
    for i in range(n):
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                h = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = h
    return arr[-1] - arr[0]

def median(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                h = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = h
    if n % 2 == 0:
        return (arr[n//2 - 1] + arr[n//2]) / 2
    else:
        return arr[n//2]

def smallest_largest(arr):
    if len(arr) < 2:
        return None
    n = len(arr)
    for i in range(n):
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                h = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = h
    return [arr[0], arr[-1]]

def string_with_minus_signs(arr):
    result = ""
    for i in range(len(arr)):
        result += str(arr[i])
        if i < len(arr) - 1:
            result += "-"
    return result
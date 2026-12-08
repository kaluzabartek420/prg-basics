import random

def rand_elem(array):
    return array[random.randint(0, len(array)-1)]

if __name__ == "__main__":
    arr = [65, 5, 55, 15, 45, 25, 35]
    for i in range(5):
        print(rand_elem(arr))
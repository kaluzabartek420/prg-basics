arr1 = [3,7,1,0,4]
print(arr1)

arr2 = [[2,3],[7,1],[0,4]]
print(arr2)

arr3 = []
for i in range(5):
    arr3 += [7]
print(arr3)

arr4 = []
for i in range(1,10):
    arr4 += [i]
print(arr4)

arr5 = []
for i in range(1,10):
    arr5 += [i*2]
print(arr5)

import random
arr6 = []
for i in range(10):
    arr6 += [random.randint(1,20)]
print(arr6)

arr7 = []
for i in range(1,5):
    arr7 += []
print(arr7)

arr8 = []
for j in range(4):
    for i in range(2):
        arr8 += [1]
print(arr8)

arr9 = []
for j in range(5):
    for i in range(3):
        arr9 += [random.randint(1,20)]
print(arr9)

arr10 = [4,0,3]
print(arr10)

arr11 = []
for i in range(15):
    arr11 += [0]
print(arr11)

arr12 = []
for i in range(1,31):
    arr12 += [i]
print(arr12)

arr13 = []
for i in range(20):
    arr13 += [random.randint(0,1)]
print(arr13)

arr14 = []
for i in range(5):
    subarr14 = []
    for j in range(2):
        subarr14 += [False]
    arr14 += [subarr14]
print(arr14)
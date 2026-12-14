def f(student1,student2):
    i = 0
    j = 0
    grades1 = []
    grades2 = []

    while i < len(student1):
        if i % 2 == 0:
            grades1 += student1[i]
        i += 1

    while j < len(student2):
        if j % 2 == 0:
            grades2 += student2[j]
        j += 1

    sum1 = 0
    sum2 = 0

    for item in grades1:
        sum1 += int(item)
    for item in grades2:
        sum2 += int(item)

    avg1 = sum1 / len(grades1)
    avg2 = sum2 / len(grades2)

    if avg1 > avg2:
        return 1
    elif avg2 > avg1:
        return 2
    else:
        return 0

if __name__ == "__main__":
    print(f("3,4,5","4,3"))
    print(f("3,4,5","5,5,4,5"))
    print(f("3,4,5,4","4,4"))
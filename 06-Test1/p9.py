def f(size1,size2):
    s1 = 1
    s2 = 1

    if size1 == "M":
        s1 = 2
    elif size1 == "L":
        s1 = 3

    if size2 == "M":
        s2 = 2
    elif size2 == "L":
        s2 = 3

    if s1 > s2:
        return 1
    elif s2 > s1:
        return 2
    else:
        return 0

if __name__ == "__main__":
    print(f("L","S"))
    print(f("M","L"))
    print(f("S","S"))
def f(a,b):
    sum = 0
    i = a

    while i <= b:
        if i % 3 == 0:
            sum += i
        i += 1

    return sum

if __name__ == "__main__":
    print(f(1,6))
    print(f(2,10))
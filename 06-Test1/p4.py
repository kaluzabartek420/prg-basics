def f(n):
    numbers = ""
    i = 1

    while i <= n:
        numbers += str(i)
        i += 1

    return numbers

if __name__ == "__main__":
    print(f(11))
    print(f(4))
    print(f(0))
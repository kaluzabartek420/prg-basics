def f(product_code):
    sum = 0
    i = 0

    while i < 3:
        sum += int(product_code[i])
        i += 1

    if sum % 7 == int(product_code[3]):
        return True
    else:
        return False

if __name__ == "__main__":
    print(f("1082"))
    print(f("2035"))
    print(f("1114"))
    print(f("7071"))
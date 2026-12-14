def f(number, even):
    number_string = str(number)
    sum = 0
    for char in number_string:
        int_char = int(char)
        if even:
            if int_char % 2 == 0:
                sum += int_char
        else:
            if int_char % 2 != 0:
                sum += int_char
    return sum

if __name__ == "__main__":
    print(f(3124,True))
    print(f(3124,False))
    print(f(20576,False))
    print(f(20576,True))
    print(f(13115,True))
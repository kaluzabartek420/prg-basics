def f(number):
    fibo_minus_2 = 0
    fibo_minus_1 = 1
    fibo_list = [0,1]
    fibo = 0

    while(fibo < number):
        fibo = fibo_minus_2 + fibo_minus_1
        fibo_list += [fibo]
        fibo_minus_2 = fibo_minus_1
        fibo_minus_1 = fibo

    for item in fibo_list:
        if item == number:
            return True
    return False

if __name__ == "__main__":
    print(f(5))
    print(f(4))
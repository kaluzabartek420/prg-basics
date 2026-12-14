def f(n):
    fibo_nminus2 = 0
    fibo_nminus1 = 1
    if n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        i = 3
        while i <= n:
            fibo_n = fibo_nminus2 + fibo_nminus1
            fibo_nminus2 = fibo_nminus1
            fibo_nminus1 = fibo_n
            i += 1
        return fibo_n
    

if __name__ == "__main__":
    print(f(5))
    print(f(9))
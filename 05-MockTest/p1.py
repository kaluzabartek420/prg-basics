def f(amount_to_pay):
    remaining = amount_to_pay
    coins_5 = remaining // 5
    remaining -= coins_5 * 5
    coins_2 = remaining // 2
    remaining -= coins_2 * 2
    coins_1 = remaining
    coins_all = coins_5 + coins_2 + coins_1
    return coins_all

if __name__ == "__main__":
    print(f(23))
    print(f(8))
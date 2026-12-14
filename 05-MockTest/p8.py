def f(palindrom):
    backwards = ""
    for char in palindrom:
        backwards = char + backwards
    if palindrom == backwards:
        return True
    else:
        return False

if __name__ == "__main__":
    print(f("radar"))
    print(f("12-11-21"))
    print(f("book"))
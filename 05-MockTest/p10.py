def f(sentence):
    code_sum = 0
    for char in sentence:
        code_sum += ord(char)
    if code_sum % 3 == 0:
        return True
    else:
        return False

if __name__ == "__main__":
    print(f("hello world"))
    print(f("university"))
    print(f("student"))
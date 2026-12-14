def f(sentence):
    aeiouy = ["a", "e", "i", "o", "u", "y"]
    count = 0
    for char in sentence:
        if char in aeiouy:
            count += 1
    return count

if __name__ == "__main__":
    print(f("water"))
    print(f("hello world"))
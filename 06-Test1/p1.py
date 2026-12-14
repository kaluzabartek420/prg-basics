import math

def f(tree_circumference):
    d = tree_circumference / math.pi
    if d >= 50:
        return True
    else:
        return False

if __name__ == "__main__":
    print(f(200))
    print(f(100))
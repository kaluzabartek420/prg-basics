def f(name):
    if(len(name) > 0):
        acronym = name[0]
        for i in range(len(name)-1):
            if name[i] == " ":
                acronym += name[i+1]
        return acronym
    else:
        return ""

if __name__ == "__main__":
    print(f("Internet of Things"))
    print(f("For Your Information"))
    print(f("Python"))
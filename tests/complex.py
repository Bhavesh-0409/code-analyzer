def process(x):
    if x > 0:
        for i in range(x):
            if i % 2 == 0:
                print(i)
            else:
                if i % 3 == 0:
                    print("three")
                else:
                    print("odd")
    elif x == 0:
        print("zero")
    else:
        print("negative")

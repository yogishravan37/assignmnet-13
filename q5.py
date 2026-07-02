def marks():
    x = float(input("enter the marks: "))
    if x >= 75:
        print("distinction")
    elif x>= 60:
        print("first class")
    elif x>= 50:
        print("second class")
    else:
        print("fail")

marks()     
m1 = int(input("enter mark 1"))
m2 = int(input("enter mark 2"))
m3 = int(input("enter mark 3"))
if m1<40 or m2<40 or m3<40:
    print("fail")
else:
    avg = (m1+m2+m3)/3
    if  avg>=75:
        print("distinction")
    elif avg>=60:
        print("first class")
    else:
        print("obese")

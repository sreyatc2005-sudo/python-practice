a = int(input("enter side 1!!!!"))
b = int(input("enter side 2!!!!"))
c = int(input("enter side 3!!!!"))
if a==b==c:
    print("equilateral")
elif a==b or b==c or a==c:
    print("isosceles")
else:
    print("scalene")
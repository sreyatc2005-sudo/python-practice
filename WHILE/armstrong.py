number = int(input("enyter number!!!!"))
copy = number
count = 0
while(number!=0):
    digit = number%10==0
    count += 1
    number = number//10
total = 0
while(copy!=0):
    digit = copy%10
    exponent = digit**count
    total = total + exponent
    copy = copy//10
print(total)
evencount = 0
oddcount = 0
limit = int(input("enter limit!!!!"))
for num in range(1,limit+1):
    if num%2==0:
        evencount+=1
    else:
        oddcount+=1
print(evencount)
print(oddcount)
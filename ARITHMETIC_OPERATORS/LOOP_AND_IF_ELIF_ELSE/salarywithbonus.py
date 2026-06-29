salary = int(input("enter salary!!!!"))
if salary<20000:
    bonus = salary*0.20
elif salary<50000:
    bonus = salary*0.10
else:
    bonus = salary*0.05
total = salary+bonus
print(bonus)
print(total)


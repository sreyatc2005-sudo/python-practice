import random
db_number = random.randint(1,10)
attmpt_count = 0
while(True):
    if attmpt_count==3:
        print("failed to gues the number")
        break
    attmpt_count +=1
    userinput =int(input("enter number!!!!"))
    if userinput==db_number:
        print("yeah....won!!!!")
        break
    print("try again")
        
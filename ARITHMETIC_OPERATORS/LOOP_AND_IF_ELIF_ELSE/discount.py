purchase_amt = int(input("enter amount"))
if purchase_amt<1000:
    discount = purchase_amt*5/100
elif purchase_amt<5000:
    discount = purchase_amt*10/100
else:
    discount = purchase_amt*15/100
total_amt = purchase_amt-discount
print("discount=",discount)
print("total=",total_amt)
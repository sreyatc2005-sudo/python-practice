price = 750
quantity = 4
discount_per = 10
total = price *quantity
discount = total*discount_per/100
total_after_discount = total-discount
delivery_charge = 50 if total_after_discount < 2000 else 0
final_amt = total_after_discount+delivery_charge
print(final_amt)
basic = 25000
hra = basic*20/100
bonus = 5000
total_salary = basic+hra+bonus
tax = total_salary*10/100
final = total_salary-tax
print(final)
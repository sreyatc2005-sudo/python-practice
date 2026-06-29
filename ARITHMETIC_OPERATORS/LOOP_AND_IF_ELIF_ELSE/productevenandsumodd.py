product_even = 1
sum_odd = 0
for i in range(19,21):
    if i%2==0:
        product_even *= i
    else:
        sum_odd += i
print(product_even)
print(sum_odd)
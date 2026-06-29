nums = [10,11,11,12,13,14,15]
num_count = {}
for num in nums:
    num_count[num]=nums.count(num)
print(num_count)
for k,v in num_count.items():
    if v>1:
        print(k)

nums = [10,11,12,11,13,14,15]
numcount = {}
for num in nums:
    numcount[num]=nums.count(num)
print(numcount)
for k,v in numcount.items():
    if v>1:
        print(k)
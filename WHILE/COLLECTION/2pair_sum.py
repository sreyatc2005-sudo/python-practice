arr = [2,3,4,5]
target = 8
length = len(arr)-1
for i in range(0,length):
    for j in range(i+1,length+1):
        cursum = arr[i]+arr[j]
    if cursum == target:
        print(arr[i],arr[j])
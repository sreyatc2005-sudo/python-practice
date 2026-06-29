arr = [2,3,4,5]
left = 0
right = len(arr)-1
target = 8
while(left<right):
    cursum = arr[left]+arr[right]
    if cursum==target:
        print(arr[left],arr[right])
        left+=1
        right-=1
    elif cursum<target:
        left+=1
    else:
        cursum = arr[left]+arr[right-1]
        right-=1
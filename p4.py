arr=input("Enter number with space:").split()
arr=[int(x) for x in arr]
n=len(arr)
for i in range(n):
    pos=i
    small=arr[i]
    for j in range(i+1,n):
        if(small>arr[j]):
            pos=j
            small=arr[j]
    
    arr[pos]=arr[i]
    arr[i]=small
print("The modified array is ",arr)
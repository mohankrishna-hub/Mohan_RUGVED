num=int(input("Enter a number:\n"))
print("The fabonacci series upto",num,"terms is:")
first=0
second=1
for i in range(num):
    if(i==0):
        next=0
    elif(i==1):
        next=1
    else:
        next=first + second
        first=second
        second=next
    print(next)
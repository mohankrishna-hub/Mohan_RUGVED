num=input("Enter a number:\n")
digits = [int(d) for d in str(num)]
if len(digits)<3:
    print("The number",num,"is not a hill number: ")
else:
    peak_index=digits.index(max(digits))
    if(peak_index==0 or peak_index==len(digits)-1):
        print("The number ",num ," is not a hill number")
    else:
        for i in range(peak_index):
            increasing=True
            if(digits[i]>=digits[i+1]):
                increasing=False
                break
        for i in range(peak_index,len(digits)-1):
            decreasing=True
            if(digits[i]<=digits[i+1]):
                decreasing=False
                break
if increasing and decreasing:
    print("The number ",num," is a hill number\n ")
else:
    print("The number ",num, " is not a hill number\n")

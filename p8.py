string=input("Enter a string:")
n=int(input("Enter the length of each part:"))
length=len(string)
if(length%n!=0):
    print("The string can not be divide into equal parts")
else:
    num_parts=length//n
    sequence=string[:n]
    parts=[]

    for i in range(num_parts):
        part=string[i*n:(i+1)*n]
        if(part!=sequence):
            print("The string does not follow any repeated pattern ")
            break
        parts.append(part)
    else:
        print("The divided sequences are:",",".join(parts))
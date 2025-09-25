rows=int(input("Enter the no of rows: "))
cols=int(input("Enter the no of columns :"))

matrix=[]

print("Enter the elements of the matrix:\n ")

for i in range(rows):
    row=list(map(int,input().split()))
    if len(row)!=cols:
        print("Invalid input,Enter the no of elemnts in each row properly")
        exit()
    matrix.append(row)

if(rows!=cols):
    print("Enter only square matrices")
    exit()

for i in range(rows):
    for j in range(i+1,cols):
        temp=matrix[i][j]
        matrix[i][j]=matrix[j][i]
        matrix[j][i]=temp

print("The matrix is:\n ")
for row in matrix:
    print(" ".join(map(str,row)))
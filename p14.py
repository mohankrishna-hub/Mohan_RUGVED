arr=input("Enter numbers with spaces: ").split()
arr_list=[int(d) for d in (arr)]
length=len(arr_list)
occ_count=0
for i in range(length):
    for j in range(i+1,length):
      if(arr_list[i]==arr_list[j]):
         occ_count=1
         num_index=arr_list[i]
         break
    if(occ_count):
       break
if(occ_count):
   print("The elemnet",num_index,"is repeated")
else:
   print("No element is repeated")
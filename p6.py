def is_anagram(str1, str2):
    str1=str1.replace(" ","").lower()
    str2=str2.replace(" ","").lower()
    if(len(str1)!=len(str2)):
        return False
    else:
        return sorted(str1)==sorted(str2)
s1=input("Enter 1st string:\n") 
s2=input("Enter 2nd string:\n")
if(is_anagram(s1,s2)):
    print("The strings are anragams")
else:
    print("The strings are not anargams")
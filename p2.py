string=input("Enter a string:\n")
sorted_text=''.join(sorted(string))
print("Sorted string:",sorted_text)
for char in sorted(set(sorted_text)):
    print(char,":",sorted_text.count(char) )
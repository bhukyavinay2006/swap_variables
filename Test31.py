s1=input("enter a string: ")
vowel_count=0
const_count=0
for ch in s1:
    if ch in "aeiouAEIOU":
        vowel_count+1
    else:
        const_count+=1
print(vowel_count)
print(const_count)
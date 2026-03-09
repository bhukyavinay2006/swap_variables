s1=input("enter a num: ")
rev=""
for ch in s1:
    rev=ch+rev
print(rev)
print(s1[::-1])
print("palindrome" if str==rev else "not a palindrome")    
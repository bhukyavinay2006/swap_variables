s1=input("ënter a string: ")
res=""
for ch in s1:
    if ch not in res:
        res+=ch
print(res)
print("palindrome" if str==rev else "not a palindrome")
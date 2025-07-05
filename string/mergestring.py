print("enter two words")
str1=input()
str2=input()
if (len(str1)>100 or len(str1)<1) or (len(str2)>100 or len(str2)<1):
    print("invalid input")
l1=len(str1)
l2=len(str2)
if l1>l2:
    l1,l2=l2,l1
str3=""
for i in range (0,l2):
    if i<l1:
        str3=str3+str1[i]+str2[i]
    else:
        str3=str3+str2[i]
print("the final word is: ",str3)



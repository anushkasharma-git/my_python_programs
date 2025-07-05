#wap to check if a string is symmetrical or pallindrome
print("enter a word")
s=input()
new=""

l=len(s)
if (l%2==0):
    for i in range(l-1,-1,-1):
        ch=s[i]
        new=new+ch
        
    if (new==s):
        print("the above word is pallindrome")
    else:
        print("the above word is not pallindrome")

    
    half=l/2
    if (s[0:int((half-1))] == s[int(half):(l-1)]):
            print("the above word is symmetrical")
    else:
            print("the above word is not symmetrical")
else:
     mid=l/2
     for i in range(0,mid):
          ch=s[i]
          new=new+ch
     









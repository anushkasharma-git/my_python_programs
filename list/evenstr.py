#Python program to print even length words in a string'''
print("enter a statement")
str=input()
def evenstr():
    c=0
    for i in range(0,str.len()):
      if str(i)!="":
        a=a+str(i)
        c+=1
        if c%2==0:
            print("a")
        else :
            print("")
      else:
    
        evenstr()

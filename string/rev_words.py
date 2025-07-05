#Reverse words in a given String in Python

def rev_string(s):
    l=len(s)
    l=int(l)
    rev_str=""
    for i in range(0,l):
        rev_str=rev_str+s[int(l)-int(i+1)]
        
    print(f"reversed string is {rev_str}")
    return(s)

str=input("enter a string\n")
rev_string(str)




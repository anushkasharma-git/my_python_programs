# A five-digit number is entered through the keyboard. Write a 
#program to obtain the reversed number and to determine whether the
#original and reversed numbers are equal or not.

def rev_num():
    n=input("enter an integer: ")

    try:
        n=int(n)
        n1,s=str(n),""
        for i in range(0,len(n1)):
            r=n%10
            r=int(r)
            s=s+str(r)
            n=n/10
        print(f"reversed number: {s}")
    except Exception as e:
        print(e)
    
    '''try:

        str1=""
        for i in range(0,len(n)):
            r=n[len(n)-1]
            str1=str1+r
            n=n[i,len(n)]
        print(str1)
    except Exception as e:
        print(e)'''
rev_num()
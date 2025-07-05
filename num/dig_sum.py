# If a five-digit number is input through the keyboard, write a program to calculate the sum of its digits.
 
def sum_digit():
    n=input("enter a number:\n")

    try:
        n=int(n)
        n1=n
        s=0
        for i in range(0,n):
            r=n%10
            r=int(r)
            s=s+r
            n=n/10
        print(f"sum of digits of {n1} is {s}")

    except Exception as e:
        print(e)

    sum_digit()

sum_digit()

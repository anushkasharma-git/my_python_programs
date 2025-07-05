print("enter the year to be checked")
n=int(input())
if n<400:
    if n%4==0:
      print("leap year")
    else:
       print("not a leap year")
elif n>=400:
    if n%400==0 & n%100==0:
       print("leap year")
    else:
       print("not a leap year")
else:
    print("not a leap year")

    

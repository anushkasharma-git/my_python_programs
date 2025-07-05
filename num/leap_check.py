#Write a program to check whether a given year is a leap year or not
def leap():
    y=input("enter the year: ")
    try:
        y=int(y)
        if y<100:
            if y%4==0:
                print("it is a leap year")
            else:
                print("it is npt a leap year")
        elif y>100:
            if y%100==0:
                if y%4==0 and y%400==0:
                    print("it is a leap year")
                else:
                    print("it is not a leap year")
            elif y%4==0 or y%400==0:
                print("it is a leap year")
            else:
                print("it is not a leap year")
        else:
            print("it is not a leap year")
        print("________________\n")
    except:
        print("enter a valid year")
    leap()
leap()



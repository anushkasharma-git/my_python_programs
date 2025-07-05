# According to the Gregorian calendar, it was Monday on the date
#01/01/01. If any year is input through the keyboard, write a
#program to find out what is the day on 1st January of this year.

'''def day_on_1st_jan():
    y=input("enter the year: ")
    week=['mon','tues','wed','thurs','fri','sat','sun']
    try:
        y=int(y)
        y1=y
        n=(365*y1)-(y1/4)
        n1=n%7
       
        if int(n1)>7:
            print(f"the day on 1st jan {y1} was {week[n1]}")
        else:
            n1 =int(n1)-7
            print(f"the day on 1st jan {y1} was {week[n1]}")

    except Exception as e:
        print(e)

    day_on_1st_jan()
day_on_1st_jan() '''

###############################################

'''if n1=='1':
    print(f"the day on 1st jan {y} was Tuesday")
elif n1=='2':
        print(f"the day on 1st jan {y} was wednesday")
elif n1=='3':
        print(f"the day on 1st jan {y} was Thursday")
elif n1=='4':
        print(f"the day on 1st jan {y} was Friday")
elif n1=='5':'''

def day_on_1st_jan():
    y=input("enter the year:\n")
    lp=0
    week=['sun','mon','tues','wed','thurs','fri','sat']
    try:
        y=int(y)
        y1=y
        for i in range(0,y1):
            y1=y1%7
            if len(str(y1))==1 and y1<7:
                no_of_extra_days=y1
                
        print(f"no_of_extra_days: {no_of_extra_days}")
                
        for i in range(4,y):
            if (i%4==0 and i%100!=0) or (i%400==0):
                lp=lp+1
        print(f"no of leap years: {lp}")
        if lp>no_of_extra_days:
            n=lp+no_of_extra_days
            for i in range(0,n):
                n=n%7
                if len(str(n))==1 and n<7:
                    n1=n
        else:
            n=no_of_extra_days-n
            for i in range(0,n):
                n=n%7
                if len(str(n))==1 and n<7:
                    n1=n
        
        print(f"day on 1st jan, {y}: {week[n]}") 
    
    except Exception as e:
      print(e)
    day_on_1st_jan()
day_on_1st_jan()

    

        
            

        
            

            

            


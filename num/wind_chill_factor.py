#Wind-chill factor is the felt air temperature on exposed skin due to wind. 
#The wind chill temperature is always lower than the air temperature and is
# calculated as per the following formula
# wcf = 35.74 + 0.6215t + (0.4275t - 35.75) * v^0.16 
#where t is the temperature and v is the wind velocity. 
#Write a program to receive values of temperature and wind velocity and calculate the wind-chill factor.

def wcf():
    print("enter the following parameters:")
    t=input("temperatur: ")
    v=input("wind velocity: ")

    try:
        t,v=float(t),float(v)
        wcf=35.74+(0.6215*t)+(((0.4275*t)-35.75)*(v**0.16))
        print(f"the wind chill factor is: {wcf}")

    except Exception as e:
        print(e)

wcf()
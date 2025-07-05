#Temperature of a city in Fahrenheit degrees is input through the keyboard. Write a program to convert this temperature into Centigrade degrees.

def temp_converter():
    t=input("enter the temperature of your city in fahrenheit:\n")
    try:
        t=float(t)
        t1=(t-32)*(5/9)
        print(f"your temp in celcius is:{t1}")    
    except Exception as e:
        print(e)
    
    temp_converter()

temp_converter()


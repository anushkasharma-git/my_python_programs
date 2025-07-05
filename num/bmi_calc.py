# The Body Mass Index (BMI) is defined as the ratio of the weight of a 
#person (in kilograms) to the square of the
#height (in meters). Write a program that receives weight and height, 
#calculates the BMI, and reports the BMI category as per the following 
#table: - Underweight: BMI < 18.5 - Normal weight: 18.5 <= BMI < 25.0 -
#Overweight: 25.0 <= BMI < 30.0 - Obese: BMI >= 30.0
import math
def bmi_index():
    w=input("enter your weight in kg: ")
    h=input("enter your height in meters: ")
    try:
        w,h=float(w),float(h)
        bmi=w/(math.pow(h,2))
        if bmi<18.5:
            print("underweight")
        elif bmi>=18.5 and bmi<25:
            print("normal weight")
        elif bmi>=25 and bmi<30:
            print("overweight")
        else:
            print("obese")
        print("________________________\n")
    except:
        print("enter a valid input")
    bmi_index()
bmi_index()
        
#A certain grade of steel is graded according to the following
#  conditions: 1. Hardness must be greater than 50 2. Carbon 
# content must be less than 0.7 3. Tensile strength must be 
# greater than 5600 The grades are as follows: - Grade is 10 
# if all three conditions are met - Grade is 9 if conditions
#  1 and 2 are met - Grade is 8 if conditions 2 and 3 are 
# met - Grade is 7 if conditions 1 and 3 are met - Grade is 6 if
#  only one condition is met - Grade is 5 if none of the conditions
#  are met Write a program, which will require the user to give
# values of hardness, carbon content, and tensile strength of the 
# steel under consideration and output the grade of the steel
def steel_grade_calc():
    print("enter the following parameters wrt steel")
    h=input("hardness: ")
    c=input("carbon content: ")
    ts=input("tensile strength: ")
    try:
        h,c,ts=float(h),float(c),float(ts)
        if h>50.0 and c<0.7 and ts>5600.0:
            print("it is a grade:10 steel\n*___________________*________")
        elif h>50.0 and c<0.7:
            print("it is a grade:9 steel\n*___________________*________")
        elif c<0.7 and ts>5600.0:
            print("it is a grade:8 steel\n*___________________*________")
        elif h>50.0 and ts>5600.0:
            print("it is a grade:7 steel\n*___________________*________")
        elif h>50.0 or c<0.7 or ts>5600.0:
            print("it is a grade:6 steel\n*___________________*________")
        else:
            print("it is a grade:5 steel\n*___________________*________")
    except Exception as e:
        print(e)
    steel_grade_calc()
steel_grade_calc()

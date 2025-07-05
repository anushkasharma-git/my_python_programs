# #creating class
# class Student: 
#     name="ashi"     #by this we have assigned a value to the attribute
#                     #now all objects of this class will have same name

# #creating object
# s1=Student()
# print(s1)
# print(s1.name)
# s2=Student()
# print(s2.name)

#constructor
class stud:
    college="kiit"
    def __init__(self,fullname,ages):
        self.name=fullname
        self.age=ages
    
s3=stud("ashi",22)
print(s3.college)
print(s3.name)
print("\n",s3.age,"\n")
s4=stud("bimlat",20)
print(s4.name,"  ",s4.age)
print("\n",s4.college)
        
# class student:
#     def __init__(self):
#         pass

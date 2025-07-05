class student:
    college="kiit university"
    branch="ecs"
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    
    def welcome(self):
        print("welcome to ",student.college," ",self.name)
    
    def marking(self):
        print("your have scored: ",self.marks)
    
s1=student("ashi",77)
s2=student("bimla",22)
print(s1.welcome()," ",s1.marking(),"\n",s2.welcome()," ",s2.marking())
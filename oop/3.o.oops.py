class student:
    college="iit"
    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
    
    def get_avg(self):
        sum=0
        for i in self.marks:
            sum=sum+i
        avg=sum/3.0
        print("hello ",self.name,"your average is: ",avg)

s1=student("ashi",[90,20,100])
print(s1.name," ",s1.marks)
s1.get_avg() 
s2=student("bim",[10,2,1])
s2.get_avg()       
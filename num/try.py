lp=2020
c=0
for i in range (1,lp):
    if (i%4==0 and i%100!=0) or (i%400==0):
        c+=1

print(c)
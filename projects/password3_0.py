import math
def frequency_checker(arr,e):
    c=0
    for i in arr:
        if i==e:
            c=c+1
    return c

# print("degrees:\nvery weak\nweak\nmedium\ngood\nstrong\nvery storng")
p=input("enter your password:\n")
p=list(p)
keys=[]
values=[]

for i in p:
    keys.append(i)
    values.append(frequency_checker(p,i))

element_frequency={}
for i in range(len(keys)):
    element_frequency[keys[i]]=values[i]

print(element_frequency)
print()

element_probability={}
for key, value in element_frequency.items():
    new_value=value/len(p)
    element_probability[key]=new_value

print(element_probability)
h=0
for i in element_probability.values():
    
    h=h+(i*(math.log(i,2)))
print(f"\nh=",-h)

h_max= math.log(len(element_frequency),2)

print(f"\nh_max=",h_max)
print(f"\nh_max*100=",h_max*100)



# score=(-h/h_max)*5
# print("score= ",score)



    # parts=[]
    # for i in range(6):
    #     parts.append(h_max)
    #     h_max=h_max/5

    # print(parts)    
    # if h<=parts[1]:
    #     print("your password is very weak")
    # elif h<=parts[2]:
    #     print("your password is weak")
    # elif h<=parts[3]:
    #     print("your password is medium")
    # elif h<=parts[4]:
    #     print("your password is good")
    # elif h<=parts[5]:
    #     print("your password is strong")
    # else:
    #     print("your password is very srtong")





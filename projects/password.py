

# def password():
#     c=0
#     print("ENTER YOUR 6 DIGIT PASSWORD\nYOUR PASSWORD MUST INCLUDE:\n1- ATLEAST 1 CAPITAL LETTER\n2- ATLEAST 1 SMAL LETTER\n3- ATLEAST 1 SPECIAL SYMBOL ($,*,@)\n4- ATLEAST 1 NUMBER\n")
#     p=input("enter your password:")
#     if int(len(p))==6:
#         print("\ncondition MAIN satisfied\n")

#         for i in p:
#             if i.isupper():
#                 c=c+1
#                 print("\ncondition 0 satisfied\n")

#             else:
#              print("kindly check the password and fill according to the rules asshole:\n")
#              password()
#         if c>=1:
#             c=0
#             for i in p:
#                 if i.islower():
#                     c=c+1
#                     print("\ncondition 1 satisfied\n")
#                 else:
#                  print("kindly check the password and fill according to the rules asshole:\n")
#                  password()
#             if c>=1:
#                 c=0
#                 for i in p:
#                     if i.isdigit():
#                         c=c+1
#                         print("\ncondition 2 satisfied\n")

#                     else:
#                        print("kindly check the password and fill according to the rules asshole:\n")
#                        password()
#                 if c>=1:
#                     c=0
#                     for i in p:
#                         if i=="$" or i=="*" or i=="@":
#                             c=c+1
#                             print("\ncondition 3 satisfied\n")

#                         else:
#                             print("kindly check the password and fill according to the rules asshole:\n")
#                             password()
#                     if c>=1:
#                         print("password entered successfully")
#                     else:
#                         print("kindly check the password and fill according to the rules asshole:\n")
#     else:
#         print("kindly check the password and fill according to the rules asshole:\n")
#         password()
        




def password():
    print("ENTER YOUR 6 DIGIT PASSWORD\nYOUR PASSWORD MUST INCLUDE:\n1- ATLEAST 1 CAPITAL LETTER\n2- ATLEAST 1 SMAL LETTER\n3- ATLEAST 1 SPECIAL SYMBOL ($,*,@)\n4- ATLEAST 1 NUMBER\n")
    p=input("\nenter a 6 digit password:\n")
    c=0
    if len(p)==6:
        print("condition 1 satisfiefd\n")
        for i in p:
            if i.isupper():
                c=c+1
        if c>=1:
            print("condition 2 satisfied\n")
        else:
            print("use atleast 1 capital letter:\n")
            password()

        c=0  
        for i in p:
            if i.islower():
                c=c+1
        if c>=1:
            print("condition 3 satisfied\n")
        else:
            print("use atleast 1 small letter:\n")
            password()

        c=0
        for i in p:
            if i=='$' or i=='@' or i=='*':
                c=c+1
        if c>=1:
            print("condition 4 satisfied\n")
        else:
            print("use atleast 1 special character:\n")
            password()

        c=0
        for i in p:
            if i.isdigit():
                c=c+1
        if c>=1:
            print("condition 5 satisfied\n")
            print("password entered successfully")
            
            
        else:
            print("use atleast 1 number:\n")
            password()
    else:
        print("enter a 6 digit password")
        password()
        
password()

            
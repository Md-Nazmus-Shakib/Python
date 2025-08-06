# print("Hello World !")
#
# #this is a single line comment
#
# """
# This is a multi-line comment .
# """
# x = 10
# y = 20
# print("add = ", x+y)
# print("mul = ", x*y)
# print("div = ", y/x)
# print("sub = ", y-x)
#
# # arithmatic operator
# print("after divide only decimal point  : ", y//x)
#
# print("modules operator(vagsesh) : ", y % x)
#
# print("Power operator : " , y ** x)

#conditional logic

# marks = input("Enter your number = ")
# marks = int(marks)
#
# if marks >= 33:
#     print("Pass")
# else:
#     print("Fail")


# name = input("Enter your name = ")
# name = str(name)
#
# if name == "Shakib":
#     print("Hi! Boss.")
# else:
#     print("End")


# name = "Shakib"
# id = 22135998
# pash = 23
#
# name1 = input("Enter your name : ")
#
# id1 = input("Enter your id : ")
# id1 = int(id1)
#
# pash1 = input("Enter your age : ")
# pash1 = int(pash1)
#
# if name==name1 and id==id1:
#     print("This your boss")
# elif id==id1 or pash ==pash1:
#     print("Small Boss")
# else:
#     print("Go Away.")

#leap year

# year = input("enter a year : ")
# year = int(year)
#
# if year % 4 == 0:
#     if year % 100 == 0 and year % 400 == 0:
#         print(year, "leap year")
#     elif year % 100 != 0:
#         print(year,"leap year")
#     else:
#         print(year, "not leap year")
#
# else:
#     print(year, "is not leap year")


#"List"

# numbero = [1, 2, 3,4,5,6]
# print(type(numbero))
#
#
# print(numbero[3])
#
# numbero.append(10)
# print(numbero)
#
# print(len(numbero))
# print(1 in numbero)
# print(11 in numbero)
#
# numbero.pop()
# print(numbero)
# print(numbero.pop())


#"tuple data type?"


#"range data type"
number= range(1,10)
number10 = range(1,10,2)
print(*number10)

#"fiunction "
# def sumnation(a,b):
#
#     print(a+b)
#     return None
# a = input("a : ")
# a = int (a)
#
# b = input("b : ")
# b = int (b)
#
# sumnation(a,b)


#library function

# import random
# import datetime
# random_number = random.randint(1,100)
# print(random_number)
# print(datetime.datetime.today())

#for-loop

# numbero = ["!","@","#","$","%"]
# for number in numbero :
#     print(number)
# for i in range(5) :
#     print(i,numbero[i])
# for i in range(3,10) :
#     print(i)
#
# for i in range(1,5):
#     for j in range(1,11):
#         # print(i,"x",j,"=" ,i*j)
#         print("{} X {} = {}".format(i,j,i*j))

# for i in range(0,10,2):
#     print("Even number  : ",i)

# #"string"
# s = "shakib"
# print(len(s))
# print(s.upper())
# print(s.capitalize())
# print(s.lower())
# # strings are immutable,in a string inner character never change
# print(s.find("Shak"))
# print(s.find("ib"))
# print(s.startswith("shak"))
# print("a,b,c,d".split(","))
# print(s.split(","))
# name = s.split(",")
# print(type(name))
# name1 =",".join(name)
# print(type(name1))
# print(",".join(name))



# #whileloop
# i = 1
# while i <= 10:
#     print(i)
#     i+=1

# k=5
# n=5
# x=1
# y=1
# for i in range(0,5):
            # k-=1
            # for j in range(0,k):
            #     print(" ", end=" ")
            # print(1,  end=" ")
            # y=k
            # y=n+(n-1)-k*2
            # ans = 1
            # for h in range(0,n+(n-1)-k*2):
            #     if h%2!=0:
            #         ans = 1;
            #         for i in range(0,h):
            #             ans = ans*
            #         # ans*=i-y/y
            #         # abs(ans)
            #         # x+=1
            #         # y+=1
            #         print(1, end=" ")
            #     else:
            #         print(" ",end=" ")

                # print(" ", end=" ")
                # if n+(n-1)-k*2-1!=0:


            # for j in range(0,k):
            # #     print(" ",end=" ")
            # print(
d=[]
for i in range(1,36+1):
    if 36%i==0:
        d.append(i)
    else:
        continue
print(d)


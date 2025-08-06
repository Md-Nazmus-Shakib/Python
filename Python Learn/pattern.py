# n = input("Enter nuber : ")
# n=int(n)
# inSpace=(2*n-1)//2
# for i in range(0,n):
#     # for j in range (0,2*n-1):
#     for k in range(0,inSpace):
#         print(" ",end=" ")
#
#     if i==0 or i == n-1:
#         for k1 in range(0, 2 * i + 1):
#             print("*",end=" ")
#     else:
#         print("*",end=" ")
#         for k1 in range(1, (2 * i +1)-1):
#             print(" ",end=" ")
#         print("*",end=" ")
#
#     for k in range(0,inSpace):
#         print(" ",end=" ")
#     print()
#     inSpace-=1
import math
n=input("Enter number :")
n=int(n)
# count = int(math.log10(n)+1)
# # count=0
# # if (n == 0):
# #     count = 1
# # else:
# #     while(n>0):
# #
# #         x=n%10
# #         count+=1
# #         print(x)
# #         n=n//10
# print(count)
reverse = 0
while(n>0):
    x=n%10
    reverse=reverse*10+x
    n=n//10
print(reverse)

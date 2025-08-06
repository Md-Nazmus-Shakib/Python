# cnt=1
# def printName(s,cnt):
#     print(s)
#     if cnt==5:
#         return
#     else:
#         # cnt+=1
#         printName(s,cnt+1)
# def printNumber(n):
#
#     if n==0:
#         return
#     print(n)
#     n-=1
#     printNumber(n)
#
#
#     # cnt=0
# # printNumber(20)
# printName("shakib",1)

#backtracking
# def printBacktrack(i,n):
#     if i==0:
#         return
#     print(i)
#     printBacktrack(i-1,n)
#     # print(i)
#
# printBacktrack(5,5)
#
# def printBbacktrack(i,n):
#     if i>n:
#         return
#     printBbacktrack(i+1,n)
#     print(i)
# printBbacktrack(1,5)

#sum of n numbers
# sum=0
# def numberSum(i,sum,n):
#
#     if i>n:
#         # print(sum)
#         return
#
#     numberSum(i+1,sum,n)
#     sum += i
#     print(i)
#
#     # print(sum)
# numberSum(1,0,4)
#backtrack again
# def backTrack(i,n):
#     if i>n:
#         return
#     backTrack(i+1,n)
#     print(i)
# backTrack(1,4)

#sum again

# def summm(i,sum):
#     if i<1:
#         print(sum)
#         return
#     summm(i-1,sum+i)
# summm(5,0)
#
# def functionSum(n):
#     if n==0:
#
#         return 0
#     return n+functionSum(n-1)
# print(functionSum(4))

#factorial
# def factorilp(i,fact):
#     if i<1:
#         print(fact)
#         return
#     factorilp(i-1,fact*i)
# factorilp(6,1)

#palindrom
# def stringRev(l,r):
#     if l>=r:
#         return
#     a[l],a[r]=a[r],a[l]
#     stringRev(l+1,r-1)
# def reversStr()
# str=input("Enter a string to check palindrom : ")
# a=list(str)
#
# stringRev(0,len(a)-1)
# str1="".join(a)
# print(str1==str)
def reverseStr(l,r):
    if l==r:
        return
    if (a[l]>='a' and a[l]<='z') or (a[l]>='0' and a[l]<='9'):
        reverseStr(l + 1, r)

    else:
        a.pop(l)
        reverseStr(l, r-1)


def palindromCheck(i,n):
    if i>=n//2:
        return True
    elif a[i]==a[n-i-1]:
        return palindromCheck(i+1,n)
    else:
        return False


s="race a car"
s=s.lower()
a=list(s)
reverseStr(0,len(a))
print(palindromCheck(0,len(a)))





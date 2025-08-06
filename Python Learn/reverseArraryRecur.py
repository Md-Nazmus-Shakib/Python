# def reverseArr(l,r):
#     if l>=r:
#         return
#     arr[l],arr[r]=arr[r],arr[l]
#     reverseArr(l+1,r-1)

# def revArray(i,arr):
#     if i>=len(arr)//2:
#         return
#     arr[i],arr[len(arr)-i-1]=arr[len(arr)-i-1],arr[i]
#     revArray(i+1,arr)
# arr=[1,2,3,4,5]
# revArray(0,arr)
# print(arr)
# def revString(i,n)->bool:
#     if i>=n//2:
#         return True
#     elif a[i]==a[n-i-1]:
#
#         return revString(i+1,n)
#     else:
#         return False
# s="10101010101"
# a=list(s)
# x=revString(0,len(a))
# if x==True:
#     print(s+" is palindrom")
# else:
#     print(s + " is not palindrom")

def conconnetString(i,n,s):
    if i>n:
        return

    if s[i].isalpha():





s="A man, a plan, a canal: Panama"
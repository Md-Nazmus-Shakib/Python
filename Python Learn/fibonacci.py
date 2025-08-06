#multiple recursion call
#find nth fibonacci number
def findFibo(n):
    if n<=1:
        return n
    last=findFibo(n-1)
    secondLast=findFibo(n-2)
    return last+secondLast
print(findFibo(0))
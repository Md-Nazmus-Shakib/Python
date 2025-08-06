import math
d={}
s="AAAAAAAAAAA"
i=0
l=10+i
print(len(s))
while l<=len(s):
    subString=s[i:l]
    i+=1
    l=10+i
    if subString in d:
        d[subString]+=1
    else:
        d[subString]=1
ll=[]
for dd in d:
    if d[dd]>1:
        ll.append(dd)
        print(d[dd])
    else:
        pass
# if not ll:
#     ll.append(s)

print(ll)

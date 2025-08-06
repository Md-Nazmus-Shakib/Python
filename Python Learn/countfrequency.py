# arr=[1,2,2,1,4,5,4,3]
# d={}
# for i in range(0,len(arr)):
#     # d[arr[i]]=d.get(arr[i],0)+1
#     if arr[i] in d:
#         d[arr[i]]+=1
#     else:
#         d[arr[i]]=1
# for i in d:
#     print(d[i],end=" 2")


def countFunction(p,arr,k):
    # print(arr)
    d={}
    j=p-1

    for i in range(j,-1,-1):
        # print("arri",arr[i])
        ans=arr[p]-arr[i]
        if k<=0:
            pass

        elif ans>k :
            # print(11111111111111111119)
            pass
        elif ans==0:
            pass
        else:
            arr[i]=ans+arr[i]
            k-=ans
        if arr[i] in d:
            d[arr[i]] += 1
        else:
            d[arr[i]] = 1
    print(d)
    for i in range(0,len(arr)):
        d[arr[i]]=d.get(arr[i],0)+1

    l=[]
    for i in d:
        l.append(d[i])
    #
    #
    #
    l.sort()
    # # print(l)
    # # print(l[len(l) - 1])
    #
    return l[len(l)-1]
#m=[9930,9923,9983,9997,9934,9952,9945,9914,9985,9982,9970,9932,9985,9902,9975,9990,9922,9990,9994,9937,9996,9964,9943,9963,9911,9925,9935,9945,9933,9916,9930,9938,10000,9916,9911,9959,9957,9907,9913,9916,9993,9930,9975,9924,9988,9923,9910,9925,9977,9981,9927,9930,9927,9925,9923,9904,9928,9928,9986,9903,9985,9954,9938,9911,9952,9974,9926,9920,9972,9983,9973,9917,9995,9973,9977,9947,9936,9975,9954,9932,9964,9972,9935,9946,9966]
m=[1,2,4]
a=3056
ff=[]

m.sort()

for i in range(len(m)-1,-1,-1):
    n = m.copy()
    n.sort()
    ff.append(countFunction(i,n,a))
    n.clear()


ff.sort()
print(ff[len(ff)-1])

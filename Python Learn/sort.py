def selection_sort(n,arr):
    for  i in range(0,n-1):
        min=i
        for j in range (i+1,n):
            if arr[j]<arr[min]:
                min=j
        arr[i],arr[min]=arr[min],arr[i]
    return arr
def bubble_sort(n,arr):
    for i in range(n-1,-1,-1):
        for j in range(0,i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr


arro=[2,3,4,5,1]
print(bubble_sort(len(arro),arro))


def reverseStr(l, r):
    if l >= r:
        return
    if a[l].isalpha() and a[r].isalpha():
        pass
    else:
        a[l],a[r]=a[r],a[l]



s = "A man, a plan, a canal: Panama"
a = list(s)
print(a)
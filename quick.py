a=[50,30,20,60,40]
def quick(a):
    if len(a)<=1:
        return a
    pivot=a[0]
    left=[x for x in a if x<pivot]
    middle=[x for x in a if x==pivot]
    right=[x for x in a if x>pivot]
    return quick(left)+middle+quick(right)
print(quick(a))
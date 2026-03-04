def lonely_int(arr):
    res=0
    for i in arr:
        res=res^i
    return res
arr = [1, 1, 3, 3, 2]
print(lonely_int(arr))
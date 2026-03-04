def reverse(n):
    f=31
    l=0
    rev=0
    while(f>=l):
        if n&(1<<f)!=0:
            rev=rev | (1<<l)
        if n&(1<<l)!=0:
            rev=rev | (1<<f)
        f-=1
        l+=1
    return rev
    
    
n=int(input("enter num"))
print(reverse(n))
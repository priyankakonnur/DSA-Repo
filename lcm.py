def lcm(a,b):
    res=max(a,b)
    while(True):
        if res%a==0 and res%b==0:
            break
        res+=1
    return res

a=int(input("enter a"))
b=int(input("enter b"))
print(lcm(a,b))
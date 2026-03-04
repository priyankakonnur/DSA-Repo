def gcd(a,b):
    while(a!=0 and b!=0):
        if a>b:
            a=a%b
        else:
            b=b%a
    if a!=0:
        return a
    else:
        return b

a=int(input("enter a"))
b=int(input("enter b"))
print(gcd(a,b))
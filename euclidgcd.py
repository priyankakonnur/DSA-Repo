def gcd(a,b):
    while(a!=b):
        if a>b:
            a=a-b
        else:
            b=b-a
    return a

a=int(input("enter a"))
b=int(input("enter b"))
print(gcd(a,b))
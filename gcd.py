def gcd(a,b):
    min=0
    if a<b:
        min=a
    else:
        min=b
    for i in range(min,0,-1):
        if a%i==0 and b%i==0:
            return i
            
    
a=int(input("enter a"))
b=int(input("enter b"))
print(gcd(a,b))
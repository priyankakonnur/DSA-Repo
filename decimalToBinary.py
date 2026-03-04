def decToBinary(n):
    b=""
    while(n>=1):
        x=n%2
        b=str(x)+b
        n=n//2
        
    return b

def binTodec(b):
    res=0
    powOf2=1
    for i in range(len(b)-1,-1,-1):
        if b[i]=='1':
            res=res+powOf2
        powOf2=powOf2*2
    
    return res
    
    

n=int(input("enter number"))
b=decToBinary(n)
print(b)
print(binTodec(b))    
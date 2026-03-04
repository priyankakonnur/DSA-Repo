

def numTrail(num):
    res=0
    powOf5=5
    while(num>=powOf5):
        res=res+(num//powOf5)
        powOf5 *=5
    return res


n=int(input("enter number"))

zeros=numTrail(n)
print(zeros)
    
        
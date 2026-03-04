def powOf2(n):
    if n==0:
        return False
    return n&(n-1)==0

n=int(input("enter num"))
print(powOf2(n))
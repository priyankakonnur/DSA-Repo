import math
def noOfTZ(n):
    # return int(math.log2((n & -n)^n))
    return int(math.log2(n & -n))

n=int(input("ener"))
print(noOfTZ(n))
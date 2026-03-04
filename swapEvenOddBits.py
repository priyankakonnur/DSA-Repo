def swapEvenOddBits(n):
    return ((n&0xaaaaaaaa)>>1) |((n&0x55555555)<<1)

n=int(input("enter num"))
print(swapEvenOddBits(n))
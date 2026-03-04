# def rightMSB(n):
#     pos=0
#     m=1
#     if n==0:
#         return "there is no right most set bit"
#     while(n&m==0):
#         m= m<<1
#         pos+=1
#     return pos+1

def rightMSB(n):
    return (n& -n).bit_length()
n=int(input("enter num"))
print(rightMSB(n))

        
        
    
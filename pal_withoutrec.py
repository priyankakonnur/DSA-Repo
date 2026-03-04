
def reverse(num):
    rev =0
    while(num!=0):
        rem=num%10
        rev=rev*10+rem
        num=num//10
    return rev
    
n=int(input("enter a number"))
num=reverse(n)
if(num==n):
    
    print("palindrome")
else:
    print("not palindrome")
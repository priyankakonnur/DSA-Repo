def counting(num):
    count=0
    while(num>0):
        num=num//10
        count += 1
    return count

n=int(input("enter number"))
counts=counting(n)
print("no of digits in number: ",counts)
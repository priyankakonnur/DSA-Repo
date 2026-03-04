def primeFactor(n):
    i=2
    while i>1:
        while n%i==0:
            print(i)
            n=n/i
        i+=1

n=int(input("enter n"))
primeFactor(n)
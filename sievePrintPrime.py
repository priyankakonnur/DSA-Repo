def sieve_print_primes(n):
    prime = [False] * (n + 1)
    i=2
    while i*i<=n:
        if prime[i] == False:
            for j in range(i * i, n + 1, i):
                prime[j] = True
        i+=1

    for i in range(2, n + 1):
        if prime[i] == False:
            print(i)


n = int(input("Enter number: "))
sieve_print_primes(n)
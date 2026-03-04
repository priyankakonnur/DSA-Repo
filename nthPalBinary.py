def reverse(n, l):
    f = l - 1  # most significant bit index
    lo = 0     # least significant bit index
    rev = n    # start with original, then swap bits
    while f > lo:
        msb = (n >> f) & 1
        lsb = (n >> lo) & 1
        # Clear and set bits at both positions
        if msb:
            rev |= (1 << lo)
        else:
            rev &= ~(1 << lo)
        if lsb:
            rev |= (1 << f)
        else:
            rev &= ~(1 << f)
        f -= 1
        lo += 1
    return rev

def nthpalbinary(n):
    count = 0
    l = 0
    while count < n:
        l += 1
        count += pow(2, (l - 1) // 2)
    count -= pow(2, (l - 1) // 2)

    ele = n - count - 1
    ans = (1 << (l - 1)) | (ele << (l // 2))
    ans = ans | reverse(ans, l)
    return ans  # ← was missing!

n = int(input("Enter n: "))
result = nthpalbinary(n)
print(result)
print(bin(result)[2:])
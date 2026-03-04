def check_bits(ar, mask):
    count = 0
    for num in ar:
        if (mask & num) == mask:
            count += 1
    return count

def max_and_value(ar):
    mask = 0
    res = 0
    for i in range(31, -1, -1):  # i >= 0, so i-- (note: original has bug: i++ should be i--)
        mask = (1 << i) | res
        count = check_bits(ar, mask)
        if count >= 2:
            res = res | mask
    return res

ar = [16, 9, 6, 13]
print(max_and_value(ar))
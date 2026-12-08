# Amazon question find power a^n = ?, let a = 2, n= 16
# Small problem is a^0 -->>> 2^0 = 1 and a^1 = a or 2^1 = 2 <<<<<--------- BASE CONDITIONS

def powerOf(a,n):
    if n == 0:
        return 1
    if n == 1:
        return a

    b = powerOf(a,n//2)

    # if n == EVEN
    if n % 2 == 0:
        return b * b

    # if n == ODD
    if n % 2 != 0:
        return b * b * a


if __name__ =="__main__":
    power = powerOf(2,17)
    print(f'Power of Number: {power}')
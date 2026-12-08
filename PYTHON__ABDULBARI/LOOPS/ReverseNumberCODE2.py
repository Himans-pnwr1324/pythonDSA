""" BEST
n = 1245
rem = 0
while n>0:
    r = n%10
    rem = rem * 10 + r
    n = n//10
print(f"reverse order = {rem}")
"""
#option 1

"""n = int(input("Enter Number = "))

while n>0:
    r = n % 10
    n = n // 10
    print(r, end = "") #print(f"Reverse = {r}")
print(f"\nReverse = {r}")
"""
# option 2

n = int(input("Enter Number = "))

rev = 0

while n > 0:
    r = n % 10
    rev = rev * 10 + r
    n = n // 10
print("Reverse =", rev)
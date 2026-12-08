import math

n = int(input('n = '))
'''i = n
while(i>1):
    i = i - 3
    print(f"{i}, Ayushi")

# time Complexity = O(n)
'''
'''
i = n
while(i>1):
    i = i - 3
    print(f"{i}, Vashisht")

# Time  Complexity = O(n)
# Lower bound == upper bound => 2
'''

i = 1
while(i<n):
    #i = 2 * i
    i = math.sqrt(i) # same as i^(1/2) or i ** 0.5
    print(i)
# n = 16
# 2      as you see that when n = 16 or any number, when i multiplies with 2, then the number is doubled the time
# 4      2^1, 2^2,2^3,2^4.........n^2 ( 2 ki power '^') this is pattern notice it print the double of number
# 8      WHich reduces what the iteration, so whenever the iteration reduces in significant amount there we calcuate
# 16     the log2 ===>> as here log2.16 = log2.2^4 ==> 4 log2.2 (log2.2 = 1) => 4 * 1 = 4
# if was 3 * 1 then log3.? = ?? and so on
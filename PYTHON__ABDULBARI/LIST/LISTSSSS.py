from time import process_time_ns
from traceback import print_tb

l   =    [1,'john',True,25.5,'A',30+2j]
#index =  0    1    2    3    4    5
print(l)

l[0] = 0
print(l) #[0, 'john', True, 25.5, 'A', (30+2j)]
l[2] = False
print(l)# [0, 'john', False, 25.5, 'A', (30+2j)]
print()
l1  =   [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#index-> 0  1  2  3  4  5  6  7  8  9
print(l1) #[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
l1[6] = 100
print(l1) #[1, 2, 3, 4, 5, 6, 100, 8, 9, 10] at index 6 value 7 replace by 100
x=  l1[5]
print(x) # 6 ---> value at index 5 = 6

print()
print(l1[:])
print(l1[0:])
print(l1[3:])
print(l1[0:-1])
print(l1[3:8])
print(l1[2:9])
print(l1[::-1])
#Index:    0   1   2   3   4   5   6   7   8   9
#Value:    1   2   3   4   5   6   7   8   9   10
#index   -10  -9  -8  -7  -6  -5  -4  -3  -2  -1
print(l1[-1:-1:-1]) # []
print(l1[-1:10:-1])# []
print(l1[-1:-10:1])# [] either condition is true but direction by step size is right side while, start and end is left direction facing
print(l1[:-9:]) #output [1] ==>-9 refers to index 1. from left to right walk l1[0:1:1]
# l1[0:1:1] => so 1 is the  output
#Index:    0 1 2 3 4 5 6 7 8 9
#Value:    1 2 3 4 5 6 7 8 9 10

#Negative:
 #        -10 -9 -8 -7 -6 -5 -4 -3 -2 -1

l1[0:3] = [100,200,300] # from stat to end - 1 , end = 3 so 3-1 = 2 index upto changes
print(l1) #[100, 200, 300, 4, 5, 6, 100, 8, 9, 10]

print()
print(l1)
print("the length of list1 = ",len(l1))
l1[0:3] = [100,200] # here i give only two value or object in list
print(l1) #[100, 200, 4, 5, 6, 100, 8, 9, 10] here the object at index 2 is gone and list size also reduced
print('the new length of list1= ',len(l1))

print()
print(l1)
l1[0:3] = [200, 300, 400, 500 ,600]
print(l1)
print('again updated length of list1 = ',len(l1))
###### " + " concatnation operator

print()
l3 = l + l1
print(l3)

l4 = [1,2,3]
#l4 = l4 + 4  <--- Error ❌❌❌
print(l4)
l4 = l4 + [4]
print(l4)

# extend()
l4.extend([5,6,7])
print(l4)

print()
#  [1, 2, 3, 4, 5, 6, 7]
l5 = 1 in l4
print(l5)
print('h' in l4)
print()

l6 = [1,2,3,4,5]
print(l6 * 2) #[1, 2, 3, 4, 5, 1, 2, 3, 4, 5]

l6 = [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
print()
print(l6)
print('h' not in l6)
print(10 not in l6)
print(2 not in l6)

print()
l10 = [5,6,7,8,9]
l11 = l10.copy()
print(l10)
print(id(l10)) #2536886804288
print(l11)
print(id(l11)) #2536882404224
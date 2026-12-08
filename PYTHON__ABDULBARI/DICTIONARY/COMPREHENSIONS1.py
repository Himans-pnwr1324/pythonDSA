dict1 = {}
print(type(dict))
dict1[1]=  'mango'
dict1[2]= 'guava'
print(dict) # {1: 'mango', 2: 'guava'}

# use a loop for dictionary filling
print('\n')
for x in range(3,10):#at 1 & 2 already have mango and guava so start form 3 key else if we start from 1 to 10 then mango and guava replace with number squares
    dict1[x] = x**2 # dict[3] = 3 ** 2 => 9, dict[4] = 4 ** 2 => 16  so on...
print(dict1)

print('\n')
# dict = dict( (iterable pairs) )   ===> use of tuple and then unpacking tuple of two element as (key, value) one tuple body of parenthesis () with two values.
#dict(                         )    ← Function call
#      │
#      ▼
#      (                     )      ← One big tuple
#      │
#       ├── (1,2)            ← key-value pair
#      ├── (2,'mango')      ← key-value pair
#       ├── (3,'guava')      ← key-value pair
#       └── (4,16)           ← key-value pair
d = dict(((1,2),(2,'mango'),(3,'guava'),(4,16)))
print(d)

print('\n\n')# optional to understeand if object in list format then convert into dictionary
pairs = [
    (1, 2),
    (2, 'mango'),
    (3, 'guava'),
    (4, 16)
]
d1 = dict(pairs)
print(d1)

print('\n')
d2 = dict(([1,100],[2,200],[3,300]))
print(d2) #{1: 100, 2: 200, 3: 300}

print('\n')
d3 = dict(('12','ab','23','bc')) # only with length = 2 if len = 3 or is int type error mostly with str use
print(d3)

print('\n')
print("the other type to dictionary : \n")
lst = [[1,2],[2,3],[3,4],[5,6],[6,7]]
st = ((1,10),(2,20),(3,30),(4,40),(5,50))
print(lst)
print(st)
print()
dd = dict(lst)
ddd = dict(st)
print(dd)
print(ddd)

#######################################3
print('\n')
l1 = {'a','b','c'}
l2 = {'apple','ball','cat'}  
print(dict(zip(l1,l2))) #{'b': 'apple', 'c': 'ball', 'a': 'cat'}
print('\n')
l3 = ['a','b','c']
l4 = ['apple','ball','cat']
print(dict(zip(l3,l4))) #{'a': 'apple', 'b': 'ball', 'c': 'cat'}

print('\n')
s1 = {1,2,3}
str = 'hsp'
print(dict(zip(s1,str))) #{1: 'h', 2: 's', 3: 'p'}

print()
d2 = dict(zip([1,2,3],(10,20,30,40,50)))
print(d2) #{1: 10, 2: 20, 3: 30} else other 40,50 are ognoreed beacse no pair to them to amke key adn value pair and uneven iterable elements
# enumerate()
l1 = [10,20,30]
for x in enumerate(l1):
    print(x)
# it give index to the value or can say index, value and form a tuple
# (0, 10)
# (1, 20)
# (2, 30)
d = dict(enumerate(l1))
print(d) #{0: 10, 1: 20, 2: 30}

print('-----------------------------------------------------------')

# set see first
st = {x for x in range(1,11)}
print(st)

#  but we need dictionary so we have to give in key and value pairs so
dd = {x:x  for x in range(1,10) }
print(dd) #{1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9}
sq = {x:x**2  for x in range(1,10) }
print(sq) #{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81}
coma = {(x,x**3) for x in range(1,5)}
print(coma) #{(1, 1), (3, 27), (4, 64), (2, 8)}

print('\n')
dict2 = {x:y for x,y in zip([1,2,3,4,5],(10,20,30,40,50))}
print(dict2) #{1: 10, 2: 20, 3: 30, 4: 40, 5: 50}

print('\n')
l2 = {'a','b','c'}
l3 = {'apple','ball','cat'}
di = {x:y for x,y in zip(l2,l3)}
print(di) #{'c': 'apple', 'a': 'ball', 'b': 'cat'}
dii = {(x,y) for x,y in zip(l2,l3)}
print(dii)  #{('c', 'apple'), ('a', 'ball'), ('b', 'cat')}

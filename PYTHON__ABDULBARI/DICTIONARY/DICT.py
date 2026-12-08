from traceback import print_tb

d = {100: 'himanshu',101:'ayushi','marryingDate':2032}
print(d)
#Accessing  the Dictionary
print(d[101])
print(d['marryingDate'])
print()

d1= {'tuple': 101}
print(d1) #{'tuple': 101}
del d1
#print(d1) #NameError: name 'd1' is not defined. Did you mean: 'd'?
print()
# new d1 again

d1 = {101:'john',102:'smith',103:'mark',104:'david'}
print(d1)
del d1[102]
print(d1) #{101: 'john', 103: 'mark', 104: 'david'}
print()

d1[105] = 'mathew'
print(d1)  #{101: 'john', 103: 'mark', 104: 'david', 102: 'mathew'} adds the new object of key - value in the last of dictionary
# to insert in middle dictionary not possible directly so let first convert into list then do it
lst = list(d1.items())
print(lst)
print(type(lst))

print()
# {101: 'john', 103: 'mark', 104: 'david', 105: 'mathew'}
lst.insert(1,(102,'cena'))
print(lst)
d1 = dict(lst)
print(d1) #{101: 'john', 102: 'cena', 103: 'mark', 104: 'david', 105: 'mathew'}
d1[106] = 'me'
print(d1) #{101: 'john', 102: 'cena', 103: 'mark', 104: 'david', 105: 'mathew', 106: 'me'}
print(end = '\n\n')

for i in d1:
    print(i, end = ' ') #101 102 103 104 105 106
# as you can se see only give the key for the vaue
print('\n')
#for k in d1:
    #print(k, d1[k], end = ' ') #101 john 102 cena 103 mark 104 david 105 mathew 106 me
 #   print(k,':',d1[k],end= ', ') #101 : john, 102 : cena, 103 : mark, 104 : david, 105 : mathew, 106 : me,
'''for x in [10, 20, 30]:      # list
    print(x)

for ch in "hello":          # string
    print(ch)

for key in d1:              # dictionary (keys)
    print(key)

for key, value in d1.items():   # dictionary items
    print(key, value)
    
for key, value in d1:
    print(key, value)  
    output --> TypeError: cannot unpack non-iterable int object
'''
for k,v in d1.items():
    print(k,v)
# 101 john
# 102 cena
# 103 mark
# 104 david
# 105 mathew
# 106 me
print(d1.items()) #dict_items([(101, 'john'), (102, 'cena'), (103, 'mark'), (104, 'david'), (105, 'mathew'), (106, 'me')])

print('\n\n')
for k,v in enumerate(d1):
    print(k,v)
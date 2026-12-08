from functools import update_wrapper
from traceback import print_tb

dict1 = { 101:'prodcution',102:'accounts',103: 'sales & marketing', 104:'inventory'}
print(dict)
print()

dict2 = dict1.copy() # shallow copy
for i in dict2.items(): # dict2 keys is only holding the key 101 of dict1
    print(i) # only hold same copy of dict objects

print(id(dict1)) #1479090905344
print(id(dict2)) #1479091360832
print()
print(id(dict1[101])) #2211843871536
print(id(dict2[101])) #2211843871536

# ------------------->  update(iterable)

dict1.update({105:'communication'})
print(dict1)

print()
dict3 = {106:'commercial',107: 'private', 108:'govt'}
dict1.update(dict3)
print(dict1) #{101: 'prodcution', 102: 'accounts', 103: 'sales & marketing', 104: 'inventory', 105: 'communication', 106: 'commercial', 107: 'private', 108: 'govt'}
print()


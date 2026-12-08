d = { 101:'prodcution',102:'accounts',103: 'sales & marketing', 104:'inventory'}
for i in d:
    print(i,d.get(i))
    #print(i)
#   print(i,d[i])

#->>>>>>>>>>>>>>>>>>>>>>>> get(key, value)

print('\n')
for i in d.items():
    print(i)

print()
print(d.get(102)) # accounts

print()
#print(d[106]) # KeyError: 106 ===> when key not present
print(d.get(106))  # None
print(d.get(106, 'key not present')) #  key not present

print()
print(d.items()) # Order pair key and value in ---> tuple of key value elements --> dict_items([(101, 'prodcution'), (102, 'accounts'), (103, 'sales & marketing'), (104, 'inventory')])

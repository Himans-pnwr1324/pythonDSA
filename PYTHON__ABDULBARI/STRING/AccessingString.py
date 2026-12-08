from traceback import print_tb

s = 'hello world'
for x in range(0,len(s)):
    print(s[x], end = " ") #h e l l o   w o r l d

print()
for x in range(len(s)- 1,-1,-1): # len 11 - 1 = 10 <- start, -1 is stop when reached to 0 and -1,
    # means stop now, -1 show backward direction movement
    print(s[x],end = " ")

print()
ss = 'jloo jlok'
print(ss[0:len(ss)])  #print(ss[0:len(ss):1]) ----> same both

print()
st = 'Hellopr'
print('H'not in st)
from traceback import print_tb

s = 'hello, how are you'
print(type(s))

#print(dir(str))
#help(s.endswith)

print(s.find('o'))
print(s.find('p'))
print(s.find('o',5))
print(s.rfind('o'))

print(s.count('o'))
print(s.count('o',0, 8))
print(s.count('o',0,17))

ss = 'python'
print(ss.ljust(10,'*'))
print(ss.rjust(80,'+'))
print(ss.center(60,'-'))

st = '    hlo python duniya        today             '
print("|" , st.strip() , "|") # remove both side but not middle space
print("|" , st.lstrip() , "|") #remove left side only but not middle space
print("|" , st.rstrip() , "|") #remove r side only but not the middle space

strr = '..........heloo      duinua  ++++++  '
print(strr)
print(strr.lstrip('.')) # heloo      duinua  ++++++   {explanation is below}👇👇 why this line output is this
#  lstrip('. +') → removes ., space, and + only from the left.
#  rstrip('. +') → removes them only from the right.
#  strip('. +') → removes them from both ends.


sp = '     helo   duniya      kha   duniya    se ho aap duniya'
print(sp)
print(sp.rstrip('duniya')) # will duniya if it only in the last is any spaces after duniya then nothing will happen
# below example
print()
example ='       helo   duniya      kha   duniya    se ho aap duniya     '
# all the below only applicable if the duniya is either in the first or the last
print(example.strip('duniya'))
print(example.rstrip('duniya'))
print(example.lstrip('duniya'))
#        helo   duniya      kha   duniya    se ho aap duniya
#        helo   duniya      kha   duniya    se ho aap duniya
#        helo   duniya      kha   duniya    se ho aap duniya
# as above showing no one work because want to strip duniya but have both the side is space so nothing work
print()

print('Hello','world')
print('hello' + 'world')
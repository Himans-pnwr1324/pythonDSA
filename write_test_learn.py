words = ['a','b','a','c']
freq = {}
for w in words:
    freq[w] = freq.get(w,0)+1
print(freq)
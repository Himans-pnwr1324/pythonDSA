roman = {
    'I':1,
    'V':5,
    'X':10,
    'L':50,
    'C':100,
    'D':500,
    'M':1000
}
number = input('Enter roman number: ').upper()

decimalnum = 0
i = 0

while i < len(number):
    if  i + 1 < len(number) and roman[number[i]] < roman[number[i+1]]:
        decimalnum += roman[number[i+1]] - roman[number[i]]
        i += 2
    else:
        decimalnum += roman[number[i]]
        i += 1
print(decimalnum)


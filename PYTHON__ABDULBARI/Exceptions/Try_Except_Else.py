print('please try\n')

try:
    a = int(input('Enter a = '))
    b = int(input('Enter b = '))
    c = a // b
    print("the division : ", c)
except ZeroDivisionError as err:
    print(err,'\n')
else:
    print("this statement run means no Error in Try block, the Division of a and b is :", c)
print('\n Program Terminated Successfully!')
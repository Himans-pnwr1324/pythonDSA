l = [10,20,30,40,50]

try:
    index = int(input('Enter the index = '))
    print(f'the value at index{index} : {l[index]} \n')
    print('End of try block ----> NO ERROR\n')

#except IndexError as msg:
 #   print('Invalid Index','--->>>', msg)
#except ValueError as msg:
 #   print("Enter valid input, Enter only integer values",'--->>>>', msg)
# BETTER
except (IndexError, ValueError) as msg:
    print(msg)
print('\nProgram Terminated Gracefully!')
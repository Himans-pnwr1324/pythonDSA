number_of_NOS = int(input("Enter number of  Numbers = "))
count = 0
psum = 0
nsum = 0

'''The counter (count) is used only to control the loop. 
It keeps track of how many numbers have been entered, and when count becomes equal to number_of_NOS, the loop stops.'''

while count < number_of_NOS: ##👉👉 'count' acts as a counter to run the loop exactly 'number_of_NOS' times.
    n = int(input("Enter number : "))
    if n > 0:
        psum = psum + n
    else:
        nsum = nsum + n
    count = count + 1

print(f"The Postive sum = {psum}")
print(f"The Negative sum = {nsum}")
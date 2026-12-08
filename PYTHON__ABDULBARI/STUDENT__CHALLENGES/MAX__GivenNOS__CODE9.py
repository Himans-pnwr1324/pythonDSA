number_of_NOS = int(input("Enter number of Numbers: "))
count = 0

# taking a max number to compare all other  ---> same as making the first number as max and then campare with all the number
max = int(input("\nEnter first number as max: "))

while count < number_of_NOS - 1: # here i need to change while count < number_of_NOS - 1 👇👇why is below
    n = int(input("\nEnter Remaining Numbers: "))
    if n > max:# stored in max that new maximum in max
        max = n
    count = count + 1
    print(f"\nNew max =  {max} and count = {count} keep entering bigger number!")

print("The maximum is ", max)
print("\nCount = ",count)

#👇👇why is below
#  why number_of_NOS - 1 ---> because when you enter number_of_NOS = 5 and then first nnumber max = 6
# you already got the first number and when you rntrt n = 5 number actual count becaome 6 and while number_of_NOS = 5 ??
# so number_of_NOS - 1

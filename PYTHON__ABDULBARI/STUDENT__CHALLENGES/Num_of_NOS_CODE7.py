number_of_NOS = int(input("Enter number of  Numbers = "))
count = 0
sum = 0

while count < number_of_NOS:
    n = int(input("Enter number : "))
    sum = sum + n
    count = count + 1

print(f"The sum = {sum}")
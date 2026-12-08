n = int(input("Enter number = "))
original = n
reverse = 0

while n > 0:
    rem = n % 10
    reverse  =  reverse * 10 + rem
    n = n // 10

if reverse == original:
    print(f"{reverse}, This number is Palindrome")
else:
    print(f"{reverse}, This number isn't Palindrome")
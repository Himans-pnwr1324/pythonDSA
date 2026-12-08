count = 0

while count < 10:
    n = int(input("Enter a number: "))
    if n% 3 ==0:
        print("pass or do nothing and count  = ", count)
        pass
        print("hello")
    else:
        print(n)
        count += 1
        print(f"count = {count}")
count = 0

while count < 10:
    n = int(input("Enter a number: "))
    if n% 3 ==0:
        print("Next iteration are skipped becasue condtion is true ands count is still = ", count)
        continue

    print(n)
    count += 1
    print(f"count = {count}")


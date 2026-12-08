birthdays = {
    "himanshu": "12/03/2002",
    "rahul": "10/02/1996"
}

name = input("Enter name: ")

birthday = birthdays.get(name)

if birthday:
    print(f"{name}'s birthday is {birthday}")
else:
    print(f"No birthday found for {name}.")
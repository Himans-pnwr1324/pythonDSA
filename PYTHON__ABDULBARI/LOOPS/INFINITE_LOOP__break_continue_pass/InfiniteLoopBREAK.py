while True:
    n = int(input("Enter a number: "))

    if n > 0:
        print("+VE")
    elif n < 0:
        print("-VE")
    else:
        break

'''
      if + if
          ↓
 Check ALL conditions

    if + elif + else
          ↓
 Choose ONLY ONE condition
 
 '''
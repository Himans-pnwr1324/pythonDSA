class NegativeAgeException(Exception):
    pass

def Stage(age):
    if age < 0:
        raise NegativeAgeException('Age should not NEgative')
    elif age >= 0 and age < 10:
        print('kid')
    elif age >= 10 and age < 18:
        print('cannot vote')
    elif age >= 18 and age < 80 :
        print("Eligible to VOTE")
    else:
        print("old, now you guy's need rest")

age = int(input('Enter AGE = '))

try:
    Stage(age)
except NegativeAgeException as e:
    print(e)
class Dog:
    def __init__(self,name,age):
        self.nam = name
        self.a = age

    def bark(self):
        print(f'{self.nam} says woof')

    def dontknow(self):
        print(f'at such age {self.a}, {self.nam} is serious ill')

# objects
dog1 = Dog('lucy',12)
dog1.bark()

dog2 = Dog('mark', 9)
dog2.dontknow()


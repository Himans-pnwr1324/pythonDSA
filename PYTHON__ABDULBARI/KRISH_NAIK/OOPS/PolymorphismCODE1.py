class Animal: # base/ parent class
    def speak(self):
        return 'Animal make sound'

class Dog(Animal): # derived / child class1 implementing dog method or overriding the animal class feature in it own implementations
    def speak(self):
        return 'woof! sound dog makes'

class Cat(Animal): # another class same speak() with it own implementation or definition --->>> method is only one but work different i.e is polymorphism
    def speak(self):
        return 'cat  makes MEOW! sound'

# function  that demonstrates the polymorphism
def animal_speak(animal): # here animal is parameter pass to this function
    print(animal.speak()) # Calls the speak() method on the animal object

# objects
dog = Dog()
print(dog.speak()) # call or print the method of dog child class

cat = Cat()
print(cat.speak()) # call cat class method

# way of calling the Animal or Base class
print(super(Dog,dog).speak())

# if you want to call 
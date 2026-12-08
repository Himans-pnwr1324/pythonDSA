class Animal: # Base class 1
    def __init__(self, name):
        self.name = name

    def speak(self):
        print('subclass must implement this method or call')

class Pet: # Base class 2
    def __init__(self,owner):
        self.owner = owner

class Dog(Animal, Pet): # derived class or child class
    def __init__(self,name, owner): # accessing the both classes instances
        # Calls the Animal class's __init__ method --->>> Sets self.name = name --->>>> This gives your Dog a name attribute
        Animal.__init__(self,name)
        Pet.__init__(self,owner)

    def speak(self):
        return f'{self.name} say woof'

# object of derived class or child class
dog = Dog('lucy', 'himanshu')
print(dog.speak())
print()
# way to call the base class methods
Animal.speak(dog)
super(Dog, dog).speak()

print()  # use of MRO
print(Dog.__mro__) # __mro__ shows the search order. You can call methods from ANY class in this list,
# BUT the method must actually exist in that class! If it doesn't exist, you get an AttributeError

Dog.__mro__[1].speak(dog) #Calls the speak() method from the Animal class (which is at index 1) ---->>>> Calls Animal's speak	"Call my parent's method"
#Same index [1] always refers to Animal class ---->>> You can call ANY method from Animal class: speak(), run(), jump(), eat() - all at index [1]
# Same index [2] always refers to Pet class --->>> You can call ANY method from Pet class: play(), sleep(), bark() - all at index [2]
# The index determines WHICH CLASS, and then you can call ANY METHOD that class has, regardless of method name! ✅
#Dog.__mro__[2].speak(dog) # ❌❌ error because class pet doest have speaks method so error
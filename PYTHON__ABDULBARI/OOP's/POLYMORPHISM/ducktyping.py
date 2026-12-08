class Creta:
    def drive(self):
        return "creta is driving"

class BMW:
    def drive(self):
        return "BMW Drive YOU"

def Driver(car): # object for method
    return car.drive() # calling above method

bmw = BMW()
print(Driver(bmw))

creta = Creta()
print(Driver(creta))
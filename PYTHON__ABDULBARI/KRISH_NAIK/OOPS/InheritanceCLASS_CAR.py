class Car:
    def __init__(self,window,doors,enginetype):
        self.window = window
        self.doors = doors
        self.enginetype = enginetype

    def drive(self):
        # print(f'the person drives the {self.enginetype} car') --->> will output, the person drives the petrol car ---->>>> none
        print(f'the person drives the {self.enginetype} car')
        return  "" # empty string for not get the none in output

# child class Tesla
class Tesla(Car):
    def __init__(self,window,doors,enginetype,isSelfdrive): # parent class attributes plus its own attributes or feature or qualities
        super().__init__(window,doors,enginetype)
        self.isSelfdrive = isSelfdrive

    def selfDrive(self):
        print(f'tesla support self driving {self.isSelfdrive} mode')
        return "" # to safe from None print in output window

# object
car1 = Car(4,5 , 'petrol')
print(car1.drive())
car1.drive()

print("\n")
# child class Tesla
tesla = Tesla(4,5,'electric', True)
print(tesla.selfDrive())
tesla.drive()

from traceback import print_tb


class Shape:
    def __init__(self):
         print("The area of figure: ")

class Rectangele(Shape):
    def __init__(self,height,width):
        self.height = height
        self.width = width

    def area(self):
        return self.height * self.width

class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return  3.14 * self.radius * self.radius

def print_area(shape):
    print(shape.area())

rect = Rectangele(10,20)
cir = Circle(3)

print_area(rect)
print_area(cir)

# both will work too
#print(rect.area())
#print(cir.area())
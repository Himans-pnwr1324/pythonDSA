class Rectangle:
    def __init__(self,len,bred):
        self.len = len
        self.bred = bred

    def area(self):
        return self.len * self.bred

    def perimeter(self):
        return 2 * (self.len * self.bred)

class Cuboid(Rectangle):
    def __init__(self, hei,len,bred):
        super().__init__(len,bred)
        self.hei = hei

    def volume(self):
        return self.len * self.bred * self.hei

cube = Cuboid(10,20,30)
print(cube.volume())
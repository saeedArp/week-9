class Rectangel : 
    def __init__(self,width , height):
        self.width = width
        self.height = height
    def calculate_area(self):
        return self.width * self.height  
    def calculate_primeter(self):
        return 2* (self.width + self.height)

width = float(input("enter the with ::"))
height = float(input("enter the height ::"))

rect = Rectangel(width , height)

print (f"masahat :: {rect.calculate_area()}")
print (f"mohit :: {rect.calculate_primeter()}")



class circle:
    def __init__(self, radius):
        self.radius = radius
        self.pi = 3.14

    def area(self):
        return self.pi * (self.radius ** 2)


r = float(input("Enter radius: "))

c1 = circle(r)

print("Area of circle:", c1.area())
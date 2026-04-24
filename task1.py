class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

    @property
    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"Площа {self.area}, Периметр {self.perimeter}"

rectangles = {
    "R1": Rectangle(10, 5),
    "R2": Rectangle(7, 3)
}

for name, rect in rectangles.items():
    print(f"{name}: {rect}")
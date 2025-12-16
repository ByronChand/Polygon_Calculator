import math # importing math for the get_diagonal method to use math.sqrt()

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, width): # when calling the .set_width() method you will need to pass in a width for the arguments so if 5 was the width you'd pass in object.set_width(5).
        self.width = width

    def set_height(self, height): #same as width but for height
        self.height = height
    
    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

    def get_diagonal(self):
        return math.sqrt(self.width**2 + self.height**2)

    def get_picture(self):
        if self.width > 50 or self.height > 50: # if the width or height is bigger than 50, it returns this message
            return 'Too big for picture.'
        
        picture = '' # Creating a blank string in a local variable

        for lines in range(self.height): # get's a list starting from 0 and ending at the number self.height is using range and assigns it to lines
            picture += '*' * self.width + '\n' # for each lines it will multiply the the * by the width number and concatenates it to the picture string
        return picture # returns picture

    def get_amount_inside(self, shape): # shape must be an object and be an instance of Rectangle() or Square() class since the Square class is a subclass to Rectangle
        return (self.width // shape.width) * (self.height // shape.height) #does floor division so you can see exactly have many shapes can fit in another. No Overlapping shapes

    def __str__(self):
        return f'Rectangle(width={self.width}, height={self.height})'
        
class Square(Rectangle):
    def __init__(self, side): # You add side as a paramater so you can initilize it in super()
        super().__init__(side, side) # Rectangle() class need Rectangle(width, height) this adds the side to both so Rectangle becomes Rectangle(side, side) filling in the width and height
    
    def set_width(self, width):
        self.set_side(width) # Using set_side method

    def set_height(self, height):
        self.set_side(height) # Using set_side method

    def set_side(self, side):
        self.height = side
        self.width = side

    def __str__(self):
        return f'Square(side={self.width})'

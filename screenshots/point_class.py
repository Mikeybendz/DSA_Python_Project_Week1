'''
A simple class to represent a point in 2D space,
with methods to get the coordinates and calculate the distance to another point.
'''

# importing math module to use the sqrt function for calculating distance
import math


class Point:
    # initializing the Point class with x and y coordinates
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
        
    # simplemethod to get the x coordinate
    # using -> type hint to indicate that the method returns a float value
    # https://realpython.com/lessons/pros-and-cons-type-hints/
    def getX(self) -> float:
        return self.x
    
    # simple method to get the y coordinate
    # using -> type hint to indicate that the method returns a float value
    def getY(self) -> float:
        return self.y
    
    # method to calculate the distance to another point using the distance formula 
    # using -> type hint to indicate that the method returns a float value
    # https://matplotlib.org/stable/tutorials/pyplot.html
    def distance(self, other_point: 'Point') -> float:
        return math.sqrt((self.x - other_point.x) ** 2 + (self.y - other_point.y) ** 2)
    
    def __str__(self):
        return f"(x=: {self.x}, y=: {self.y})"


# function to test the Point class by creating two points and calculating the distance between them
def point_test():
    # creating two Point objects with different coordinates
    p1 = Point( 1, 1 )
    p2 = Point( 2, 2 )
    print(f" p1: {p1}")
    print(f" p2: {p2}")
    print( f"distance p1 <-> p2 : { p1.distance(p2) }")
    
# calling the point_test function to... erm... test the test?
if __name__ == "__main__":
    point_test()
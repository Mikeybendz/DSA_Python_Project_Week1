'''
A simple class to represent a point in 2D space,
with methods to get the coordinates and calculate the distance to another point.
Calls a file (week1.csv) to use for y values in a list of points (y_list)
Generates the x values in a list of points (x_list)
'''

# importing math module to use the sqrt function for calculating distance
import math
import csv
import matplotlib.pyplot as plt
import sys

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

# Create interaction: A simple yes/no question function with a loop to check for valid input. Returns True for yes, False for no.
def yes_no_ask(question):
    """Enable a y/n user answer with loop"""
    while True:
        answer = input(question + " (y/n): ").strip().lower()
        if answer.startswith('y'):
            return True
        if answer.startswith('n'):
            return False
        print("Please type y or n.")

# function to test the Point class by creating two points and calculating the distance between them
def point_test():
    # creating two Point objects with different coordinates
    p1 = Point( 1, 1 )
    p2 = Point( 2, 2 )
    print(f" p1: {p1}")
    print(f" p2: {p2}")
    print( f"distance p1 <-> p2 : { p1.distance(p2) }")
    
def load_points_from_csv(file_path: str):
    global x_list, y_list
    x_list = []
    y_list = []
    # reading the co-located csv file and populating y_list with the values from the file
    # week1.csv required to be in same folder as py script for this to work
    try:
        with open(file_path, 'r') as csvfile:
            csv_reader = csv.reader(csvfile)
            first_row = next(csv_reader) # needed to google how to use columns in csv: https://pytutorial.com/python-extract-specific-columns-from-csv-files-quick-guide
            y_list = [float(value) for value in first_row] # Convert the first row to a list of floats
    except FileNotFoundError:
        print("Error: week1.csv not found.")
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        return
    
    x_list = list(range(1, 101)) # Generate x values from 1 to 100
    print(f"Loaded values for y: {len(y_list)}, generated values for x: {len(x_list)}")

def neighbours(origin: 'Point', distance: float):
    # Print all points within distance of origin
    global points 
    print(f"p1: x: {origin.getX():.0f}  y: {origin.getY():.0f}")
    for p2 in points:
        dist = origin.distance(p2)
        if dist <= distance:
            print(f" p2: x: {p2.getX():.0f}  y: {p2.getY():.0f}")
            print(f" distance = {dist:.5f}")
            
def plot_xy():
    # Plotting the x and y values using matplotlib
    x = [x + 1 for x in range(100)] 
    y = y_list
    plt.scatter( x, y )
    plt.grid(True)
    plt.show()
            
if __name__ == "__main__":
    if yes_no_ask("Do you want to run the point test?"):
        point_test()
    load_points_from_csv("week1.csv")
    # Create points list from x/y lists
    global points 
    points = [Point(x, y) for x, y in zip(x_list, y_list)]
    # using zip to combine x_list and y_list into a list of Point objects: https://www.w3schools.com/python/ref_func_zip.asp
    origin = points[0]  # setting the origin point to be the first point in the list of points
    if yes_no_ask("Do you want to run the first neighbours (0-20) test?"):
        neighbours(origin, 20) # defined distance to be 20 as per instruction 
    print("\nAll neighbours within set distance of 20:")
    if yes_no_ask("Do you want to run the second neighbours (0-128) test?"):
        neighbours(origin, 128)
    print("\nAll neighbours within distance of 128):")
    print("Note: If answering yes to the following question, you will experience a pop-up window.The program will end after you close the plot window.")
    # calling the plot_xy function to visualize the points on a scatter plot
    if yes_no_ask("Do you want to run the scatter plot visualisation?"):
        plot_xy()
    print("All done!, exiting gracefully :-D")
    sys.exit(0)
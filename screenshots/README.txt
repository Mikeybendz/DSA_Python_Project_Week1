README
Project Overview
This submission contains the Python implementation and developmental screenshots for the Data Structures and Algorithms module assignment. The task required the creation of a Point class, along with supporting functions to demonstrate class usage, object interactions, and data visualization through matplotlib.

Assignment Requirements
The original specification required the following components:

Class Definition:
A Python class 'Point' with two data members — x and y — representing coordinates in a 2D plane.

Core Methods:

__init__: Initializes a Point object with given x and y values.

__str__: Returns a human readable string representing the state of the Point object for easy printing of the point object state.

distance: Accepts another Point object as an argument and computes the Euclidean distance between the two points.

Additional Functional Requirements:

A Point class test function to verify correct implementation and functionality.

A function that generates 100 Point objects. In this implementation, utilising the 'csv' library, the function load_point_from_csv() reads y_list values from an external CSV source and simultaneously generates 100 random x_list points.

A neighbours function capable of finding nearby Point objects (neighbours) within the coordinate system.

A plot_xy function that uses matplotlib to produce a scatter plot visualizing Point objects.

Additional Features Implemented
Beyond the baseline requirements, additional interactivity has been added to improve usability:

A yes_no() helper function (adapted from a previous module) enables user driven decision making during the programs runtime.

The script prompts the user through each logical step, making it easier to interact with various program components without modifying the source code.


TODO: Add the ability for user to change the neighbours distance threshold


Author
Student: 2514766
Name: Michael Bender
Module: Data Structures and Algorithms
Date: March 2026
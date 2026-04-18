# This module defines a Cell class representing a cell in a grid with walls on each side.
# It provides methods to remove and place walls in specified directions.
# The walls are represented as a dictionary with 'N', 'E', 'S', 'W' as keys, initially all set to True.


class Cell:

    def  __init__(self, x, y):
        """
        Initialize a new instance of a Cell.

        Parameters:
        x (int): The x-coordinate of the cell in the grid.
        y (int): The y-coordinate of the cell in the grid.

        Attributes:
        walls (dict): A dictionary with keys 'N', 'E', 'S', 'W' representing the Walls on each side of the Cell.
        All walls are initially set to True.
        """
        self.x = x
        self.y = y
        self.walls = {'N': True, 'E': True, 'S': True, 'W': True}


    def removeWall(self, wall: str):
        """
        Removes a wall from the specified direction.

        Parameters:
        wall (str): The direction of the wall to remove. Must be one of 'N', 'E', 'S', 'W'.

        Returns:
        self: The instance of this Cell to allow for method chaining.
        
        Raises:
        ValueError: If the wall parameter is not one of 'N', 'E', 'S', 'W'.
        """
        if wall in self.walls:
            self.walls[wall] = False
            return self
        else:
            raise ValueError("Invalid wall. Please choose from 'N', 'E', 'S' or 'W'.")
        
    
    def placeWall(self, wall: str):
        """
        Places a wall in the specified direction.

        Parameters:
        wall (str): The direction of the wall to be placed. Must be one of 'N', 'E', 'S', 'W'.

        Returns:
        self: The instance of this Cell to allow for method chaining.
        
        Raises:
        ValueError: If the wall parameter is not one of 'N', 'E', 'S', 'W'.
        """
        if wall in self.walls:
            self.walls[wall] = True
            return self
        else:
            raise ValueError("Invalid wall. Please choose from 'N', 'E', 'S' or 'W'.")
        
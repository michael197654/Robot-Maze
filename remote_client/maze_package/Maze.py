# This module defines a Maze class which represents a maze using a grid of Cell objects.
# It includes methods for building the maze, updating it according to a MazeConfig, and displaying it.
# The maze structure is stored in a 2D list of Cell instances.


from .Cell import Cell
from .MazeConfig import MazeConfig

class Maze:

    """
    Initialize a new instance of a Maze.

    Parameters:
    height (int): Sets the number of Cells per column.
    width (int): Sets the number of Cells per row.
    starting_cell (int): Sets the Cell in which the Robot starts.

    Attributes:
    grid (list): A 2D-List of Cell instances, forming the maze.
    """
    def __init__(self, height: int, width: int, starting_cell: int=0, starting_direction: int=1, goal_cell: int=20):
            self.height = height
            self.width = width
            self.starting_cell = starting_cell
            self.starting_direction = starting_direction
            self.goal_cell = goal_cell
            self.grid = [[Cell(x,y) for y in range(self.width)] for x in range(self.height)]


    def buildMaze(self):
        """
        Sets all the walls according to the current physical maze, build by the maze group of students.
        """
        self.grid[0][0].removeWall('E')
        self.grid[0][1].removeWall('W').removeWall('E')
        self.grid[0][2].removeWall('W').removeWall('S')
        self.grid[0][3].removeWall('E').removeWall('S')
        self.grid[0][4].removeWall('W').removeWall('S')

        self.grid[1][0].removeWall('E').removeWall('S')
        self.grid[1][1].removeWall('W')
        self.grid[1][2].removeWall('N').removeWall('S')
        self.grid[1][3].removeWall('N').removeWall('S')
        self.grid[1][4].removeWall('N')

        self.grid[2][0].removeWall('N').removeWall('E')
        self.grid[2][1].removeWall('W').removeWall('E')
        self.grid[2][2].removeWall('N').removeWall('E').removeWall('W')
        self.grid[2][3].removeWall('E').removeWall('W').removeWall('N')
        self.grid[2][4].removeWall('W').removeWall('S')

        self.grid[3][0].removeWall('S').removeWall('E')
        self.grid[3][1].removeWall('E').removeWall('W')
        self.grid[3][2].removeWall('E').removeWall('W')
        self.grid[3][3].removeWall('E').removeWall('W').removeWall('S')
        self.grid[3][4].removeWall('W').removeWall('N').removeWall('S')

        self.grid[4][0].removeWall('S').removeWall('N')
        self.grid[4][1].removeWall('E')
        self.grid[4][2].removeWall('E').removeWall('W')
        self.grid[4][3].removeWall('W').removeWall('N')
        self.grid[4][4].removeWall('N')


    def update_according_to_config(self, config: MazeConfig):
        """
        Updates the maze according to the positions of the motors, defined in MazeConfig. A new config leads to walls being rotated.
        """
        if config.motor1 == 0:
            self.grid[0][0].walls.update({'E': False, 'N': True, 'W': True, 'S': True})
            self.grid[0][1].walls.update({'E': False, 'N': True, 'W': False, 'S': True})
            self.grid[1][0].walls.update({'E': False, 'N': True, 'W': True, 'S': False})
            self.grid[1][1].walls.update({'E': True, 'N': True, 'W': False, 'S': True})
        elif config.motor1 == 1:
            self.grid[0][0].walls.update({'E': True, 'N': True, 'W': True, 'S': False})
            self.grid[0][1].walls.update({'E': False, 'N': True, 'W': True, 'S': False})
            self.grid[1][0].walls.update({'E': True, 'N': False, 'W': True, 'S': False})
            self.grid[1][1].walls.update({'E': True, 'N': False, 'W': True, 'S': True})

        if config.motor2 == 0:
            self.grid[2][3].walls.update({'E': False, 'N': False, 'W': False, 'S': True})
            self.grid[2][4].walls.update({'E': True, 'N': True, 'W': False, 'S': False})
            self.grid[3][3].walls.update({'E': False, 'N': True, 'W': False, 'S': False})
            self.grid[3][4].walls.update({'E': True, 'N': False, 'W': False, 'S': False})
        elif config.motor2 == 1:
            self.grid[2][3].walls.update({'E': False, 'N': False, 'W': False, 'S': False})
            self.grid[2][4].walls.update({'E': True, 'N': True, 'W': False, 'S': False})
            self.grid[3][3].walls.update({'E': True, 'N': False, 'W': False, 'S': False})
            self.grid[3][4].walls.update({'E': True, 'N': False, 'W': True, 'S': False})

        if config.motor3 == 0:
            self.grid[4][0].walls.update({'E': True, 'N': False, 'W': True, 'S': False})
            self.grid[4][1].walls.update({'E': False, 'N': True, 'W': True, 'S': True})
        elif config.motor3 == 1:
            self.grid[4][0].walls.update({'E': True, 'N': False, 'W': True, 'S': True})
            self.grid[4][1].walls.update({'E': False, 'N': True, 'W': True, 'S': False})


    def update_positions(self, starting_cell, starting_direction, goal_cell):
        self.starting_cell = starting_cell
        self.starting_direction = starting_direction
        self.goal_cell = goal_cell


    def displayMazeConsole(self):
        """
        Print the Maze to the console.
        """
        for i in range(len(self.grid)):
            westeast = ""
            northsouth = ""
            southestWalls = ""
            if self.grid[i][0].walls['W']:
                westeast += "|"
            elif not self.grid[i][0].walls['W']:
                westeast += " "
            for j in range(len(self.grid[i])):
                try:
                    if not self.grid[i][j].walls['E'] and not self.grid[i][j+1].walls['W']:
                            westeast += "    "
                    elif j != len(self.grid[i])-1:
                            westeast += "   |"
                    if self.grid[i][j].walls['E'] and j == len(self.grid[i])-1:
                        westeast += "   |"
                except IndexError:
                    pass

                northsouth += "+"
                if self.grid[i][j].walls['N'] and i == 0:
                    northsouth += "---"
                elif not self.grid[i][j].walls['N'] and i == 0:
                    northsouth += "   "

                if not self.grid[i][j].walls['N'] and not self.grid[i-1][j].walls['S'] and i != 0:
                    northsouth += "   "
                elif i != 0:
                    northsouth += "---"

                if self.grid[i][j].walls['S'] and i == len(self.grid)-1:
                    southestWalls += "+---"
                elif not self.grid[i][j].walls['S'] and i == len(self.grid)-1:
                    southestWalls += "+   "

            print(northsouth + "+")
            print(westeast)
            if(i == len(self.grid)-1):
                print(southestWalls + "+")

    def displayEachCell(self):
        """
        Print the Maze with all its Cells to the console. Can be used for debugging, since every wall is visable.
        """
        for row in self.grid:
            northString = ""
            eastwestString = ""
            southString = ""

            for cell in row:
                if(cell.walls['N']):
                    northString += "+---+"
                else:
                    northString += "     "

                if(cell.walls['W']):
                    eastwestString += "|   "
                else:
                    eastwestString += "    "

                if(cell.walls['E']):
                    eastwestString += "|"
                else:
                    eastwestString += " "

                if(cell.walls['S']):
                    southString += "+---+"
                else:
                    southString += "     "

            print(northString)
            print(eastwestString)
            print(southString)

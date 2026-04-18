# This module defines a Graph class that converts a Maze object into its graph representation.
# It includes methods for creating vertices and edges based on the maze structure.
# The graph can be serialized into a JSON file for further use.


from .Maze import Maze
import json, os

class Graph:

    def __init__(self, maze: Maze):
        """
        Initialize a new instance of a Graph object. It takes a object of type Maze and turns it into its corresponding Graph.

        Parameters:
        vertices (list): A list of vertices numbered from 0 to n-1, where n is the number of cells.
        edges (list): A list of touples, which represent the edges between vertices.
        """
        self.vertices = self.__updateVertices(maze)
        self.edges = []
        self.update_positions(maze)
        self.updateEdges(maze)


    def __updateVertices(self, maze: Maze) -> list:
        """
        Create a list of vertices numbered from 0 to n-1, where n is the number of cells of the correspoding Maze.

        Parameters:
        maze (Maze): A Maze object.

        Returns: List of vertices.
        """
        return [i for i in range(maze.height * maze.width)]


    def update_positions(self, maze : Maze):
        self.starting_cell = maze.starting_cell
        self.starting_direction = maze.starting_direction
        self.goal_cell = maze.goal_cell


    def updateEdges(self, maze: Maze) -> list:
        """
        Create a list of Tuples representing the edges between vertices or updates the existing list.
        Every two Cells that are not connected by a wall, will be represented as an edge in the Graph.

        Parameters:
        maze (Maze): A Maze object.

        Returns: List of edges.
        """
        edges = []
        counter = 0
        
        for i in range(len(maze.grid)):
            for j in range(len(maze.grid[i])):
                try:
                    if maze.grid[i][j].walls['E'] == False and maze.grid[i][j+1].walls['W'] == False:
                        edges.append((counter,counter+1))
                except IndexError:
                    pass

                try:
                    if maze.grid[i][j].walls['S'] == False and maze.grid[i+1][j].walls['N'] == False:
                        edges.append((counter, counter + len(maze.grid)))
                except IndexError:
                    pass

                counter += 1
        self.edges = edges
        return edges


    def serializeGraph(self):
        """
        Serialize the Graph into a JSON file. The output file contains an array of vertices and an array of edges,
        where each edge is represented as an array with 2 elements. Working directory should be the repository root.

        Output:
        graph.json: Outputs a JSON file containing the data.
        """
        #checks whether directory exists, and creates it if not
        directory = 'remote_client/data'
        if not os.path.exists(directory):
            os.makedirs(directory)

        data = {"vertices": self.vertices, "edges": self.edges, "starting_cell": self.starting_cell, "starting_direction": self.starting_direction, "goal_cell": self.goal_cell}
        with open(f'{directory}/graph.json', 'w') as file:
            json.dump(data, file, indent=None)


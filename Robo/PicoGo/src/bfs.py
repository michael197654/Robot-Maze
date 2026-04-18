"""
This module contains functions to calculate the shortest path through the given maze structur.
The used algorithm is the breadth-first search (BFS).

"""

from src.queue import Queue
#from config import var

def bfs_shortest_path(maze):    
    """
    Breadth-first search algorithm returns the shortest path.
    
    Args:
        maze (dict): Maze structure received from the remote client.
                     Structure example:
                     maze = {
                         "vertices": [int, int, ...],
                         "edges":[[int, int],[int, int],...],
                         "starting_cell": int, 
                         "starting_direction": int, 
                         "goal_cell": int
                     }
    
    Returns:
        path (list): If a path from starting_cell to goal_cell is found, returns a list of vertices to pass.
                     If no path is found, returns None.
    """
    
    graph = adjacency_list(maze['edges'])
    queue = Queue()
    queue.enqueue([maze['starting_cell']])
    visited = set()

    while not queue.is_empty():
        path = queue.dequeue()
        node = path[-1]

        if node == maze['goal_cell']:
            #var.PATH = path
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                new_path = list(path)
                new_path.append(neighbor)
                queue.enqueue(new_path)

    #var.PATH = []
    return None

def adjacency_list (edges):
    """
    Converts the list of edges from the maze JSON into an adjacency list format.
    
    Args:
        edges (list): List of vertex pairs representing edges between vertices.
        
    Returns:
        adj_list (dict): An adjacency list where keys are vertices and values are lists of immediate neighbors.
                         Example:
                         adj_list = {int: [int, ...], ...}
    """
    adj_list = {}
    
    for edge in edges:
        u, v = edge
        if u not in adj_list:
            adj_list[u] = []
        if v not in adj_list:
            adj_list[v] = []
        adj_list[u].append(v)
        adj_list[v].append(u)
        
    return adj_list


# Example usage:
# maze = {
    # "vertices": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24], 
    # "edges": [[0, 1], [1, 2], [2, 7], [3, 4], [3, 8], [4, 9], [5, 6], [5, 10], [7, 12], [8, 13], [10, 11], [11, 12], [12, 13], [13, 14], [14, 19], [15, 16], [15, 20], [16, 17], [17, 18], [18, 19], [19, 24], [21, 22], [22, 23], [23, 24]], 
    # "starting_cell": 0, 
    # "starting_direction": 0, 
    # "goal_cell": 20
# }

# path = bfs_shortest_path(maze)
# print(f"Der kürzeste Pfad von {maze["starting_cell"]} nach {maze["goal_cell"]} ist: {path}")

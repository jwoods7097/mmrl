from .common import BaseGraphAlgorithm
from src.globals import MAZE_SIZE
from src.maze import EditableMaze
from src.utils import Direction, direction_to_point, direction_between_points, direction_to_action, distance
import numpy as np
import math
from collections import deque

class AStar(BaseGraphAlgorithm):

    def __init__(self):
        self.maze = EditableMaze()
        
    def h(self, y, x):
        return distance(y, x, 7.5, 7.5)

    def predict(self, state):
        # Decode state
        cell = 0
        for i, w in enumerate(state['walls']):
            cell += w * 2 ** i
        y, x = state['position']
        self.maze[y, x] = cell

        # Define A* objects
        open_set = [(y, x)]
        close_set = []
        prev = {}
        g = {(y, x): 0}
        f = {(y, x): self.h(y, x)}
        
        # Loop while there are still nodes to be explored
        while open_set:
            cur = min(open_set, key=lambda n: f[n])
            
            # If we've reached the goal, construct the path
            if cur[0] in [7, 8] and cur[1] in [7, 8]:
                path = []
                while cur != (y, x):
                    path.insert(0, cur)
                    cur = prev[cur]
                break
            
            open_set.remove(cur)
            close_set.append(cur)
                    
            # Loop through neighboring nodes
            for d in Direction:
                if not self.maze.wall_exists(*cur, d):
                    neighbor = direction_to_point(*cur, d)
                    if neighbor not in close_set and (test_g := g[cur] + 1) < g.get(neighbor, float('inf')):
                        prev[neighbor] = cur
                        g[neighbor] = test_g
                        # f = g + h
                        f[neighbor] = test_g + self.h(*neighbor)
                        if neighbor not in open_set:
                            open_set.append(neighbor)
        
        # We should always be able to find a path              
        if path is None:
            raise RuntimeError(f'Could not find a path to goal from ({x}, {y})')
        
        assert distance(y, x, *path[0]) == 1
        # print(path)
        
        return direction_to_action(direction_between_points(y, x, *path[0]))         
        
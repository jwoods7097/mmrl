from .common import BaseGraphAlgorithm
from src.globals import MAZE_SIZE
from src.maze import EditableMaze
from src.utils import Direction
import numpy as np
import math
from collections import deque

class FloodFill(BaseGraphAlgorithm):

    def __init__(self):
        self.maze = EditableMaze()
        self.queue = deque()
        # Initialize flood fill grid
        self.flood_grid = np.zeros((MAZE_SIZE, MAZE_SIZE), dtype=np.int8)
        for y in range(MAZE_SIZE):
            for x in range(MAZE_SIZE):
                self.flood_grid[y, x] = math.floor(abs(7.5 - x)) + math.floor(abs(7.5 - y))

    def print_state(self):
        output = np.full((2 * MAZE_SIZE + 1, 4 * MAZE_SIZE + 1), ' ', dtype='<U1')

        for y in range(MAZE_SIZE):
            for x in range(MAZE_SIZE):
                output[2 * y, 4 * x] = '+'
                output[2 * y, 4 * x + 4] = '+'
                output[2 * y + 2, 4 * x] = '+'
                output[2 * y + 2, 4 * x + 4] = '+'
                if self.maze.wall_exists(x, y, Direction.NORTH):
                    output[2 * y, 4 * x + 1] = '-'
                    output[2 * y, 4 * x + 2] = '-'
                    output[2 * y, 4 * x + 3] = '-'
                if self.maze.wall_exists(x, y, Direction.EAST):
                    output[2 * y + 1, 4 * x + 4] = '|'
                if self.maze.wall_exists(x, y, Direction.SOUTH):
                    output[2 * y + 2, 4 * x + 1] = '-'
                    output[2 * y + 2, 4 * x + 2] = '-'
                    output[2 * y + 2, 4 * x + 3] = '-'
                if self.maze.wall_exists(x, y, Direction.WEST):
                    output[2 * y + 1, 4 * x] = '|'

                num = format(self.flood_grid[y, x], '>3')
                for i, c in enumerate(num):
                    output[2 * y + 1, 4 * x + i + 1] = c

        print('\n'.join([''.join(row) for row in output]))
    
    def predict(self, state):
        # Update seen maze with newest observation
        cell = 0
        for i, x in enumerate(state['walls']):
            cell += x * 2 ** i
        self.maze[*state['position']] = cell
        self.queue.append(state['position'])

        self.print_state()

        # Update flood fill grid
        while len(self.queue) > 0:
            y, x = self.queue.popleft()
            
            # Calculate minimum accessbile neighbor
            min_neighbor = np.iinfo(self.flood_grid.dtype).max
            accessible_neighbors = []
            if not self.maze.wall_exists(x, y, Direction.NORTH):
                min_neighbor = min(min_neighbor, self.flood_grid[y-1, x])
                accessible_neighbors.append((y-1, x))
            if not self.maze.wall_exists(x, y, Direction.EAST):
                min_neighbor = min(min_neighbor, self.flood_grid[y, x+1])
                accessible_neighbors.append((y, x+1))
            if not self.maze.wall_exists(x, y, Direction.SOUTH):
                min_neighbor = min(min_neighbor, self.flood_grid[y+1, x])
                accessible_neighbors.append((y+1, x))
            if not self.maze.wall_exists(x, y, Direction.WEST):
                min_neighbor = min(min_neighbor, self.flood_grid[y, x-1])
                accessible_neighbors.append((y, x-1))
            
            if self.flood_grid[y, x] != min_neighbor + 1:
                self.flood_grid[y, x] = min_neighbor + 1
                self.queue.extend(accessible_neighbors)

        # Get predicted action
        y, x = state['position']   
        min_neighbor = np.iinfo(self.flood_grid.dtype).max
        if not self.maze.wall_exists(x, y, Direction.NORTH):
            if self.flood_grid[y-1, x] < min_neighbor:
                min_neighbor = self.flood_grid[y-1, x]
                action = 0
        if not self.maze.wall_exists(x, y, Direction.EAST):
            if self.flood_grid[y, x+1] < min_neighbor:
                min_neighbor = self.flood_grid[y, x+1]
                action = 1
        if not self.maze.wall_exists(x, y, Direction.SOUTH):
            if self.flood_grid[y+1, x] < min_neighbor:
                min_neighbor = self.flood_grid[y+1, x]
                action = 2
        if not self.maze.wall_exists(x, y, Direction.WEST):
            if self.flood_grid[y, x-1] < min_neighbor:
                min_neighbor = self.flood_grid[y, x-1]
                action = 3

        return action
    
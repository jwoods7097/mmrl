from utils import Direction
import numpy as np
from glob import glob
import random
from globals import MAZE_SIZE
import os

class Maze():

    def __init__(self, file = ''):
        if not file:
            all_files = glob('micromouse_maze_tool/mazefiles/binary/*.maz')
            file = random.choice(all_files)

        _, self.name = os.path.split(file)
        self.maze = np.rot90(np.fromfile(file, dtype='uint8').reshape((MAZE_SIZE, MAZE_SIZE)))

    def __getitem__(self, index):
        return self.maze[index]
    
    def __str__(self):
        output = np.full((2 * MAZE_SIZE + 1, 4 * MAZE_SIZE + 1), ' ', dtype='<U1')

        for i in range(MAZE_SIZE):
            for j in range(MAZE_SIZE):
                output[2 * i, 4 * j] = '+'
                output[2 * i, 4 * j + 4] = '+'
                output[2 * i + 2, 4 * j] = '+'
                output[2 * i + 2, 4 * j + 4] = '+'
                if self.wall_exists(j, i, Direction.NORTH):
                    output[2 * i, 4 * j + 1] = '-'
                    output[2 * i, 4 * j + 2] = '-'
                    output[2 * i, 4 * j + 3] = '-'
                if self.wall_exists(j, i, Direction.EAST):
                    output[2 * i + 1, 4 * j + 4] = '|'
                if self.wall_exists(j, i, Direction.SOUTH):
                    output[2 * i + 2, 4 * j + 1] = '-'
                    output[2 * i + 2, 4 * j + 2] = '-'
                    output[2 * i + 2, 4 * j + 3] = '-'
                if self.wall_exists(j, i, Direction.WEST):
                    output[2 * i + 1, 4 * j] = '|'

        return f"{self.name}\n{'\n'.join([''.join(row) for row in output])}"
    
    def __repr__(self):
        return self.__str__()

    def wall_exists(self, x, y, dir):
        return (self.maze[y, x] & dir.value) > 0

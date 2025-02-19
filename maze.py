from utils import Direction
import numpy as np
from glob import glob
import random
from globals import MAZE_SIZE

class Maze():

    def __init__(self, file = ""):
        if not file:
            all_files = glob("micromouse_maze_tool/mazefiles/binary/*.maz")
            file = random.choice(all_files)

        self.maze = np.rot90(np.fromfile(file, dtype="uint8").reshape((MAZE_SIZE, MAZE_SIZE)))

    def __getitem__(self, index):
        y, x = index
        if y < 0 or y > MAZE_SIZE or x < 0 or x > MAZE_SIZE:
            raise IndexError("Index out of range")
        return self.maze[y, x]
    
    def wall_exists(self, x, y, dir):
        return (self.maze[y, x] & dir.value) > 0

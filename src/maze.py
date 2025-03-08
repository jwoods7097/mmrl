from .utils import Direction
import numpy as np
from .globals import MAZE_SIZE
import os

class Maze():

    def __init__(self, file=None):
        if file is None:
            file = 'micromouse_maze_tool/mazefiles/binary/empty.maz'

        _, self.name = os.path.split(file)
        self._maze = np.rot90(np.fromfile(file, dtype=np.uint8).reshape((MAZE_SIZE, MAZE_SIZE)))

    def __getitem__(self, index):
        return self._maze[index]
    
    def __str__(self):
        output = np.full((2 * MAZE_SIZE + 1, 4 * MAZE_SIZE + 1), ' ', dtype='<U1')

        for y in range(MAZE_SIZE):
            for x in range(MAZE_SIZE):
                output[2 * y, 4 * x] = '+'
                output[2 * y, 4 * x + 4] = '+'
                output[2 * y + 2, 4 * x] = '+'
                output[2 * y + 2, 4 * x + 4] = '+'
                if self.wall_exists(x, y, Direction.NORTH):
                    output[2 * y, 4 * x + 1] = '-'
                    output[2 * y, 4 * x + 2] = '-'
                    output[2 * y, 4 * x + 3] = '-'
                if self.wall_exists(x, y, Direction.EAST):
                    output[2 * y + 1, 4 * x + 4] = '|'
                if self.wall_exists(x, y, Direction.SOUTH):
                    output[2 * y + 2, 4 * x + 1] = '-'
                    output[2 * y + 2, 4 * x + 2] = '-'
                    output[2 * y + 2, 4 * x + 3] = '-'
                if self.wall_exists(x, y, Direction.WEST):
                    output[2 * y + 1, 4 * x] = '|'

        return f'{self.name}\n{'\n'.join([''.join(row) for row in output])}'
    
    def __repr__(self):
        return self.__str__()

    def wall_exists(self, x, y, dir):
        return (self._maze[int(y), int(x)] & dir.value) > 0
    
class EditableMaze(Maze):
    
    def __setitem__(self, index, value):
        self._maze[index] = value

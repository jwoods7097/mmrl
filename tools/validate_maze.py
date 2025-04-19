from ..src.maze import Maze
from ..src.globals import *
from ..src.utils import Direction

if __name__ == '__main__':
    
    maze = Maze('micromouse_maze_tool/mazefiles/binary/1stworld.maz')

    for y in range(MAZE_SIZE):
        for x in range(MAZE_SIZE):
            if y > 0 and maze.wall_exists(y, x, Direction.NORTH):
                assert maze.wall_exists(y-1, x, Direction.SOUTH)
            if x < MAZE_SIZE - 1 and maze.wall_exists(y, x, Direction.EAST):
                assert maze.wall_exists(y, x+1, Direction.WEST)
            if y < MAZE_SIZE - 1 and maze.wall_exists(y, x, Direction.SOUTH):
                assert maze.wall_exists(y+1, x, Direction.NORTH)
            if x > 0 and maze.wall_exists(y, x, Direction.WEST):
                assert maze.wall_exists(y, x-1, Direction.EAST)

    print('Maze is valid')

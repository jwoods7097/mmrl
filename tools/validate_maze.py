from src.maze import Maze
from src.globals import *
from src.utils import Direction

if __name__ == '__main__':
    
    maze = Maze('micromouse_maze_tool/mazefiles/binary/1stworld.maz')

    for y in range(MAZE_SIZE):
        for x in range(MAZE_SIZE):
            if y > 0 and maze.wall_exists(x, y, Direction.NORTH):
                assert maze.wall_exists(x, y-1, Direction.SOUTH)
            if x < MAZE_SIZE - 1 and maze.wall_exists(x, y, Direction.EAST):
                assert maze.wall_exists(x+1, y, Direction.WEST)
            if y < MAZE_SIZE - 1 and maze.wall_exists(x, y, Direction.SOUTH):
                assert maze.wall_exists(x, y+1, Direction.NORTH)
            if x > 0 and maze.wall_exists(x, y, Direction.WEST):
                assert maze.wall_exists(x-1, y, Direction.EAST)

    print('Maze is valid')

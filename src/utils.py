from enum import Flag
from .globals import CELL_PIXEL_SIZE

class Direction(Flag):
    NORTH = 0x01
    EAST = 0x02
    SOUTH = 0x04
    WEST = 0x08

# Use as *args for pygame circles to draw them from top left corner like rectangles instead of from the center
def circle(x, y, r):
    return (CELL_PIXEL_SIZE*(x+0.5), CELL_PIXEL_SIZE*(y+0.5)), r

def direction_to_point(x, y, direction):
    if direction == Direction.NORTH:
        return (y-1, x)
    elif direction == Direction.EAST:
        return (y, x+1)
    elif direction == Direction.SOUTH:
        return (y+1, x)
    elif direction == Direction.WEST:
        return (y, x-1)

def direction_between_points(x1, y1, x2, y2):
        if x2 - x1 == 1 and y2 - y1 == 0:
            return Direction.EAST
        elif x2 - x1 == -1 and y2 - y1 == 0:
            return Direction.WEST
        elif x2 - x1 == 0 and y2 - y1 == 1:
            return Direction.SOUTH
        elif x2 - x1 == 0 and y2 - y1 == -1:
            return Direction.NORTH
        else:
            raise ValueError('Invalid set of points')
        
def direction_to_action(direction):
    if direction == Direction.NORTH:
        return 0
    elif direction == Direction.EAST:
        return 1
    elif direction == Direction.SOUTH:
        return 2
    elif direction == Direction.WEST:
        return 3
    
def direction_opposite(direction):
    if direction == Direction.NORTH:
        return Direction.SOUTH
    elif direction == Direction.EAST:
        return Direction.WEST
    elif direction == Direction.SOUTH:
        return Direction.NORTH
    elif direction == Direction.WEST:
        return Direction.EAST
    
def distance(x1, y1, x2, y2):
    return abs(x2 - x1) + abs(y2 - y1)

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

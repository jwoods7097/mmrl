from src.maze import Maze
import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = 'hide'
import pygame
from src.globals import *
from src.utils import Direction
import src.events as events

if __name__ == '__main__':
    
    maze = Maze('micromouse_maze_tool/mazefiles/binary/1stworld.maz')
    
    pygame.init()
    screen = pygame.display.set_mode((MAZE_SIZE*CELL_PIXEL_SIZE+1, MAZE_SIZE*CELL_PIXEL_SIZE+1))
    pygame.display.set_caption('MicroMouse Simulator')
    clock = pygame.time.Clock()
    running = True

    events.invoke(events.UPDATE)

    while running:
        queue = pygame.event.get()
        for event in queue:
            if event.type == pygame.QUIT:
                running = False

            if event.type == events.UPDATE:

                screen.fill('white')

                for y in range(MAZE_SIZE):
                    for x in range(MAZE_SIZE):
                        if maze.wall_exists(x, y, Direction.NORTH):
                            pygame.draw.line(screen, 'black', (x*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE), ((x+1)*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE))
                        if maze.wall_exists(x, y, Direction.EAST):
                            pygame.draw.line(screen, 'black', ((x+1)*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE), ((x+1)*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE))
                        if maze.wall_exists(x, y, Direction.SOUTH):
                            pygame.draw.line(screen, 'black', (x*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE), ((x+1)*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE))
                        if maze.wall_exists(x, y, Direction.WEST):
                            pygame.draw.line(screen, 'black', (x*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE), (x*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE))

                pygame.display.update()

        clock.tick(FPS)

    pygame.display.quit()
    pygame.quit()
    exit()

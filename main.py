from maze import Maze
import pygame
from globals import *
from utils import Direction
import events

if __name__ == "__main__":
    
    maze = Maze("micromouse_maze_tool/mazefiles/binary/1stworld.maz")
    
    pygame.init()
    screen = pygame.display.set_mode((MAZE_SIZE*TILE_PIXEL_SIZE + 1, MAZE_SIZE*TILE_PIXEL_SIZE + 1))
    pygame.display.set_caption("MicroMouse Simulator")
    clock = pygame.time.Clock()
    running = True

    events.invoke(events.LEVEL_UPDATE)

    while running:
        queue = pygame.event.get()
        for event in queue:
            if event.type == pygame.QUIT:
                running = False

            if event.type == events.LEVEL_UPDATE:

                screen.fill("white")

                for y, row in enumerate(maze.maze):
                    for x in range(len(row)):
                        if maze.wall_exists(x, y, Direction.NORTH):
                            pygame.draw.line(screen, "black", (x*TILE_PIXEL_SIZE, y*TILE_PIXEL_SIZE), ((x+1)*TILE_PIXEL_SIZE, y*TILE_PIXEL_SIZE))
                        if maze.wall_exists(x, y, Direction.EAST):
                            pygame.draw.line(screen, "black", ((x+1)*TILE_PIXEL_SIZE, y*TILE_PIXEL_SIZE), ((x+1)*TILE_PIXEL_SIZE, (y+1)*TILE_PIXEL_SIZE))
                        if maze.wall_exists(x, y, Direction.SOUTH):
                            pygame.draw.line(screen, "black", (x*TILE_PIXEL_SIZE, (y+1)*TILE_PIXEL_SIZE), ((x+1)*TILE_PIXEL_SIZE, (y+1)*TILE_PIXEL_SIZE))
                        if maze.wall_exists(x, y, Direction.WEST):
                            pygame.draw.line(screen, "black", (x*TILE_PIXEL_SIZE, y*TILE_PIXEL_SIZE), (x*TILE_PIXEL_SIZE, (y+1)*TILE_PIXEL_SIZE))

                pygame.display.update()

        clock.tick(FPS)

    pygame.display.quit()
    pygame.quit()
    exit()

import numpy as np
import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = 'hide'
import pygame
import math
import gymnasium as gym
from gymnasium import spaces
import shapely
from shapely import Point
from .globals import *
from .utils import Direction, circle, distance
from .maze import Maze

class MicroMouseEnv(gym.Env):
    metadata = {'render_modes': ['human'], 'render_fps': FPS}

    def __init__(self, render_mode=None, file=None, alpha=10): 
        # Robot knows its current position and can see the walls in each direction
        # TODO: Try adding goal state(s) to observation
        self.observation_space = spaces.Dict({
            'position': spaces.Box(np.array([0, 0]), np.array([MAZE_SIZE, MAZE_SIZE]), dtype=np.int8),
            'walls':  spaces.MultiBinary(len(Direction)),
            'goals': spaces.Box(0, MAZE_SIZE - 1, shape=(4,2), dtype=np.int8)
        })
        # self.observation_space = spaces.Box(0, MAZE_SIZE - 1, shape=(6,), dtype=np.int8)

        # The 4 actions are: up, right, down, left
        self.action_space = spaces.Discrete(4)

        assert render_mode is None or render_mode in self.metadata['render_modes'], f'Got invalid render mode {render_mode}'
        self.render_mode = render_mode

        self.maze = Maze(file)
        self.goal = shapely.box(7, 7, 8, 8)
        self.alpha = alpha

        # Pygame objects
        self.window = None
        self.clock = None

    def _get_obs(self):
        return {
            'position': np.array([self.robot.y, self.robot.x], dtype=np.int8),
            'walls': np.array([int(self.maze.wall_exists(self.robot.y, self.robot.x, d)) for d in Direction], dtype=np.int8),
            'goals': np.array([[7, 7], [7, 8], [8, 7], [8, 8]], dtype=np.int8)
        }
        # return np.array([self.robot.y, self.robot.x, *[int(self.maze.wall_exists(self.robot.y, self.robot.x, d)) for d in Direction]], dtype=np.int8)

    def _get_info(self):
        return {
            'step': self.episode_step,
            'score': self.score
        }

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)

        self.robot = Point(0, 15)

        self.episode_step = 0
        self.score = 0
        self.visited = {}

        observation = self._get_obs()
        info = self._get_info()

        if self.render_mode == 'human':
            self._render_frame()

        return observation, info
    
    def step(self, action):
        self.episode_step += 1

        # Process robot action
        direction = list(Direction)[action]
        if self.maze.wall_exists(self.robot.y, self.robot.x, direction):
            # Punish robot for running into wall
            reward = -100
        else:
            if (self.robot, direction) not in self.visited:
                self.visited[(self.robot, direction)] = 1    
            else:
                self.visited[(self.robot, direction)] += 1
                
            reward = -5 + self.alpha / math.sqrt(self.visited[(self.robot, direction)])
               
            # Move robot 
            if direction == Direction.NORTH:
                self.robot = Point(self.robot.x,self.robot.y-1)
            elif direction == Direction.EAST:
                self.robot = Point(self.robot.x+1,self.robot.y)
            elif direction == Direction.SOUTH:
                self.robot = Point(self.robot.x,self.robot.y+1)
            elif direction == Direction.WEST:
                self.robot = Point(self.robot.x-1,self.robot.y)

        # Check if robot has reached the goal
        if self.goal.intersects(self.robot):
            reward = 1_000_000
            terminated = True
        else:
            terminated = False

        self.score += reward

        observation = self._get_obs()
        info = self._get_info()
        truncated = self.episode_step >= MAX_EPISODE_STEPS

        if self.render_mode == 'human':
            self._render_frame()

        return observation, reward, terminated, truncated, info

    def render(self):
        if self.render_mode == 'human':
            return self._render_frame()
    
    def _render_frame(self):
        if self.window is None and self.render_mode == 'human':
            pygame.init()
            pygame.display.set_caption('MicroMouse Simulator')
            self.window = pygame.display.set_mode((MAZE_SIZE*CELL_PIXEL_SIZE+1, MAZE_SIZE*CELL_PIXEL_SIZE+1))
        if self.clock is None and self.render_mode == 'human':
            self.clock = pygame.time.Clock()

        self.window.fill('white')

        # Draw maze
        for y in range(MAZE_SIZE):
            for x in range(MAZE_SIZE):
                if self.maze.wall_exists(y, x, Direction.NORTH):
                    pygame.draw.line(self.window, 'black', (x*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE), ((x+1)*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE))
                if self.maze.wall_exists(y, x, Direction.EAST):
                    pygame.draw.line(self.window, 'black', ((x+1)*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE), ((x+1)*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE))
                if self.maze.wall_exists(y, x, Direction.SOUTH):
                    pygame.draw.line(self.window, 'black', (x*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE), ((x+1)*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE))
                if self.maze.wall_exists(y, x, Direction.WEST):
                    pygame.draw.line(self.window, 'black', (x*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE), (x*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE))

        # Draw robot
        pygame.draw.circle(self.window, 'red', *circle(self.robot.y, self.robot.x, CELL_PIXEL_SIZE/4))
        
        pygame.event.pump()
        pygame.display.update()
        self.clock.tick(self.metadata['render_fps'])

    def close(self):
        if self.window is not None:
            pygame.display.quit()
            pygame.quit()
        exit()

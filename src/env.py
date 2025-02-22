import numpy as np
import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = 'hide'
import pygame
import gymnasium as gym
from gymnasium import spaces
from .globals import *
from .utils import Direction, circle
from .maze import Maze

class MicroMouseEnv(gym.Env):
    metadata = {'render_modes': ['human'], 'render_fps': FPS}

    def __init__(self, render_mode=None, file=None): 
        # Robot knows its current position and can see the walls in each direction
        self.observation_space = spaces.Dict({
            'position': spaces.Box(np.array([0, 0]), np.array([MAZE_SIZE, MAZE_SIZE]), dtype=np.int8),
            'walls':  spaces.MultiBinary(len(Direction))
        })

        # The 4 actions are: up, right, down, left
        self.action_space = spaces.Discrete(4)

        assert render_mode is None or render_mode in self.metadata['render_modes']
        self.render_mode = render_mode

        self.file = file

        # Pygame objects
        self.window = None
        self.clock = None

    def _get_obs(self):
        return {
            'position': np.array([self.robot_x, self.robot_y], dtype=np.int8),
            'walls': np.array([int(self.maze.wall_exists(self.robot_x, self.robot_y, d)) for d in Direction], dtype=np.int8)
        }

    def _get_info(self):
        return {
            'step': self.episode_step,
            'score': self.score
        }

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)

        self.maze = Maze(self.file)
        self.robot_x = 0
        self.robot_y = 15

        self.episode_step = 0
        self.score = 0

        observation = self._get_obs()
        info = self._get_info()

        if self.render_mode == 'human':
            self._render_frame()

        return observation, info
    
    def step(self, action):
        self.episode_step += 1

        # Process robot action
        direction = list(Direction)[action]
        if self.maze.wall_exists(self.robot_x, self.robot_y, direction):
            # Punish robot for running into wall
            reward = -10
        else:
            # Move robot
            if direction == Direction.NORTH:
                self.robot_y -= 1
            elif direction == Direction.EAST:
                self.robot_x += 1
            elif direction == Direction.SOUTH:
                self.robot_y += 1
            elif direction == Direction.WEST:
                self.robot_x -= 1
            # Incentivize reaching the goal faster
            reward = -1

        # Check if robot has reached the goal
        if self.robot_x in [7, 8] and self.robot_y in [7, 8]:
            reward = 1_000_000
            terminated = True
        else:
            terminated = False

        self.score += reward

        observation = self._get_obs()
        info = self._get_info()

        if self.render_mode == 'human':
            self._render_frame()

        return observation, reward, terminated, False, info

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
                if self.maze.wall_exists(x, y, Direction.NORTH):
                    pygame.draw.line(self.window, 'black', (x*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE), ((x+1)*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE))
                if self.maze.wall_exists(x, y, Direction.EAST):
                    pygame.draw.line(self.window, 'black', ((x+1)*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE), ((x+1)*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE))
                if self.maze.wall_exists(x, y, Direction.SOUTH):
                    pygame.draw.line(self.window, 'black', (x*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE), ((x+1)*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE))
                if self.maze.wall_exists(x, y, Direction.WEST):
                    pygame.draw.line(self.window, 'black', (x*CELL_PIXEL_SIZE, y*CELL_PIXEL_SIZE), (x*CELL_PIXEL_SIZE, (y+1)*CELL_PIXEL_SIZE))

        # Draw robot
        pygame.draw.circle(self.window, 'red', *circle(self.robot_x, self.robot_y, CELL_PIXEL_SIZE/4))
        
        pygame.event.pump()
        pygame.display.update()
        self.clock.tick(self.metadata['render_fps'])

    def close(self):
        if self.window is not None:
            pygame.display.quit()
            pygame.quit()
        exit()

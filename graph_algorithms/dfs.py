from .common import BaseGraphAlgorithm
from src.globals import MAZE_SIZE
from src.maze import EditableMaze
from src.utils import Direction, direction_to_point, direction_to_action, direction_opposite
from collections import deque

class DFS(BaseGraphAlgorithm):

    def __init__(self):
        self.maze = EditableMaze()
        self.path = deque()
        self.visited = []

    def predict(self, state):
        # Decode state
        cell = 0
        for i, x in enumerate(state['walls']):
            cell += x * 2 ** i
        y, x = state['position']
        self.maze[y, x] = cell
        self.visited.append((y, x))

        # Search neighboring cells for a path forward
        action = None
        for d in Direction:
            if not self.maze.wall_exists(x, y, d) and direction_to_point(x, y, d) not in self.visited:
                action = direction_to_action(d)

        # No valid direction forward, need to backtrack
        if action is None:
            # Get opposite of last direction
            action = (self.path.pop() + 2) % 4
        # Valid direction forward found, append current action to path
        else:
            self.path.append(action)

        return action        

from .common import BaseGraphAlgorithm
from src.maze import EditableMaze
from src.utils import Direction, direction_to_point, direction_to_action, distance, direction_between_points
from collections import deque

class BFS(BaseGraphAlgorithm):
    
    def __init__(self):
        self.maze = EditableMaze()
        
    def predict(self, state):
        # Decode state
        cell = 0
        for i, x in enumerate(state['walls']):
            cell += x * 2 ** i
        y, x = state['position']
        self.maze[y, x] = cell
        
        # Define BFS objects
        queue = deque()
        visited = [(y, x)]
        queue.append((y, x))
        prev = {}
        path = None
        
        while queue:
            cur = queue.popleft()
            
            # If we've reached the goal, construct the path
            if cur[0] in [7, 8] and cur[1] in [7, 8]:
                path = []
                while cur != (y, x):
                    path.insert(0, cur)
                    cur = prev[cur]
                break
            
            # Loop through neighboring nodes
            for d in Direction:
                if not self.maze.wall_exists(*cur, d):
                    neighbor = direction_to_point(*cur, d)
                    if neighbor not in visited:
                        visited.append(neighbor)
                        prev[neighbor] = cur
                        queue.append(neighbor)
                        
        # We should always be able to find a path              
        if path is None:
            raise RuntimeError(f'Could not find a path to goal from ({x}, {y})')
        
        assert distance(y, x, *path[0]) == 1
        
        return direction_to_action(direction_between_points(y, x, *path[0]))

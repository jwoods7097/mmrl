import gymnasium as gym
from src.globals import MAX_EPISODE_STEPS
from graph_algorithms import FloodFill, DFS, AStar, BFS

if __name__ == '__main__':
    env = gym.make('MicroMouse-v0', file=r'micromouse_maze_tool\mazefiles\binary\1stworld.maz', render_mode='human')
    
    model = DFS()

    obs, info = env.reset()
    for i in range(MAX_EPISODE_STEPS):
        action = model.predict(obs)
        obs, reward, terminated, truncated, info = env.step(action)
        env.render()
        print(f'Step {info['step']}: {info['score']}')
        if terminated or truncated:
            break

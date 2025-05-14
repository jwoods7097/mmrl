import gymnasium as gym
from src.globals import MAX_EPISODE_STEPS
from graph_algorithms import FloodFill, DFS, AStar, BFS
from glob import glob
from tqdm import tqdm
import pandas as pd

if __name__ == '__main__':
    
    model_map = {
        'bfs': BFS,
        'dfs': DFS,
        'astar': AStar,
        'floodfill': FloodFill,
    }
    
    results = {
        k: [] for k in [f'{model}_{metric}' for model in model_map.keys() for metric in ['reward', 'steps']]
    }
    
    mazefiles = glob('mazefiles/*')
    for file in tqdm(mazefiles):
        env = gym.make('MicroMouse-v0', file=file, render_mode=None)

        for name, model_class in model_map.items():
            model = model_class()
            obs, info = env.reset()
            best_run = MAX_EPISODE_STEPS
            best_reward = 0
            
            for i in range(MAX_EPISODE_STEPS):
                action = model.predict(obs)
                obs, reward, terminated, truncated, info = env.step(action)
                env.render()
                if terminated:
                    best_run = min(best_run, info['step'])
                    best_reward = max(best_reward, info['score'])
                    obs, info = env.reset()
                    # Dirty reset of DFS state
                    if isinstance(model, DFS):
                        model.reset()
                        
            results[f'{name}_steps'].append(best_run)
            results[f'{name}_reward'].append(best_reward)
                
    results_df = pd.DataFrame(results)
    results_df.to_excel('results/graph_algorithm_results.xlsx')

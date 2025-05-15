import gymnasium as gym
from src.globals import MAX_EPISODE_STEPS
from stable_baselines3 import PPO

if __name__ == '__main__':
    env = gym.make('MicroMouse-v0', file=r'micromouse_maze_tool\mazefiles\binary\1stworld.maz', render_mode='human')
    
    model = PPO.load('saved_models/model_good.zip', env)

    vec_env = model.get_env()
    obs = vec_env.reset()
    for i in range(MAX_EPISODE_STEPS):
        action, _ = model.predict(obs)
        obs, rewards, dones, info = vec_env.step(action)
        print(f'Step {i+1}: {rewards}')
        vec_env.render('human')
        if dones:
            break

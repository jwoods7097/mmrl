import gymnasium as gym
import src # Needed to register the environment
from stable_baselines3 import A2C, DQN, PPO
from sb3_contrib import ARS
from stable_baselines3.common.env_util import make_vec_env

if __name__ == '__main__':
    env = make_vec_env('MicroMouse-v0', env_kwargs={'file': r'micromouse_maze_tool\mazefiles\binary\1stworld.maz', 'render_mode': None}, n_envs=4)

    model = ARS('MlpPolicy', env, verbose=1, tensorboard_log='./logs', seed=1)
    model.learn(total_timesteps=2_500_000)
    model.save('saved_models/model.zip')

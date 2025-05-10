import gymnasium as gym
import src # Needed to register the environment
from stable_baselines3 import A2C, DQN, PPO
from sb3_contrib import ARS
from stable_baselines3.common.env_util import make_vec_env
from rl.components import CombinedExtractorBatchNorm
import torch.nn as nn

if __name__ == '__main__':
    env = make_vec_env('MicroMouse-v0', env_kwargs={'file': r'micromouse_maze_tool\mazefiles\binary\1stworld.maz', 'render_mode': None}, n_envs=4)

    model = PPO('MultiInputPolicy', env, verbose=1, tensorboard_log='./logs', seed=1, policy_kwargs={'activation_fn': nn.ReLU, 'features_extractor_class': CombinedExtractorBatchNorm, 'net_arch': [dict(pi=[64, 64], vf=[64, 64])]})
    model.learn(total_timesteps=500_000)
    model.save('saved_models/model.zip')

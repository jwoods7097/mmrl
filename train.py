import gymnasium as gym
import src

if __name__ == '__main__':
    env = gym.make('MicroMouse-v0', render_mode='human')
    env.reset()

    terminated = False
    while not terminated:
        observation, reward, terminated, truncated, info = env.step(env.action_space.sample())
        print(f'{info['step']}: {info['score']}')

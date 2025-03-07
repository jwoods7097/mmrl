from gymnasium.envs.registration import register
from .env import MicroMouseEnv
from .globals import MAX_EPISODE_STEPS

register(
    id='MicroMouse-v0',
    entry_point=MicroMouseEnv,
    # 1 step = 1 second
    max_episode_steps=MAX_EPISODE_STEPS,
)
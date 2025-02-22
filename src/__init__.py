from gymnasium.envs.registration import register
from .env import MicroMouseEnv

register(
    id='MicroMouse-v0',
    entry_point=MicroMouseEnv,
)
import random_agent

JUMP_BUTTON = 0
RIGHT_BUTTON = 7


def make_env(game='SonicTheHedgehog-Genesis', state='GreenHillZone.Act1'):
    return random_agent.make_env(game=game, state=state)


def press_right_and_jump(action):
    action[JUMP_BUTTON] = 1
    action[RIGHT_BUTTON] = 1
    return action


def run(display_on_screen=True, num_steps=400, env=None, reward_log=None):
    if env is None:
        env = make_env()
    return random_agent.run(
        display_on_screen=display_on_screen,
        num_steps=num_steps,
        env=env,
        action_fn=press_right_and_jump,
        reward_log=reward_log,
    )

from retro_contest.local import make

from random_agent import run


def press_button(action):
    action[7] = 1
    return action


def main():
    env = make(game='SonicTheHedgehog-Genesis', state='LabyrinthZone.Act1')
    run(env=env, num_steps=None, action_fn=press_button)


if __name__ == '__main__':
    main()

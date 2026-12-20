from retro_contest.local import make

from random_agent import run


def main():
    env = make(game='SonicTheHedgehog-Genesis', state='LabyrinthZone.Act1')
    run(env=env, num_steps=None)


if __name__ == '__main__':
    main()

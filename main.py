import argparse

import heuristic_agent
import random_agent


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError('must be at least 1')
    return number


def parse_args(args=None):
    parser = argparse.ArgumentParser(
        description='Run an agent on a Retro game and state.'
    )
    parser.add_argument(
        '--agent',
        choices=['random', 'heuristic'],
        default='heuristic',
    )
    parser.add_argument('--game', default='SonicTheHedgehog-Genesis')
    parser.add_argument('--state', default='GreenHillZone.Act1')
    parser.add_argument('--steps', type=positive_int, default=1000)
    parser.add_argument('--no-display', action='store_true')
    parser.add_argument(
        '--log', help='write episode rewards to this CSV file'
    )
    return parser.parse_args(args)


def main(args=None):
    options = parse_args(args)
    if options.agent == 'heuristic':
        agent = heuristic_agent
    else:
        agent = random_agent

    env = agent.make_env(game=options.game, state=options.state)
    return agent.run(
        display_on_screen=not options.no_display,
        num_steps=options.steps,
        env=env,
        reward_log=options.log,
    )


if __name__ == '__main__':
    main()

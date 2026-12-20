import csv


def make_env(game='Airstriker-Genesis', state='Level1'):
    import retro
    return retro.make(game=game, state=state)


def reset_env(env):
    result = env.reset()
    if isinstance(result, tuple):
        return result[0]
    return result


def step_env(env, action):
    result = env.step(action)
    if len(result) == 5:
        observation, reward, terminated, truncated, info = result
        return observation, reward, terminated or truncated, info
    return result


class _RewardLogger:
    def __init__(self, path):
        self.episode = 1
        self.reward = 0.0
        self.steps = 0
        self.file = None
        self.writer = None
        if path:
            self.file = open(path, 'w', newline='', encoding='utf-8')
            self.writer = csv.writer(self.file)
            self.writer.writerow(['episode', 'reward', 'steps'])

    def add(self, reward):
        self.reward += reward
        self.steps += 1

    def log_episode(self):
        if self.writer is not None:
            self.writer.writerow([self.episode, self.reward, self.steps])
            self.file.flush()
        self.episode += 1
        self.reward = 0.0
        self.steps = 0

    def close(self):
        if self.file is not None:
            self.file.close()


def run(
    display_on_screen=True,
    num_steps=400,
    env=None,
    action_fn=None,
    reward_log=None,
):
    if env is None:
        env = make_env()

    logger = _RewardLogger(reward_log)
    try:
        _ = reset_env(env)
        steps = 0
        while num_steps is None or steps < num_steps:
            action = env.action_space.sample()
            if action_fn is not None:
                action = action_fn(action)
            _, reward, done, _ = step_env(env, action)
            if display_on_screen:
                env.render()
            steps += 1
            logger.add(reward)
            if done:
                logger.log_episode()
                _ = reset_env(env)

        if logger.steps:
            logger.log_episode()
    finally:
        logger.close()

    return True


def main():
    run(display_on_screen=True, num_steps=None)


if __name__ == '__main__':
    main()

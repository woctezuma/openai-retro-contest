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


def run(display_on_screen=True, num_steps=400, env=None, action_fn=None):
    if env is None:
        env = make_env()
    _ = reset_env(env)
    steps = 0
    while num_steps is None or steps < num_steps:
        action = env.action_space.sample()
        if action_fn is not None:
            action = action_fn(action)
        _, _, done, _ = step_env(env, action)
        if display_on_screen:
            env.render()
        steps += 1
        if done:
            _ = reset_env(env)

    return True


def main():
    run(display_on_screen=True, num_steps=None)


if __name__ == '__main__':
    main()

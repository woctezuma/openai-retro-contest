import csv
import os
import tempfile
import unittest
from unittest import mock

import heuristic_agent
import main as main_module
import random_agent


class FakeActionSpace:
    def sample(self):
        return [0] * 9


class FakeEnv:
    def __init__(
        self, done_at=None, truncated_at=None, new_api=False, reward=0.0
    ):
        self.action_space = FakeActionSpace()
        self.done_at = done_at
        self.truncated_at = truncated_at
        self.new_api = new_api
        self.reward = reward
        self.steps = 0
        self.resets = 0
        self.renders = 0
        self.actions = []

    def reset(self):
        self.resets += 1
        if self.new_api:
            return [0], {}
        return [0]

    def step(self, action):
        self.steps += 1
        self.actions.append(list(action))
        done = self.done_at is not None and self.steps % self.done_at == 0
        truncated = (
            self.truncated_at is not None
            and self.steps % self.truncated_at == 0
        )
        if self.new_api:
            return [0], self.reward, done, truncated, {}
        return [0], self.reward, done, {}

    def render(self):
        self.renders += 1


class TestRandomAgentMethods(unittest.TestCase):
    def test_run(self):
        env = FakeEnv()
        assert random_agent.run(
            display_on_screen=False, num_steps=400, env=env
        )
        assert env.steps == 400
        assert env.resets == 1
        assert env.renders == 0

    def test_run_renders_when_displayed(self):
        env = FakeEnv()
        assert random_agent.run(
            display_on_screen=True, num_steps=10, env=env
        )
        assert env.renders == 10

    def test_run_resets_on_done(self):
        env = FakeEnv(done_at=5)
        assert random_agent.run(
            display_on_screen=False, num_steps=12, env=env
        )
        assert env.steps == 12
        assert env.resets == 3

    def test_run_supports_new_gym_api(self):
        env = FakeEnv(done_at=5, new_api=True)
        assert random_agent.run(
            display_on_screen=False, num_steps=12, env=env
        )
        assert env.steps == 12
        assert env.resets == 3

    def test_run_resets_on_truncated(self):
        env = FakeEnv(truncated_at=5, new_api=True)
        assert random_agent.run(
            display_on_screen=False, num_steps=12, env=env
        )
        assert env.steps == 12
        assert env.resets == 3

    def test_run_applies_action_fn(self):
        def press_button(action):
            action[7] = 1
            return action

        env = FakeEnv()
        assert random_agent.run(
            display_on_screen=False,
            num_steps=10,
            env=env,
            action_fn=press_button,
        )
        assert all(action[7] == 1 for action in env.actions)

    def test_run_logs_episode_rewards(self):
        env = FakeEnv(done_at=2, reward=1.5)
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, 'scores.csv')
            assert random_agent.run(
                display_on_screen=False,
                num_steps=5,
                env=env,
                reward_log=path,
            )
            with open(path, newline='', encoding='utf-8') as log_file:
                rows = list(csv.reader(log_file))

        assert rows == [
            ['episode', 'reward', 'steps'],
            ['1', '3.0', '2'],
            ['2', '3.0', '2'],
            ['3', '1.5', '1'],
        ]

    def test_step_env_old_api(self):
        env = FakeEnv()
        result = random_agent.step_env(env, [0] * 9)
        assert len(result) == 4

    def test_step_env_new_api(self):
        env = FakeEnv(new_api=True)
        observation, reward, done, info = random_agent.step_env(
            env, [0] * 9
        )
        assert done is False

    def test_reset_env_old_api(self):
        env = FakeEnv()
        assert random_agent.reset_env(env) == [0]

    def test_reset_env_new_api(self):
        env = FakeEnv(new_api=True)
        assert random_agent.reset_env(env) == [0]


class TestHeuristicAgent(unittest.TestCase):
    def test_press_right_and_jump(self):
        action = [0] * 12
        result = heuristic_agent.press_right_and_jump(action)
        assert result is action
        assert action == [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0]

    def test_run_uses_heuristic_action(self):
        env = FakeEnv()
        assert heuristic_agent.run(
            display_on_screen=False, num_steps=3, env=env
        )
        assert len(env.actions) == 3
        assert all(
            action[0] == 1 and action[7] == 1 for action in env.actions
        )


class TestMain(unittest.TestCase):
    @mock.patch('main.random_agent.run')
    @mock.patch('main.random_agent.make_env')
    def test_random_cli(self, make_env_mock, run_mock):
        env = FakeEnv()
        make_env_mock.return_value = env
        run_mock.return_value = True

        result = main_module.main([
            '--agent', 'random',
            '--game', 'SonicTheHedgehog2-Genesis',
            '--state', 'EmeraldHillZone.Act1',
            '--steps', '12',
            '--no-display',
            '--log', 'scores.csv',
        ])

        assert result is True
        make_env_mock.assert_called_once_with(
            game='SonicTheHedgehog2-Genesis',
            state='EmeraldHillZone.Act1',
        )
        run_mock.assert_called_once_with(
            display_on_screen=False,
            num_steps=12,
            env=env,
            reward_log='scores.csv',
        )

    @mock.patch('main.heuristic_agent.run')
    @mock.patch('main.heuristic_agent.make_env')
    def test_heuristic_cli(self, make_env_mock, run_mock):
        env = FakeEnv()
        make_env_mock.return_value = env
        run_mock.return_value = True

        result = main_module.main(['--agent', 'heuristic', '--steps', '5'])

        assert result is True
        make_env_mock.assert_called_once_with(
            game='SonicTheHedgehog-Genesis',
            state='GreenHillZone.Act1',
        )
        run_mock.assert_called_once_with(
            display_on_screen=True,
            num_steps=5,
            env=env,
            reward_log=None,
        )


if __name__ == '__main__':
    unittest.main()

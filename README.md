# OpenAI Retro Contest

[![Build status][Build image]][Build]
[![Code coverage][Codecov image]][Codecov]

  [Build]: <https://github.com/woctezuma/openai-retro-contest/actions>
  [Build image]: <https://github.com/woctezuma/openai-retro-contest/workflows/Python package/badge.svg?branch=master>

  [PyUp]: https://pyup.io/repos/github/woctezuma/openai-retro-contest/
  [Dependency image]: https://pyup.io/repos/github/woctezuma/openai-retro-contest/shield.svg
  [Python3 image]: https://pyup.io/repos/github/woctezuma/openai-retro-contest/python-3-shield.svg

  [Codecov]: https://codecov.io/gh/woctezuma/openai-retro-contest
  [Codecov image]: https://codecov.io/gh/woctezuma/openai-retro-contest/branch/master/graph/badge.svg

My entry for OpenAI Retro Contest.

# Setup

The emulator dependency (`gym-retro`) ships prebuilt wheels only for
Python 3.6-3.8 and requires game ROMs, which are not included in this
repository. It is therefore skipped on newer Python versions (see
`requirements.txt`).

The test suite uses a fake environment and runs on any Python version,
without the emulator or ROMs:

```bash
python -m pip install pytest
pytest tests.py
```

To run the agents themselves on Python 3.6-3.8:

```bash
python -m pip install -r requirements.txt
python random_agent.py
```

`random-agent-contest.py` and `simple-agent-local.py` additionally require
the `retro_contest` package from the archived OpenAI Retro Contest
repository. `simple-agent/simple-agent.py` is self-contained: it runs inside
the `openai/retro-agent` Docker image (see `simple-agent/simple-agent.docker`)
and connects to a remote environment over `gym_remote`.

# Usage

Run either agent on a specific game and state with the configurable entry
point:

```bash
python main.py --agent heuristic --game SonicTheHedgehog-Genesis \
  --state GreenHillZone.Act1 --steps 1000 --log scores.csv
```

Use `--agent random` for the random baseline and `--no-display` to disable
rendering. The heuristic agent holds Sonic's jump and right buttons. The
optional `--log` argument writes an `episode,reward,steps` CSV file, including
the final episode when the step limit is reached before the environment ends.
Running the agents requires the emulator and game ROMs described above.

# References

* [Contest](https://contest.openai.com/)

* [Details](https://contest.openai.com/details)

* [Blog post](https://blog.openai.com/retro-contest/)

* [Baselines](https://github.com/openai/retro-baselines)

* [Main code repository](https://github.com/openai/retro)

* [Code for contest entry](https://github.com/openai/retro-contest)


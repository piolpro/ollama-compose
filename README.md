# ollama-compose

Declarative Compose-style configuration and validation for local Ollama and OpenAI-compatible model stacks.

![CI](https://github.com/piolpro/ollama-compose/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

`ollama-compose` keeps local model serving reproducible. It validates a small declarative stack file and renders Docker Compose services for Ollama plus optional OpenAI-compatible proxies or dashboards.

## Features

- Validates model names, ports, volumes and environment variables
- Generates Docker Compose YAML without PyYAML
- Detects port conflicts and missing model entries
- Supports deterministic dev/prod overrides
- Useful for homelab and benchmark rigs

## Install

```bash
pip install .
```

For development, clone the repository and run it directly:

```bash
python -m pip install -e .
```

## Quick start

```bash
ollama-compose validate ai-stack.json
ollama-compose render ai-stack.json --output compose.yaml
```

## Test

```bash
python -m unittest discover -s tests -v
```

The core library uses only the Python standard library unless explicitly documented otherwise.

## License

MIT. See [LICENSE](LICENSE).

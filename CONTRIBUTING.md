# Contributing to v99.md

## Setup

```bash
git clone https://github.com/v99md/v99md.git
cd v99md
pip install -e .
pytest tests/ -v
```

## Signal Development

Each signal in `v99md/signals.py` must:
- Accept a `SkillToken` and return a `SkillSignal`
- Produce a score between 0–100
- Set `triggered` with clear measurable thresholds
- Include raw data in the `raw` dict

## Weights

Current weights sum to 1.0:
- `operator_signal`: 0.35
- `contract_signal`: 0.30
- `growth_signal`: 0.20
- `presence_signal`: 0.15

## Tests

```bash
pytest tests/ -v --tb=short
```

## Commits

Use Conventional Commits: `feat:`, `fix:`, `test:`, `docs:`, `chore:`

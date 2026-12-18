# flow-metric-collector

> Lightweight Python CLI utility (532a8c) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/mayah37/flow-metric-collector.git
cd flow-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "nord; beacon; alpha"
metric-collector --verbose
```

## Highlights

- Build `0.6.9` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 mayah37.

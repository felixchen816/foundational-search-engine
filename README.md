# Foundational Search Engine

Search local text files and see how term frequency, word rarity, and query coverage affect the ranking. Compare keyword search with a small synonym dictionary. The evaluation reports precision at k and mean reciprocal rank on four labeled queries.

Try the command line or the local web form. The sample corpus is deliberately small, so the scores only describe these examples.

[![CI](https://github.com/felixchen816/foundational-search-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/felixchen816/foundational-search-engine/actions/workflows/ci.yml)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## Quick start

From the repository root, install the package in a Python 3.8+ environment.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
foundational-search "ranking documents" --data data/example_corpus
```

## Compare results

Run the same query twice. Which documents appear only when the engine expands the query?

```sh
foundational-search find --data data/example_corpus
foundational-search find --mode semantic --data data/example_corpus
foundational-evaluate
```

The `semantic` option looks up synonyms in a dictionary. To inspect the results in a browser, run `foundational-web --data data/example_corpus --port 8000` and open [localhost](http://127.0.0.1:8000/).

[Example corpus](data/example_corpus) · [Architecture](docs/architecture.md) · [Python API](GUIDE.md#current-api) · [Tests](GUIDE.md#development) · [Project status](GUIDE.md#status)

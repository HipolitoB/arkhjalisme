# arkhjalisme

[![CI](https://github.com/HipolitoB/arkhjalisme/actions/workflows/ci.yml/badge.svg)](https://github.com/HipolitoB/arkhjalisme/actions/workflows/ci.yml)

## About

`arkhjalisme` is a constructed language repository containing complete linguistic documentation (`Compendi, Diccionari i Corpus`), a structured CSV lexicon, and a Python English-to-Arkhjalisme CLI translator.

## Features

- **Complete Reference Compendium:** `docs/compendi_diccionari_corpus.md` documents VOS syntax, voicing-based grammatical gender, and vocabulary roots alongside `phonology.md`, `orthography.md`, `grammar.md`, and `history_and_worldbuilding.md`.
- **Structured CSV Lexicon:** Stores canonical word mappings in `lexicon/lexicon.csv`.
- **Zero-Dependency CLI Translator:** Translates phrases via `src/arkhjalisme/` with unit tests in `tests/test_translator.py`.

## How to Use

### Run Translator & Tests

```powershell
$env:PYTHONPATH = "src"
python -m arkhjalisme "hello water"
python -m unittest discover -s tests -v
```

## Example Output

```text
$ PYTHONPATH=src python -m arkhjalisme "hello water"
kalar maren
```

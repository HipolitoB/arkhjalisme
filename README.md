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
python -m arkhjalisme --ipa "hello water"
python -m arkhjalisme --from es "hola agua"
python -m arkhjalisme --reverse "kalar maren"
python -m arkhjalisme --lookup water
python -m unittest discover -s tests -v
```

### CLI Flags

- `--from {en,es,arkh}` — Set source language (`en` default, `es` for Spanish-to-Arkhjalisme, `arkh` for reverse).
- `--reverse` — Translate from Arkhjalisme back to English.
- `--ipa` — Print IPA phonetic transcription alongside the translated text.
- `--lookup WORD` — Search English, Spanish, or Arkhjalisme and print the full lexicon card (word, IPA, POS, English, Spanish, notes).
- `--lexicon PATH` — Override the default `lexicon/lexicon.csv` path.

## Example Output

```text
$ PYTHONPATH=src python -m arkhjalisme --ipa "hello water"
kalar maren
IPA: /kaˈlaɾ/ /maˈɾɛn/

$ PYTHONPATH=src python -m arkhjalisme --lookup agua
Word: maren
IPA: /maˈɾɛn/
POS: noun
English: water
Spanish: agua
Notes: EXAMPLE placeholder entry — replace with real word
```

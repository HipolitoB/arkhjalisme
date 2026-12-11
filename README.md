# Arkhjalisme Language & Translator

Constructed language (**Arkhjalisme / ⲀⲣϦⲓⲁⲗⲓⲥϦⲓⲙⲉ**) documentation, structured dictionary, corpus, and Python English-to-Arkhjalisme CLI translator.

## Repository Layout
- `docs/compendi_diccionari_corpus.md` — Complete *Compendi, Diccionari i Corpus* (`31,738` chars) covering VOS word order, phonetic voicing-based gender opposition, and Salta cultural/cosmological roots.
- `docs/phonology.md`, `docs/orthography.md`, `docs/grammar.md`, `docs/history_and_worldbuilding.md`
- `lexicon/lexicon.csv` — Structured vocabulary CSV.
- `src/arkhjalisme/` — Python dictionary translator CLI.
- `tests/test_translator.py` — Unit tests (`3/3` passing) + GitHub Actions CI.

## Usage & Tests
```powershell
$env:PYTHONPATH = "src"
python -m arkhjalisme "hello water"
python -m unittest discover -s tests -v
```

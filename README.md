# Arkhjalisme Language & Translator

Constructed language (**Arkhjalisme**) documentation, structured lexicon, English-to-Arkhjalisme word/phrase translator CLI, and upcoming sample Tetris localization demo.

> [!NOTE]
> This repository is an organized, test-verified scaffold ready for your original Arkhjalisme phonology, grammar rules, and vocabulary. Sample lexicon entries marked `EXAMPLE` are placeholders to verify the translator & tests until you paste your real words.

## Repository Layout

```text
arkhjalisme-translator/
├── README.md
├── LICENSE
├── .gitignore
├── docs/
│   ├── phonology.md                 # Consonant/vowel inventory & phonotactics template
│   ├── orthography.md               # Writing system, Romanization & punctuation
│   ├── grammar.md                   # Word order, morphology, tense/aspect & cases
│   └── history_and_worldbuilding.md # Setting, speakers & etymological notes
├── lexicon/
│   └── lexicon.csv                  # Canonical dictionary (CSV)
├── src/
│   └── arkhjalisme/
│       ├── __init__.py
│       ├── translator.py            # Dictionary-based EN -> Arkhjalisme translator
│       └── __main__.py              # CLI entry point
└── tests/
    └── test_translator.py           # Stdlib unit tests
```

## Roadmap
1. **Fill Conlang Docs & Lexicon:** Replace placeholders in `docs/` and populate `lexicon/lexicon.csv`.
2. **Translator Upgrade:** Add morphological inflections / phrase rules in `src/arkhjalisme/translator.py`.
3. **Sample Tetris Demo:** Build a playable terminal/web Tetris localized into Arkhjalisme using `lexicon.csv`.

## Usage & Tests

```powershell
# Translate an English phrase using lexicon/lexicon.csv
$env:PYTHONPATH = "src"
python -m arkhjalisme "hello water"

# Run unit tests (stdlib only)
python -m unittest discover -s tests -v
```

## License
- **Source code (`src/`, `tests/`):** MIT License
- **Constructed language documentation & lexicon (`docs/`, `lexicon/`):** CC BY-SA 4.0

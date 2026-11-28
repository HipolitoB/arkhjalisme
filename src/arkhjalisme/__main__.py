"""CLI entry point for translating English phrases to Arkhjalisme."""

from __future__ import annotations

import argparse
from pathlib import Path

from .translator import DEFAULT_LEXICON_PATH, load_lexicon, translate_text


def main() -> None:
    parser = argparse.ArgumentParser(description="Translate English words into Arkhjalisme.")
    parser.add_argument("text", help="English text to translate")
    parser.add_argument(
        "--lexicon",
        type=Path,
        default=DEFAULT_LEXICON_PATH,
        help="Path to lexicon CSV file",
    )
    args = parser.parse_args()
    lexicon = load_lexicon(args.lexicon)
    print(translate_text(args.text, lexicon))


if __name__ == "__main__":
    main()

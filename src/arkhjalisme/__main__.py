"""CLI entry point for translating phrases and looking up Arkhjalisme lexicon entries."""

from __future__ import annotations

import argparse
from pathlib import Path

from .translator import (
    DEFAULT_LEXICON_PATH,
    format_lexicon_card,
    load_entries,
    load_lexicon_for,
    lookup_word,
    translate_with_ipa,
)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Translate between English/Spanish and Arkhjalisme or look up lexicon entries."
    )
    parser.add_argument("text", nargs="?", help="Text to translate")
    parser.add_argument(
        "--from",
        dest="source_lang",
        choices=("en", "es", "arkh"),
        default="en",
        help="Source language (default: en)",
    )
    parser.add_argument(
        "--reverse",
        action="store_true",
        help="Translate from Arkhjalisme to English",
    )
    parser.add_argument(
        "--ipa",
        action="store_true",
        help="Output IPA phonetic transcription alongside translated text",
    )
    parser.add_argument(
        "--lookup",
        metavar="WORD",
        help="Look up a word across English, Spanish, or Arkhjalisme and print its lexicon card",
    )
    parser.add_argument(
        "--lexicon",
        type=Path,
        default=DEFAULT_LEXICON_PATH,
        help="Path to lexicon CSV file",
    )
    args = parser.parse_args(argv)

    if args.lookup is not None:
        entries = load_entries(args.lexicon)
        matches = lookup_word(args.lookup, entries)
        if not matches:
            print(f"No lexicon entry found for '{args.lookup}'.")
            return
        print("\n\n".join(format_lexicon_card(entry) for entry in matches))
        return

    if args.text is None:
        parser.error("provide text to translate or --lookup WORD")

    reverse = args.reverse or args.source_lang == "arkh"
    source_lang = "arkh" if reverse else args.source_lang
    lexicon = load_lexicon_for(source_lang, args.lexicon)
    translated, ipa_text = translate_with_ipa(args.text, lexicon, reverse=reverse)
    print(translated)
    if args.ipa and ipa_text:
        print(f"IPA: {ipa_text}")


if __name__ == "__main__":
    main()

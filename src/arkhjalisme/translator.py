"""Dictionary-based English-to-Arkhjalisme translator backed by lexicon.csv."""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from pathlib import Path

DEFAULT_LEXICON_PATH = Path(__file__).resolve().parents[2] / "lexicon" / "lexicon.csv"
_TOKEN_RE = re.compile(r"([A-Za-zÀ-ÖØ-öø-ÿ0-9'-]+|\s+|[^\w\s])")


@dataclass(frozen=True)
class LexiconEntry:
    arkhjalisme: str
    ipa: str
    part_of_speech: str
    english: str
    spanish: str
    notes: str = ""


def load_entries(csv_path: Path = DEFAULT_LEXICON_PATH) -> list[LexiconEntry]:
    """Load all valid rows from a UTF-8 lexicon CSV file."""
    entries: list[LexiconEntry] = []
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            en_key = (row.get("english") or "").strip().lower()
            arkh = (row.get("arkhjalisme") or "").strip()
            if not en_key or not arkh:
                continue
            entries.append(
                LexiconEntry(
                    arkhjalisme=arkh,
                    ipa=(row.get("ipa") or "").strip(),
                    part_of_speech=(row.get("part_of_speech") or "").strip(),
                    english=en_key,
                    spanish=(row.get("spanish") or "").strip().lower(),
                    notes=(row.get("notes") or "").strip(),
                )
            )
    return entries


def _build_index(entries: list[LexiconEntry], key_attr: str) -> dict[str, LexiconEntry]:
    mapping: dict[str, LexiconEntry] = {}
    for entry in entries:
        raw_key = getattr(entry, key_attr)
        for alias in raw_key.lower().split(";"):
            clean_alias = alias.strip()
            if clean_alias and clean_alias not in mapping:
                mapping[clean_alias] = entry
    return mapping


def load_lexicon(csv_path: Path = DEFAULT_LEXICON_PATH) -> dict[str, LexiconEntry]:
    """Load English lookup keys -> LexiconEntry from a UTF-8 CSV file."""
    return _build_index(load_entries(csv_path), "english")


def load_lexicon_for(
    source_lang: str, csv_path: Path = DEFAULT_LEXICON_PATH
) -> dict[str, LexiconEntry]:
    """Load lookup keys for 'en', 'es', or 'arkh' -> LexiconEntry."""
    lang_map = {
        "en": "english",
        "english": "english",
        "es": "spanish",
        "spanish": "spanish",
        "arkh": "arkhjalisme",
        "arkhjalisme": "arkhjalisme",
    }
    attr = lang_map.get(source_lang.strip().lower())
    if attr is None:
        raise ValueError(f"Unsupported source language: {source_lang!r}")
    return _build_index(load_entries(csv_path), attr)


def _match_case(source: str, target: str) -> str:
    if source.isupper() and len(source) > 1:
        return target.upper()
    if source[:1].isupper():
        return target[:1].upper() + target[1:]
    return target


def translate_text(
    text: str, lexicon: dict[str, LexiconEntry], *, reverse: bool = False
) -> str:
    """Translate words using lexicon; preserve unknown words in [brackets]."""
    translated, _ = translate_with_ipa(text, lexicon, reverse=reverse)
    return translated


def translate_with_ipa(
    text: str, lexicon: dict[str, LexiconEntry], *, reverse: bool = False
) -> tuple[str, str]:
    """Return (translated_text, ipa_transcription) for the given input text."""
    out: list[str] = []
    ipa_tokens: list[str] = []
    for token in _TOKEN_RE.findall(text):
        if token.isspace() or not any(ch.isalnum() for ch in token):
            out.append(token)
            continue
        entry = lexicon.get(token.lower())
        if entry is None:
            out.append(f"[{token}]")
            ipa_tokens.append(f"[{token}]")
        else:
            target = (
                entry.english.split(";")[0].strip()
                if reverse
                else entry.arkhjalisme
            )
            out.append(_match_case(token, target))
            if entry.ipa:
                ipa_tokens.append(entry.ipa)
    return "".join(out), " ".join(ipa_tokens)


def lookup_word(word: str, entries: list[LexiconEntry]) -> list[LexiconEntry]:
    """Search for a word across Arkhjalisme, English, and Spanish fields."""
    query = word.strip().lower()
    if not query:
        return []
    matches: list[LexiconEntry] = []
    for entry in entries:
        candidates = (
            [entry.arkhjalisme.lower()]
            + [a.strip() for a in entry.english.lower().split(";")]
            + [a.strip() for a in entry.spanish.lower().split(";")]
        )
        if query in candidates:
            matches.append(entry)
    return matches


def format_lexicon_card(entry: LexiconEntry) -> str:
    """Format a LexiconEntry as a human-readable lexicon card."""
    lines = [
        f"Word: {entry.arkhjalisme}",
        f"IPA: {entry.ipa or '-'}",
        f"POS: {entry.part_of_speech or '-'}",
        f"English: {entry.english}",
        f"Spanish: {entry.spanish or '-'}",
        f"Notes: {entry.notes or '-'}",
    ]
    return "\n".join(lines)

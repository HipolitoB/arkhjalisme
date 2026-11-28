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


def load_lexicon(csv_path: Path = DEFAULT_LEXICON_PATH) -> dict[str, LexiconEntry]:
    """Load English lookup keys -> LexiconEntry from a UTF-8 CSV file."""
    mapping: dict[str, LexiconEntry] = {}
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            en_key = (row.get("english") or "").strip().lower()
            arkh = (row.get("arkhjalisme") or "").strip()
            if not en_key or not arkh:
                continue
            entry = LexiconEntry(
                arkhjalisme=arkh,
                ipa=(row.get("ipa") or "").strip(),
                part_of_speech=(row.get("part_of_speech") or "").strip(),
                english=en_key,
                spanish=(row.get("spanish") or "").strip(),
                notes=(row.get("notes") or "").strip(),
            )
            for alias in en_key.split(";"):
                clean_alias = alias.strip()
                if clean_alias and clean_alias not in mapping:
                    mapping[clean_alias] = entry
    return mapping


def _match_case(source: str, target: str) -> str:
    if source.isupper() and len(source) > 1:
        return target.upper()
    if source[:1].isupper():
        return target[:1].upper() + target[1:]
    return target


def translate_text(text: str, lexicon: dict[str, LexiconEntry]) -> str:
    """Translate English words using lexicon; preserve unknown words in [brackets]."""
    out: list[str] = []
    for token in _TOKEN_RE.findall(text):
        if token.isspace() or not any(ch.isalnum() for ch in token):
            out.append(token)
            continue
        entry = lexicon.get(token.lower())
        if entry is None:
            out.append(f"[{token}]")
        else:
            out.append(_match_case(token, entry.arkhjalisme))
    return "".join(out)

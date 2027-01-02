"""Unit tests for the Arkhjalisme dictionary translator."""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from arkhjalisme.__main__ import main as cli_main  # noqa: E402
from arkhjalisme.translator import (  # noqa: E402
    format_lexicon_card,
    load_entries,
    load_lexicon,
    load_lexicon_for,
    lookup_word,
    translate_text,
    translate_with_ipa,
)


class TestArkhjalismeTranslator(unittest.TestCase):
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.csv_path = Path(self._tmpdir.name) / "lexicon.csv"
        self.csv_path.write_text(
            "arkhjalisme,ipa,part_of_speech,english,spanish,notes\n"
            "kalar,/kaˈlaɾ/,interj,hello; hi,hola,test greeting\n"
            "maren,/maˈɾɛn/,noun,water,agua,test noun\n",
            encoding="utf-8",
        )
        self.lexicon = load_lexicon(self.csv_path)

    def tearDown(self) -> None:
        self._tmpdir.cleanup()

    def test_known_words_and_aliases(self) -> None:
        self.assertEqual(translate_text("hello water", self.lexicon), "kalar maren")
        self.assertEqual(translate_text("hi", self.lexicon), "kalar")

    def test_case_and_punctuation_preserved(self) -> None:
        self.assertEqual(translate_text("Hello, water!", self.lexicon), "Kalar, maren!")

    def test_unknown_words_marked_in_brackets(self) -> None:
        self.assertEqual(translate_text("hello world", self.lexicon), "kalar [world]")

    def test_reverse_translation_arkhjalisme_to_english(self) -> None:
        arkh_lex = load_lexicon_for("arkh", self.csv_path)
        self.assertEqual(translate_text("Kalar, maren!", arkh_lex, reverse=True), "Hello, water!")
        self.assertEqual(translate_text("kalar unknown", arkh_lex, reverse=True), "hello [unknown]")

    def test_spanish_to_arkhjalisme(self) -> None:
        es_lex = load_lexicon_for("es", self.csv_path)
        self.assertEqual(translate_text("Hola, agua!", es_lex), "Kalar, maren!")

    def test_unsupported_source_language_raises(self) -> None:
        with self.assertRaises(ValueError):
            load_lexicon_for("fr", self.csv_path)

    def test_translate_with_ipa(self) -> None:
        translated, ipa = translate_with_ipa("hello water", self.lexicon)
        self.assertEqual(translated, "kalar maren")
        self.assertEqual(ipa, "/kaˈlaɾ/ /maˈɾɛn/")

    def test_lookup_word_across_all_languages(self) -> None:
        entries = load_entries(self.csv_path)
        for query in ("water", "AGUA", "maren"):
            matches = lookup_word(query, entries)
            self.assertEqual(len(matches), 1)
            self.assertEqual(matches[0].arkhjalisme, "maren")
        card = format_lexicon_card(lookup_word("hola", entries)[0])
        self.assertIn("Word: kalar", card)
        self.assertIn("IPA: /kaˈlaɾ/", card)
        self.assertIn("POS: interj", card)
        self.assertIn("English: hello; hi", card)
        self.assertIn("Spanish: hola", card)
        self.assertIn("Notes: test greeting", card)
        self.assertEqual(lookup_word("missing", entries), [])

    def test_cli_flags(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            cli_main(["--lexicon", str(self.csv_path), "--from", "es", "--ipa", "hola agua"])
        self.assertEqual(buf.getvalue().strip().splitlines(), ["kalar maren", "IPA: /kaˈlaɾ/ /maˈɾɛn/"])

        buf = io.StringIO()
        with redirect_stdout(buf):
            cli_main(["--lexicon", str(self.csv_path), "--reverse", "Kalar maren"])
        self.assertEqual(buf.getvalue().strip(), "Hello water")

        buf = io.StringIO()
        with redirect_stdout(buf):
            cli_main(["--lexicon", str(self.csv_path), "--lookup", "agua"])
        out = buf.getvalue()
        self.assertIn("Word: maren", out)
        self.assertIn("IPA: /maˈɾɛn/", out)
        self.assertIn("Spanish: agua", out)

        buf = io.StringIO()
        with redirect_stdout(buf):
            cli_main(["--lexicon", str(self.csv_path), "--lookup", "nonexistent"])
        self.assertIn("No lexicon entry found", buf.getvalue())


if __name__ == "__main__":
    unittest.main()

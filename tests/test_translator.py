"""Unit tests for the Arkhjalisme dictionary translator."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from arkhjalisme.translator import load_lexicon, translate_text  # noqa: E402


class TestArkhjalismeTranslator(unittest.TestCase):
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.csv_path = Path(self._tmpdir.name) / "lexicon.csv"
        self.csv_path.write_text(
            "arkhjalisme,ipa,part_of_speech,english,spanish,notes\n"
            "kalar,/kaˈlaɾ/,interj,hello; hi,hola,test\n"
            "maren,/maˈɾɛn/,noun,water,agua,test\n",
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


if __name__ == "__main__":
    unittest.main()

import io
import pathlib
import tempfile
import unittest
from contextlib import redirect_stdout

from wordtally.cli import main


class CliTest(unittest.TestCase):
    def test_counts_words_and_lines(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "essay.txt"
            p.write_text("One two three.\nFour five.\n", encoding="utf-8")
            buf = io.StringIO()
            with redirect_stdout(buf):
                main([str(p), "--lines"])
            self.assertEqual(buf.getvalue().strip(), "essay.txt: 5 words, 2 lines")

    def test_path_in_nested_folder(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "class 7" / "essay one.txt"
            p.parent.mkdir()
            p.write_text("A short one.", encoding="utf-8")
            buf = io.StringIO()
            with redirect_stdout(buf):
                main([str(p)])
            self.assertEqual(buf.getvalue().strip(), "essay one.txt: 3 words")


if __name__ == "__main__":
    unittest.main()

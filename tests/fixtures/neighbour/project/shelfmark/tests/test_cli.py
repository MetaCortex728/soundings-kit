import io
import pathlib
import tempfile
import unittest
from contextlib import redirect_stdout

from shelfmark.cli import main


class CliTest(unittest.TestCase):
    def test_prints_in_shelf_order(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "titles.txt"
            p.write_text("The Wind\nmoon\nA Hat\n", encoding="utf-8")
            buf = io.StringIO()
            with redirect_stdout(buf):
                main([str(p)])
            self.assertEqual(buf.getvalue().split("\n")[:3], ["A Hat", "moon", "The Wind"])


if __name__ == "__main__":
    unittest.main()

import argparse
import pathlib

from .tokenize import count_words


def main(argv=None):
    ap = argparse.ArgumentParser(prog="wordtally")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--lines", action="store_true", help="also count lines")
    args = ap.parse_args(argv)
    for name in args.files:
        path = pathlib.Path(name)
        text = path.read_text(encoding="utf-8")
        out = f"{path.name}: {count_words(text)} words"
        if args.lines:
            out += f", {len(text.splitlines())} lines"
        print(out)
    return 0

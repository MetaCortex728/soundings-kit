import argparse
import pathlib

from .sortkey import shelf_order


def main(argv=None):
    ap = argparse.ArgumentParser(prog="shelfmark")
    ap.add_argument("file")
    args = ap.parse_args(argv)
    titles = [line.strip() for line in pathlib.Path(args.file).read_text(encoding="utf-8").splitlines() if line.strip()]
    for title in shelf_order(titles):
        print(title)
    return 0

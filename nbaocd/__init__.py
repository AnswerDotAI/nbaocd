"""Advent of Code data and answer submission in native BasedPL (BPL)."""

from pathlib import Path

__version__ = "0.1.0"
PATH = (Path(__file__).resolve().parent / "nbaocd.bpl").as_posix()


def load():
    "Load `nbaocd` into the `basedpl.bpl` workspace via `•load`."
    from basedpl import bpl
    return bpl(f'[get_puzzle: Puzzle: submit:] ← •load "{PATH}"')


def load_ipython_extension(ipython=None):
    "Register `%%bpl` magics and load `nbaocd` into `basedpl.bpl`."
    if ipython is not None:
        from basedpl.notebooks import create_magic
        create_magic(ipython)
    load()

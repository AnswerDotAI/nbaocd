# Project

- This project is a native BPL port of [baocd](https://github.com/AnswerDotAI/baocd) and [advent-of-code-data](https://github.com/wimglenn/advent-of-code-data/tree/main). We only reproduce `get_puzzle`, `Puzzle` and `submit` (plus `utils` and `core` internals) in this repo.
- Keep the code as simple as possible using native BPL (`%%bpl` magic cells exported to `.bpl` modules via `nbdev-export`).
- Do not add extra functionality beyond `baocd`.
- Run `nbdev-prepare` before pushing anything.

# BPL conventions

- Write native BPL in `%%bpl` cells (with `#| export_bpl` for exported cells).
- Use `•load "./..."` relative paths between modules and private `_` names for module internals.
- Follow BasedPL style: readable spaces for top-level structure, tacit compositions where clear, and `•signal` / `::` for errors.

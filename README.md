# editor-dojo

Learn **Neovim** and **nano** by doing, in your terminal, in the real editors.

Each lesson opens a practice file with a task at the top. You edit it, quit, and `learn`
checks your result immediately: ✔ PASS, or a short diff of what's still different.

```
$ ./learn nvim 5
… lesson text …
✔ nvim 05-change: PASS
Next lesson? [Y/n]

$ ./learn progress
nvim  ██████████░░░░░░░░░░   9/18
nano  ████░░░░░░░░░░░░░░░░   2/11
```

## Start

```bash
git clone https://github.com/eddycodes/editor-dojo.git
cd editor-dojo
./learn            # list lessons
./learn nano 1     # start the nano track
./learn nvim 1     # start the Neovim track
```

Requirements: `bash`, `diff`, and the editor itself (`nvim` 0.9+, `nano` 7+). Works on Linux and
macOS, and over SSH on a server.

## Commands

| Command | What it does |
|---|---|
| `./learn` | list both tracks with your status (✔ passed, ✘ tried, · not started) |
| `./learn nvim N` / `./learn nano N` | show lesson N, open the editor, check when you quit |
| `./learn hint TRACK N` | a nudge when you're stuck |
| `./learn check TRACK N` | check your work again |
| `./learn reset TRACK N` | start a lesson over |
| `./learn progress` | progress bars |

Your work copies and progress live in `~/.local/state/editor-dojo/` (outside the repo, so a
`git pull` never conflicts with your work).

## The tracks

**nano** (11 lessons): the friendly editor you'll meet on every server. Saving and exiting,
moving, cut/paste, search and replace, selecting, undo, indenting and commenting, multiple files,
real server configs (netplan YAML, `sshd_config`) and writing your own `nanorc`.
→ [nano cheat sheet](docs/nano-cheatsheet.md)

**Neovim** (18 lessons):
- **Core (1–14)** run with `nvim --clean` (no plugins, no config), so what you learn works on any
  machine. Modes, motions, operators (`d` `c` `y`), the dot command, search, `:s`, visual
  mode, text objects, macros, buffers and splits, and real `.env` / Apache configs.
- **LazyVim (15–18)** run your own `nvim` and assume [LazyVim](https://www.lazyvim.org) (as shipped by
  Omarchy). The Space menu, commenting and formatting, fuzzy file finding, project-wide
  grep, LSP go-to-definition and rename.
→ [Neovim cheat sheet](docs/nvim-cheatsheet.md)

Short on time? Do nano 1–5 and Neovim 1–8. That covers what you need for day-to-day editing.

## How checking works

Every lesson folder has `start/` (what you get) and `expected/` (the goal). When you quit the
editor, your work copy is compared with `expected/`. Trailing spaces and a missing final newline
are ignored, so nano and Neovim are treated the same. Anything else must match, and
the diff shows you exactly what's still off.

## For contributors

```
lessons/<track>/NN-slug/
  meta          editor=nvim-clean|nvim|nano, open=<files to open>
  lesson.md     shown before the editor opens
  hint.md       ./learn hint
  start/        practice files
  expected/     the goal
```

- `tests/selftest.sh`: every lesson is well-formed, its `expected/` passes and its `start/` fails.
- `tests/solve.py`: types each core lesson's solution into the real editor through a
  pseudo-terminal and checks the result. It's the **answer key**, so no peeking while you learn.

Both run in CI on every push.

## License

MIT

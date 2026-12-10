# Neovim 4: the dot command and undo

## `.` repeats your last change
This is one of Vim's most useful keys. Make a change once, move somewhere else, press `.`.

## Undo and redo
- `u`: undo the last change (press again to go further back)
- `Ctrl-r`: redo

Every trip into Insert mode, from `i`/`A` to `Esc`, counts as **one** change.
So `.` repeats everything you typed, and `u` undoes all of it at once.

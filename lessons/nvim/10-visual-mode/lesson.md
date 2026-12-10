# Neovim 10: visual mode

Visual mode lets you **select first, then act**:

- `v`: select characters
- `V`: select whole lines
- `Ctrl-v`: select a **block** (a rectangle, i.e. columns)

Move to grow the selection, then press an operator: `d` delete, `y` yank, `c` change,
`>` / `<` indent / unindent.

In block mode, `I` inserts text at the start of **every** selected line
(it shows on all lines once you press `Esc`).

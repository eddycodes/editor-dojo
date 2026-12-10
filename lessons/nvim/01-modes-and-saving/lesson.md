# Neovim 1: modes, typing and saving

Neovim has **modes**. This is the one idea everything else builds on.

## Normal mode (where you start)
Keys are **commands**, not text. Pressing `x` deletes a character, it doesn't type an x.
Press `Esc` at any time to get back here. When in doubt, press `Esc`.

## Insert mode (typing text)
- `i`: insert **before** the cursor
- `a`: insert **after** the cursor
- `A`: insert at the **end of the line**
- `o`: open a **new line below** and insert there (`O` = above)

## Command-line mode (`:`)
- `:w`: save (write)
- `:q`: quit
- `:wq`: save and quit
- `:q!`: quit and **throw away** changes (your escape hatch)

The task is at the top of the file. When you quit, `learn` checks your work.

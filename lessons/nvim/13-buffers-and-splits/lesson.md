# Neovim 13: buffers and splits

Every open file is a **buffer**. A **window** shows a buffer, and you can split the screen.

- `:e file`: edit another file in this window
- `:ls`: list buffers, `:bn` / `:bp`: next / previous buffer
- `:sp file` / `:vs file`: horizontal / vertical split
- `Ctrl-w h/j/k/l`: move between windows, `Ctrl-w w`: cycle through them
- `:q` closes a window, `:wa` saves all, `:wqa` saves all and quits

Registers are shared, so you can yank in one file and paste in another.

# Neovim 7: jumping to lines

- `0`: very start of the line
- `^`: first non-blank character (skips indentation)
- `$`: end of the line
- `gg`: first line of the file, `G`: last line
- `:30` (or `30G`): go to line 30
- `:set number`: show line numbers (`:set relativenumber` is popular too)

Note: `:30` keeps the cursor in the same **column**. Press `0` or `^` after jumping if you need the line start.

Combine with operators: `dG` deletes to the end of the file, `d$` = `D`, `y0` yanks to line start.

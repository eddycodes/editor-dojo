# Neovim 6: copy and paste

Vim calls copy **yank** (`y`) and paste **put** (`p`).

- `yy`: yank the whole line
- `yw`: yank a word (`y` takes any motion, like `d`)
- `p`: put **after** the cursor (below, for whole lines)
- `P`: put **before** the cursor (above, for whole lines)

Anything you delete with `d` or `x` can be put too, so `dd` then `p` **moves** a line.
`ddp` swaps a line with the one below it.

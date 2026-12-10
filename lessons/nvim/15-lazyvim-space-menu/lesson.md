# Neovim 15 (LazyVim): the Space menu

**This track needs LazyVim** (the Neovim setup Omarchy ships). Lessons 15–18 run your normal
`nvim` with your config, instead of `nvim --clean`.

LazyVim's **leader key is Space**. Press it and wait: **which-key** pops up a menu of
everything you can do. You don't need to memorise much: explore the menu.

| Keys | What |
|---|---|
| `Space Space` | find files |
| `Space /` | search text in all files (grep) |
| `Space e` | file explorer |
| `Space c f` | format the file |
| `gcc` | comment / uncomment a line (`gc` + motion for more) |
| `Space ?` | show buffer-local keymaps |

This folder has a `stylua.toml`, so formatting uses 2 spaces, as the check expects.

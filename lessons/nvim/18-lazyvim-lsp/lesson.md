# Neovim 18 (LazyVim): LSP navigation and rename

A **language server** (LSP) understands your code. LazyVim sets one up per language through Mason.

| Keys | What |
|---|---|
| `gd` | go to definition (`Ctrl-o` jumps back) |
| `gr` | list references |
| `K` | documentation popup for the symbol under the cursor |
| `Space c r` | rename the symbol everywhere |
| `Space c a` | code actions (quick fixes) |
| `]d` / `[d` | next / previous diagnostic (error/warning) |

This exercise is Lua, because LazyVim always has the Lua language server. For PHP/Laravel,
enable the `lang.php` extra (`:LazyExtras`) and the same keys work there.

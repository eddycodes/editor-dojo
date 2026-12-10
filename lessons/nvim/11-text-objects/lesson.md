# Neovim 11: text objects

A text object is a **thing** to act on, wherever the cursor is inside it.
`i` = **inner** (contents only), `a` = **a/around** (contents plus the surroundings).

| Object | Means |
|---|---|
| `iw` / `aw` | word |
| `ip` / `ap` | paragraph (`ap` includes the blank line after) |
| `i(` / `a(` | inside / around parentheses (`ib` works too) |
| `i"` / `a"` | inside / around quotes |
| `it` / `at` | inside / around an HTML/XML tag |

Use them with any operator: `dap`, `ci(`, `yit`, `vat`...

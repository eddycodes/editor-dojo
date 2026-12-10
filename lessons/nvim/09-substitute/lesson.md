# Neovim 9: search and replace

```
:s/old/new/       first match on the current line
:s/old/new/g      every match on the current line
:%s/old/new/g     every match in the whole file (% = all lines)
:%s/old/new/gc    whole file, ask to confirm each one (y/n/a/q)
```

## Your tasks
1. `:%s/colour/color/g` fixes every *colour* in one go. Leave *favourite* as it is.
2. Go to the `cat cat cat` line and run `:s/cat/dog/` (no `g`, so only the first changes).
3. `:%s/apple/pear/gc`, then answer `n`, `y`, `n`, `y`.

Then `:wq`.

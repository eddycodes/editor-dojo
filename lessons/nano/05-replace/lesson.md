# nano 5: search and replace

`^\` (Ctrl + backslash, or `M-R`) starts **replace**:

1. Type what to find, Enter.
2. Type the replacement, Enter.
3. For each match nano asks: `Y` yes, `N` no, `A` **all** remaining, `^C` stop.

## Your tasks
1. `^\` → `colour` → `color` → `A` (all).
2. `^\` → `apple` → `pear` → answer `N`, `Y`, `N`, `Y`.

Replace starts at the cursor and wraps around, so press `M-\` (go to top) first. Then save and exit.

# nano cheat sheet

`^` = Ctrl, `M-` = Alt. If Alt is taken by your terminal, press `Esc` and then the key.
`^G` shows the full help inside nano.

## Files
| Keys | Action |
|---|---|
| `^O` | save (write Out). Type a different name to Save As |
| `^X` | exit (asks to save) |
| `^R` | insert another file at the cursor |
| `M-.` / `M-,` | next / previous open file (`nano a b` opens several) |

## Moving
| Keys | Action |
|---|---|
| `^A` / `^E` | start / end of line |
| `^/` (or `^_`, `M-G`) | go to line number |
| `M-\` / `M-/` | start / end of file |
| `^Y` / `^V` | page up / down |
| `^←` / `^→` | word left / right |
| `M-N` | toggle line numbers |

## Editing
| Keys | Action |
|---|---|
| `^K` | cut the line (repeat in a row: more lines in one clipboard) |
| `M-6` | copy the line |
| `^U` | paste |
| `^D` / Backspace | delete the character under / before the cursor |
| `M-U` / `M-E` | undo / redo |
| `M-A` | start / stop selecting (Shift+arrows also select) |
| `M-}` / `M-{` | indent / unindent the line or selection |
| `M-3` | comment / uncomment the line or selection |
| `^J` | justify (re-wrap) the paragraph |

## Search
| Keys | Action |
|---|---|
| `^W` / `^Q` | search forward / backward |
| `M-W` / `M-Q` | next / previous match |
| `^\` (or `M-R`) | replace: answer `Y` yes, `N` no, `A` all, `^C` stop |

## Settings: `~/.config/nano/nanorc`
```
set linenumbers
set autoindent
set tabsize 4
set tabstospaces
set mouse
include /usr/share/nano/*.nanorc     # syntax highlighting
```
Use `nano --ignorercfiles` to start without your settings.

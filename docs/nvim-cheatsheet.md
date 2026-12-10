# Neovim cheat sheet

`Esc` always gets you back to Normal mode. `:q!` always gets you out without saving.

## Modes and files
| Keys | Action |
|---|---|
| `i` / `a` | insert before / after the cursor |
| `I` / `A` | insert at line start / end |
| `o` / `O` | new line below / above |
| `Esc` | back to Normal mode |
| `:w` `:q` `:wq` `:q!` | save, quit, save+quit, quit without saving |
| `:wa` / `:wqa` | save all / save all and quit |

## Moving
| Keys | Action |
|---|---|
| `h j k l` | left, down, up, right |
| `w` / `b` / `e` | next word / back a word / end of word |
| `0` / `^` / `$` | line start / first non-blank / line end |
| `gg` / `G` / `:N` | first line / last line / line N |
| `f x` / `t x` | jump to / till character x on the line (`;` repeats, `,` back) |
| `/text` `?text` | search forward / backward (`n` next, `N` previous) |
| `*` / `#` | search the word under the cursor forward / backward |
| `Ctrl-d` / `Ctrl-u` | half page down / up |
| `Ctrl-o` / `Ctrl-i` | jump back / forward |

## Editing = operator + motion or text object
| Operator | | Text objects | |
|---|---|---|---|
| `d` | delete | `iw` `aw` | word |
| `c` | change (delete + insert) | `i"` `a"` | quotes |
| `y` | yank (copy) | `i(` `a(` | parentheses |
| `>` `<` | indent / unindent | `it` `at` | HTML/XML tag |
| `gc` | comment (Neovim 0.10+) | `ip` `ap` | paragraph |

Examples: `dw` `d$` `ciw` `ci"` `ct,` `yap` `>ip` `dat`. Double an operator for the whole line: `dd` `cc` `yy` `>>` `gcc`.

| Keys | Action |
|---|---|
| `x` / `r x` | delete character / replace it with x |
| `D` / `C` | delete / change to end of line |
| `p` / `P` | put after / before |
| `u` / `Ctrl-r` | undo / redo |
| `.` | repeat the last change |
| `J` | join the line below onto this one |

## Visual mode
`v` characters, `V` lines, `Ctrl-v` block. Then `d` `y` `c` `>` `<`. In block mode, `I`/`A` insert on every line.

## Search and replace
```
:s/old/new/       first on this line       :%s/old/new/g    whole file
:s/old/new/g      all on this line         :%s/old/new/gc   whole file, confirm each
```

## Macros
`qa` record → edit → `q` stop → `@a` play → `10@a` play 10× → `@@` replay last.

## Buffers and windows
| Keys | Action |
|---|---|
| `:e file` | open a file |
| `:ls` `:bn` `:bp` | list / next / previous buffer |
| `:sp` / `:vs` | split horizontal / vertical |
| `Ctrl-w h/j/k/l` / `Ctrl-w w` | move between windows / cycle |

## LazyVim (leader = Space)
| Keys | Action |
|---|---|
| `Space` (wait) | which-key menu of everything |
| `Space Space` / `Space f r` | find files / recent files |
| `Space /` / `Space s w` | grep project / grep word under cursor |
| `Space s r` | search and replace across files |
| `Space e` | file explorer |
| `Space ,` | switch buffer |
| `Space c f` / `Space c r` / `Space c a` | format / rename / code action |
| `gd` / `gr` / `K` | definition / references / docs |
| `]d` / `[d` | next / previous diagnostic |
| `Space l` / `:LazyExtras` / `:Mason` | plugins / extras (e.g. `lang.php`) / tools |

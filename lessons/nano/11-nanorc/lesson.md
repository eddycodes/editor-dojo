# nano 11: your own settings (nanorc)

nano reads settings from `~/.config/nano/nanorc` (or `~/.nanorc`). Each line is `set <option>`.

Popular options:

| Option | Effect |
|---|---|
| `set linenumbers` | always show line numbers |
| `set autoindent` | new lines keep the previous line's indentation |
| `set tabsize 4` | a Tab looks 4 columns wide |
| `set tabstospaces` | the Tab key inserts spaces |
| `set mouse` | click to place the cursor |
| `include /usr/share/nano/*.nanorc` | syntax highlighting |

After the check passes, make it yours:
`mkdir -p ~/.config/nano && cp "$(./learn path nano 11)/.nanorc" ~/.config/nano/nanorc`

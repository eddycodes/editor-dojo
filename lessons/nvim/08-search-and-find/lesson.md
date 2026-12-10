# Neovim 8: search and find

## Search the file
- `/text` Enter: search forward, `?text`: search backward
- `n`: next match, `N`: previous match
- `*`: search for the word under the cursor (`#` backwards)

## Find on the current line
- `fx`: jump **to** the next `x` on the line, `Fx` backwards
- `tx`: jump **till** (just before) the next `x`
- `;`: repeat the last f/t, `,`: repeat backwards

These are motions, so `dt)` and `cf,` work too.

In this lesson the marker word is `TODO` (search with `/TODO`).

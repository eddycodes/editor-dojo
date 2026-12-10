# nano 3: cut and paste

- `^K`: cut the current line (repeat to cut more lines into the same clipboard)
- `^U`: paste (**u**ncut) what you cut, at the cursor
- `M-6`: copy the current line without cutting it
- Deleting a whole line in nano is just cutting it with `^K` (and never pasting it)

Paste inserts **above** the line the cursor is on, at the cursor position.

**Watch out:** pressing `^K` several times *in a row* adds every line to the same clipboard.
Moving the cursor between cuts starts a fresh clipboard.

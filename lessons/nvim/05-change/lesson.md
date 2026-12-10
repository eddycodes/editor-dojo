# Neovim 5: changing text

`c` (change) is `d` (delete) plus Insert mode in one step. It takes the same motions:

- `cw`: change to the end of the word
- `ciw`: change **i**nner **w**ord (the cursor can be anywhere in the word)
- `ci"`: change everything **inside** the quotes on this line
- `ct,`: change **t**ill the next `,`
- `C`: change to the end of the line

Type the new text, then `Esc`. Then `.` can repeat the whole change elsewhere.

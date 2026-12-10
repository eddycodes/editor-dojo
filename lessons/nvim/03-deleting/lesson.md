# Neovim 3: deleting

Deleting is an **operator** (`d`) plus a **motion** (where to delete to).
Once this clicks, you can combine them freely.

- `x`: delete the character under the cursor (`3x` = three of them)
- `dw`: delete to the start of the next **w**ord
- `de`: delete to the **e**nd of the word
- `dd`: delete the whole **line** (`3dd` = three lines)
- `D`: delete from the cursor to the end of the line (same as `d$`)

Deleted text isn't gone: it's in a register, ready to paste (lesson 6).

# Neovim 12: macros

A macro records your keystrokes and replays them.

- `qa`: start recording into register `a` (any letter works)
- ...do the edit **once**, ending with the cursor ready for the next line...
- `q`: stop recording
- `@a`: play it, `7@a`: play it 7 times, `@@`: replay the last macro

In the task, `<Esc>` means press the Esc key and `s` means delete the character and start Insert mode.
Moving with `0` and `f,` (not counted `l`s) makes the macro work on lines of any length.

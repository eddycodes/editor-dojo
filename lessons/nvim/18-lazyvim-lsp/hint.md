# Hint: Neovim 18 (LazyVim): LSP navigation and rename

- Nothing happens on `gd`? Wait a few seconds after opening: the server is starting
  (`:LspInfo` shows its status). Make sure `lua-language-server` is installed (`:Mason`).
- If the rename missed a use in the other file, fix the rest with `Space /` and `cw`.

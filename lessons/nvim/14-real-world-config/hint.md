# Hint: Neovim 14: real-world config editing

- `.env`: `/^APP_ENV` Enter (the `^` means *start of line*, which skips the TASK header), `f=`, `l`, `C`, type `production`, `Esc`.
- Uncomment: cursor on `#`, `2x` deletes `# `.
- `site.conf`: `:%s/example/shop/g` would also change the `<Directory>` line and the `.test`
  host the wrong way. Use `:s` on just the lines you need.

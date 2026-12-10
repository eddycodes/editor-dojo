# Neovim 16 (LazyVim): finding files

In a real project you rarely type file paths. With LazyVim:

- `Space Space`: fuzzy-find a file by name. Type a few letters (in any order); `Enter` opens it
- `Space f r`: recent files
- `Space ,`: switch between open buffers
- `Space e`: file explorer tree (`a` add, `d` delete, `r` rename)

Fuzzy means `invset` would match `invoice/settings.yml`, so type fewer letters than you think.

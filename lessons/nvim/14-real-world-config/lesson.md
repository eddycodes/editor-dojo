# Neovim 14: real-world config editing

Time to combine everything on files like the ones you edit at work: a Laravel `.env`
and an Apache virtual host.

Both files are open: `:bn` / `:bp` switch between them, `:ls` lists them.

Useful here: `/` to find a setting, `ciw` or `C` to change values, `x` to uncomment,
`:s/old/new/` for single-line replacements.

Note the `<Directory ...>` path stays `/srv/http/example/public`. Only the `DocumentRoot`
line changes. (On a real server you'd fix both; here it's a test of precision.)

# nano 10: real-world server config

nano is the editor you'll meet on servers (it's the default on Ubuntu). Two typical files:
a netplan network config and the SSH server config.

- Both files are open: `M-.` next file, `M-,` previous file
- `M-N` line numbers help with YAML indentation
- `^Q` / `^W` search backward / forward for a setting name

YAML is strict about indentation: items at the same level must line up exactly, with spaces.

#!/usr/bin/env python3
"""Solve the core lessons by typing keys into the real editor through a pseudo-terminal,
then run the real checker. Proves every exercise can be solved with the keys it teaches.

Usage: tests/solve.py [nvim|nano] [N ...]     (spoiler: this file is an answer key)
LazyVim lessons (nvim 15-18) depend on your own config and are not driven here.
"""
import os, pty, re, select, signal, struct, subprocess, sys, tempfile, termios, fcntl, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEARN = os.path.join(ROOT, "learn")
STATE = tempfile.mkdtemp(prefix="editor-dojo-solve-")
ENV = dict(os.environ, EDITOR_DOJO_HOME=STATE, TERM="xterm-256color", NO_COLOR="1")
SLOW = float(os.environ.get("SOLVE_SLOW", "1"))  # multiply key delays on slow machines (CI)

ESC, CR, BS = "\x1b", "\r", "\x7f"
UP, DOWN, RIGHT = "\x1b[A", "\x1b[B", "\x1b[C"


def ctrl(c):
    return chr(ord(c.upper()) & 0x1F)


def alt(c):
    return ESC + c


class Pause(float):
    pass


def lesson_dir(track, n):
    base = os.path.join(ROOT, "lessons", track)
    return os.path.join(base, next(d for d in sorted(os.listdir(base)) if d.startswith(f"{n:02d}-")))


def line_of(track, n, pattern, fname="practice.txt"):
    """1-based line number of the first line matching pattern in the start file."""
    with open(os.path.join(lesson_dir(track, n), "start", fname)) as f:
        for i, line in enumerate(f, 1):
            if re.search(pattern, line):
                return i
    raise LookupError(pattern)


def run(track, n, keys):
    d = lesson_dir(track, n)
    subprocess.run([LEARN, "reset", track, str(n)], env=ENV, check=True, capture_output=True)
    work = subprocess.run([LEARN, "path", track, str(n)], env=ENV, check=True,
                          capture_output=True, text=True).stdout.strip()
    meta = dict(l.split("=", 1) for l in open(os.path.join(d, "meta")).read().splitlines() if "=" in l)
    files = meta["open"].split()
    cmd = {"nvim-clean": ["nvim", "--clean"], "nano": ["nano", "--ignorercfiles"]}[meta["editor"]] + files

    pid, fd = pty.fork()
    if pid == 0:
        os.chdir(work)
        os.execvpe(cmd[0], cmd, ENV)
    fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", 40, 120, 0, 0))

    screen = bytearray()

    def drain(secs):
        end = time.time() + secs * SLOW
        while time.time() < end:
            r, _, _ = select.select([fd], [], [], 0.02)
            if r:
                try:
                    screen.extend(os.read(fd, 65536))
                except OSError:
                    return
                del screen[:-4000]

    drain(0.8)  # let the editor start
    for k in keys:
        if isinstance(k, Pause):
            drain(float(k))
            continue
        os.write(fd, k.encode())
        drain(0.25 if k == ESC else 0.08)
    # wait for exit
    for _ in range(100):
        done, _ = os.waitpid(pid, os.WNOHANG)
        if done:
            break
        drain(0.1)
    else:
        os.kill(pid, signal.SIGKILL)
        os.waitpid(pid, 0)
        text = re.sub(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b[()][0-9A-B]|\x1b[=>]", " ", screen.decode(errors="replace"))
        return False, "editor did not exit; last screen text:\n" + re.sub(r"\s+", " ", text)[-800:]
    res = subprocess.run([LEARN, "check", track, str(n)], env=ENV, capture_output=True, text=True)
    return res.returncode == 0, res.stdout.strip()


# ------------------------------------------------------------------ Neovim (core)
L = lambda n, pat, f="practice.txt": line_of("nvim", n, pat, f)
NVIM = {
    1: [f":{L(1, '^Say hello')+1}{CR}", "i", "I can edit in Neovim", ESC,
        f":{L(1, '^The quick')}{CR}" + "0", "A", " fox", ESC, f":wq{CR}"],
    2: [f":{L(2, '^The qwick')}{CR}" + "0", "w", "l", "ru", "w", "w", "w", "e", "rs",
        f":{L(2, '^Vim motions')}{CR}" + "0", "3w", "ll", "rs", f":wq{CR}"],
    3: [f":{L(3, '^Neovim is')}{CR}" + "0", "/really" + CR, "dw", f":{L(3, '^It makes')}{CR}" + "0", "$", "x", "x",
        f":{L(3, '^DELETE ME')}{CR}" + "0", "3dd", "f;", "D", f":wq{CR}"],
    4: [f":{L(4, '^So um')}{CR}" + "0", "w", "dw", "2w", ".", "2w", ".",
        f":{L(4, '^- item')}{CR}" + "0", "A;", ESC, "j", ".", "j", ".",
        f":{L(4, '^IMPORTANT')}{CR}" + "0", "dd", "u", ctrl("r"), "u", f":wq{CR}"],
    5: [f":{L(5, '^name')}{CR}" + "0", 'ci"Ada', ESC, f":{L(5, '^greeting')}{CR}" + "0", 'ci"Hello', ESC,
        f":{L(5, '^color')}{CR}" + "0", "/red" + CR, "ct,blue", ESC,
        f":{L(5, '^The cat')}{CR}" + "0", "w", "ciwdog", ESC, "/mat" + CR, "cwrug", ESC, f":wq{CR}"],
    6: [f":{L(6, '^3. three')}{CR}" + "0", "ddp", f":{L(6, '^-----')}{CR}" + "0", "yy", "jjj", "p", f":wq{CR}"],
    7: [f":set number{CR}", f":30{CR}", "0", "3w", "ciwok", ESC, f":20{CR}", "^", "ilocal ", ESC,
        "G", "$", "a END", ESC, "gg", f":wq{CR}"],
    8: ["/^TODO" + CR, "cwDONE", ESC, "n", ".", "n", ".", "/^a,b" + CR, "0", "f,", ";", ";", "D",
        "/^first foo" + CR, "w", "*", "cwbar", ESC, f":wq{CR}"],
    9: [f":%s/colour/color/g{CR}", "/^cat" + CR, f":s/cat/dog/{CR}",
        f":%s/apple/pear/gc{CR}", Pause(0.3), "n", "y", "n", "y", Pause(0.3), f":wq{CR}"],
    10: ["/^let a" + CR, "V", "jj", ">", "/^console" + CR, ctrl("v"), "jjj", "I// ", ESC,
         "/not really" + CR, "v", "e", "w", "e", "l", "d", f":wq{CR}"],
    11: ["/^DELETE" + CR, "dap", "/old_value" + CR, "ci(new_value", ESC,
         "/^<title>" + CR, "citEditor Dojo", ESC, "/cruel" + CR, "dat", f":wq{CR}"],
    12: ["/^alice" + CR, "qa", "0", "i- ", ESC, "f,", "s (", ESC, "A)", ESC, "j", "q", "7@a", f":wq{CR}"],
    13: [f":vs todo.txt{CR}", "yy", ctrl("w"), "l", "/^Copied" + CR, "p", ctrl("w"), "h",
         "gg", "f[", "l", "rx", f":wqa{CR}"],
    14: ["/^APP_ENV" + CR, "f=", "l", "Cproduction", ESC, "/^APP_DEBUG" + CR, "f=", "l", "Cfalse", ESC,
         "/^DB_DATABASE" + CR, "f=", "l", "Cshop", ESC, "/^# MAIL" + CR, "2x", f":w{CR}", f":bn{CR}",
         "/^    ServerName" + CR, f":s/example.test/shop.example.test/{CR}",
         "/^    DocumentRoot" + CR, f":s/example/shop/{CR}",
         "/AllowOverride None" + CR, "w", "cwAll", ESC, f":wqa{CR}"],
}

# ------------------------------------------------------------------ nano
N = lambda n, pat, f="practice.txt": line_of("nano", n, pat, f)
SAVE, EXIT = [ctrl("o"), CR], [ctrl("x")]
GOTO = lambda line: [ctrl("_"), f"{line}{CR}"]
NANO = {
    1: GOTO(N(1, "^Write here") + 1) + ["nano is easy"] + SAVE + EXIT,
    2: GOTO(25) + [ctrl("e")] + [BS] * 6 + ["ok", alt("/"), UP, ctrl("e"), " END", alt("\\")]
       + GOTO(15) + [ctrl("a"), "- "] + SAVE + EXIT,
    3: GOTO(N(3, "^3. deploy")) + [ctrl("k"), DOWN, ctrl("u")] + GOTO(N(3, "^junk$")) + [ctrl("k")]
       + GOTO(N(3, "^old: one") - 1) + [ctrl("k"), ctrl("k"), ctrl("k"), alt("/"), ctrl("u")] + SAVE + EXIT,
    4: [ctrl("w"), "FIXME" + CR, ctrl("k"), alt("w"), ctrl("k"), alt("w"), ctrl("k")] + SAVE + EXIT,
    5: [alt("\\"), ctrl("\\"), "colour" + CR, "color" + CR, Pause(0.2), "a", Pause(0.2),
        alt("\\"), ctrl("\\"), "apple" + CR, "pear" + CR, Pause(0.2), "n", "y", "n", "y", Pause(0.2)] + SAVE + EXIT,
    6: GOTO(N(6, "^function hello")) + [alt("a"), DOWN, DOWN, DOWN, alt("6"), alt("/"), ctrl("u")]
       + GOTO(N(6, "^This is not")) + [RIGHT] * 8 + [alt("a")] + [RIGHT] * 4 + [ctrl("k")] + SAVE + EXIT,
    7: GOTO(N(7, "^TEMP$")) + [ctrl("k"), alt("u"), alt("e")]
       + GOTO(N(7, "^version") - 1) + [ctrl("e"), BS, "2", UP, ctrl("e"), "zzz", alt("u")] + SAVE + EXIT,
    8: GOTO(N(8, "^listen")) + [alt("a"), DOWN, DOWN, ctrl("e"), alt("}"), alt("a")]
       + GOTO(N(8, "^debug on")) + [alt("3")] + SAVE + EXIT,
    9: [alt("/"), ctrl("r"), "footer.txt" + CR] + SAVE + [ctrl("o")] + [BS] * len("main.txt")
       + ["backup.txt" + CR, Pause(0.2), "y"] + EXIT,
    10: GOTO(N(10, r"^\s+dhcp4", "01-netcfg.yaml")) + [ctrl("d"), ctrl("d"), ctrl("w"), "changeme" + CR]
        + [ctrl("d")] * 8 + ["correct-horse"] + SAVE + [alt(".")]
        + GOTO(N(10, "^#Port", "sshd_config")) + [ctrl("d")]
        + GOTO(N(10, "^PermitRoot", "sshd_config")) + [ctrl("e"), BS * 3, "no"]
        + GOTO(N(10, "^PasswordAuth", "sshd_config")) + [ctrl("e"), BS * 3, "no"] + SAVE + EXIT + EXIT,
    11: [alt("/"), f"set linenumbers{CR}set autoindent{CR}set tabsize 4{CR}set tabstospaces"] + SAVE + EXIT,
}


def main():
    tracks = {"nvim": NVIM, "nano": NANO}
    want = sys.argv[1:]
    pick = [t for t in tracks if not want or want[0] == t]
    nums = [int(x) for x in want[1:]]
    bad = 0
    for t in pick:
        for n, keys in tracks[t].items():
            if nums and n not in nums:
                continue
            ok, out = run(t, n, keys)
            print(("PASS " if ok else "FAIL ") + f"{t} {n:02d}" + ("" if ok else "\n" + out))
            bad += not ok
    print(f"{'all solved' if not bad else f'{bad} failed'} (work copies in {STATE})")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

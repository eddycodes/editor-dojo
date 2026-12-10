#!/usr/bin/env bash
# Checks every lesson is well-formed and checkable:
#   - meta, lesson.md, hint.md, start/ and expected/ exist; the files it opens exist in start/
#   - the expected answer PASSES the checker, the untouched start FAILS it
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck source=learn  # path is relative to the repo root, where CI runs shellcheck
source "$ROOT/learn"
# shellcheck disable=SC2034 # read by compare() in learn
QUIET=1

fails=0 count=0
fail() { printf 'FAIL %s: %s\n' "$1" "$2"; fails=$((fails + 1)); }

for track in "${TRACKS[@]}"; do
  while read -r id; do
    dir="$LESSONS/$track/$id"; name="$track/$id"; count=$((count + 1))
    for f in meta lesson.md hint.md start expected; do
      [[ -e "$dir/$f" ]] || fail "$name" "missing $f"
    done
    case "$(meta "$dir" editor)" in nvim-clean | nvim | nano) ;; *) fail "$name" "bad editor in meta" ;; esac
    read -r -a files <<<"$(meta "$dir" open)"
    for f in "${files[@]}"; do
      [[ -f "$dir/start/$f" ]] || fail "$name" "opens $f, which is not in start/"
    done
    compare "$dir/expected" "$dir/expected" || fail "$name" "expected/ does not pass against itself"
    if compare "$dir/expected" "$dir/start"; then fail "$name" "start/ already passes: nothing to do"; fi
  done < <(lesson_ids "$track")
done

# An answer saved by nano (no final newline) or with trailing spaces must still pass.
tmp=$(mktemp -d)
cp -a "$LESSONS/nano/01-type-save-exit/expected/." "$tmp/"
printf '%s' "$(sed 's/$/  /' "$tmp/practice.txt")" >"$tmp/practice.txt"
compare "$LESSONS/nano/01-type-save-exit/expected" "$tmp" || fail "normalise" "trailing space / missing final newline not ignored"
rm -rf "$tmp"

echo "$count lessons checked, $fails problem(s)."
((fails == 0))

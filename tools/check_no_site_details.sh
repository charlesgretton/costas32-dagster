#!/bin/bash
# Scan the tracked text of a git checkout for hard-coded personal or temporary paths, and require every
# cluster job script to carry the YOUR_PROJECT placeholder.
#   exit 0  clean
#   exit 1  a finding (printed)
#   exit 2  the scan itself could not run: never reported as clean
# usage: check_no_site_details.sh [DIRECTORY]      (default: the repository this script is in)
set -uo pipefail
DIR=${1:-$(cd "$(dirname "$0")/.." && pwd)}
PATTERN='/home/[a-z][a-z0-9_]*/|/tmp/proc|/tmp/texbuild|/mnt/user-data'
scan_error(){ echo "SITE-DETAIL SCAN ERROR: $*" >&2; exit 2; }

[ -d "$DIR" ] || scan_error "$DIR is not a directory"
git -C "$DIR" rev-parse --is-inside-work-tree >/dev/null 2>&1 || scan_error "$DIR is not a git checkout"
n=$(git -C "$DIR" ls-files | wc -l) || scan_error "cannot list tracked files"
[ "$n" -gt 0 ] || scan_error "no tracked files to scan"

# git grep: 0 = match found, 1 = no match, anything else = error
hits=$(git -C "$DIR" grep -I -n -E "$PATTERN" -- . ':!.github' ':!mining/independent/README.md' ':!tools/check_no_site_details.sh')
st=$?
if [ $st -eq 0 ]; then echo "hard-coded path found:"; echo "$hits"; exit 1
elif [ $st -ne 1 ]; then scan_error "git grep exited with status $st"; fi

pbs=$(git -C "$DIR" ls-files -z -- '*.pbs' | tr '\0' '\n') || scan_error "cannot list job scripts"
bad=""
while IFS= read -r f; do
  [ -n "$f" ] || continue
  [ -r "$DIR/$f" ] || scan_error "cannot read $f"
  grep -q 'YOUR_PROJECT' "$DIR/$f"; st=$?          # grep: 0 = found, 1 = absent, anything else = error
  if [ $st -eq 1 ]; then bad+="$f"$'\n'; elif [ $st -ne 0 ]; then scan_error "grep failed on $f (status $st)"; fi
done <<< "$pbs"
if [ -n "$bad" ]; then echo "job scripts without the YOUR_PROJECT placeholder:"; printf '%s' "$bad"; exit 1; fi

echo "SITE-DETAIL SCAN PASS: $n tracked files, $(printf '%s\n' "$pbs" | grep -c . || true) job scripts"

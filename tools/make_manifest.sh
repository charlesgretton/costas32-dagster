#!/bin/bash
# Write MANIFEST.sha256 atomically and fail closed.
# The file list and the new manifest are built in temporary files; every command is checked; the
# manifest is replaced by rename only when all of them succeeded and the list is not empty. On any
# failure the existing manifest is left exactly as it was.
# MANIFEST_LISTER overrides the command that prints the NUL-separated file list (used by the tests).
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=${MANIFEST_OUT:-MANIFEST.sha256}
CXX=${CXX:-g++}
LISTER=${MANIFEST_LISTER:-python3 tools/manifest_files.py}
lst=$(mktemp "$OUT.list.XXXXXX"); new=$(mktemp "$OUT.new.XXXXXX")
trap 'rm -f "$lst" "$new"' EXIT

$LISTER > "$lst" || { echo "manifest: file enumeration failed; $OUT left unchanged" >&2; exit 1; }
[ -s "$lst" ] || { echo "manifest: file enumeration produced no paths; $OUT left unchanged" >&2; exit 1; }
count=$(tr -cd '\0' < "$lst" | wc -c)

{
  echo "# costas32 manifest"
  echo "# version: $(cat VERSION)"
  echo "# generated: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "# compiler: $("$CXX" --version | head -1)"
  echo "# python:   $(python3 --version)"
  echo "# platform: $(uname -srm)"
} > "$new"
xargs -0 sha256sum < "$lst" >> "$new" || { echo "manifest: hashing failed; $OUT left unchanged" >&2; exit 1; }

hashed=$(grep -c '^[0-9a-f]\{64\}  ' "$new" || true)
[ "$hashed" = "$count" ] || { echo "manifest: listed $count files but hashed $hashed; $OUT left unchanged" >&2; exit 1; }

mv "$new" "$OUT"
echo "wrote $OUT ($hashed files)"

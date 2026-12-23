#!/usr/bin/env python3
"""Print, NUL-separated and sorted, the files the top-level manifest must list.

In a git checkout these are the tracked files, so built binaries and caches never enter the
manifest. In an unpacked archive they are every file in the tree (run `make clean` first).
Symbolic links are skipped: their targets are listed under their own paths. Nested manifests
belong to self-contained sub-bundles and are verified inside those bundles."""
import os, subprocess, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SELF = {'MANIFEST.sha256', 'gpu_experiment/MANIFEST.sha256'}
EXCL = {'.git', '__pycache__', '.DS_Store'}

def files():
    try:
        out = subprocess.run(['git', '-C', R, 'ls-files', '-z'], capture_output=True, check=True).stdout.decode()
        found = [p for p in out.split('\0') if p]
    except Exception:
        found = []
    if not found:
        for r, ds, fs in os.walk(R):
            ds[:] = [d for d in ds if d not in EXCL]
            for f in fs:
                if f in EXCL or f.endswith(('.o', '.pyc')):
                    continue
                found.append(os.path.relpath(os.path.join(r, f), R))
    return sorted(p for p in found if p not in SELF and not os.path.islink(os.path.join(R, p)))

if __name__ == '__main__':
    sys.stdout.write(''.join('./' + p + '\0' for p in files()))

"""Fail-closed access to the two helper binaries the mining scripts depend on.

`listall exact N` prints every Costas array of order N, one per line, then a summary line
`exact n=N nodes=... solutions=K ...`. The scripts use its output as GROUND TRUTH: a prefix is called
dead when no listed array contains it. A truncated listing would therefore turn live prefixes into
dead ones without any visible error, so `costas_arrays` accepts the output only if

  - the process exits with status 0,
  - the summary line is present and its count equals the number of rows read,
  - at least one array was read, and every row is a permutation of 0..N-1,
  - at the orders whose census is recorded in this repository, the count equals the census.

`subtree N r0 r1 ...` prints one integer, the number of search nodes below a prefix; `subtree_nodes`
requires status 0 and exactly that.

`make tools-c` builds both into build/. COSTAS_LISTALL and COSTAS_SUBTREE override the paths."""
import os, re, subprocess

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTALL = os.environ.get('COSTAS_LISTALL') or os.path.join(_ROOT, 'build', 'ordering', 'listall')
SUBTREE = os.environ.get('COSTAS_SUBTREE') or os.path.join(_ROOT, 'build', 'learnt', 'subtree')

# Numbers of Costas arrays at orders whose complete list is checked in this repository
# (catalogues/cat11-13.txt; ordering/sym_vs_fast.txt; mining/boundary_lift_13_15.txt).
CENSUS = {11: 4368, 12: 7852, 13: 12828, 14: 17252, 15: 19612}


class EnumeratorError(RuntimeError):
    pass


def _run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True)
    except OSError as e:
        raise EnumeratorError(f"cannot run {cmd[0]}: {e}. Build the helpers with `make tools-c`.") from e
    if r.returncode != 0:
        raise EnumeratorError(f"{' '.join(cmd)} exited with status {r.returncode}; its output is not used. "
                              f"stderr: {r.stderr.strip()[:200]}")
    return r.stdout


def costas_arrays(n):
    """Every Costas array of order n, as tuples. Raises EnumeratorError unless the listing is complete."""
    cmd = [LISTALL, 'exact', str(n)]
    out = _run(cmd).splitlines()
    rows = [tuple(map(int, l.split(','))) for l in out if ',' in l]
    summary = [l for l in out if l.startswith('exact ')]
    m = re.search(r'\bn=(\d+)\b.*\bsolutions=(\d+)\b', summary[-1]) if summary else None
    if not m:
        raise EnumeratorError(f"{' '.join(cmd)}: no summary line; the listing may be truncated")
    if int(m.group(1)) != n or int(m.group(2)) != len(rows):
        raise EnumeratorError(f"{' '.join(cmd)}: summary says n={m.group(1)}, {m.group(2)} arrays; read {len(rows)} at n={n}")
    if not rows:
        raise EnumeratorError(f"{' '.join(cmd)}: no arrays listed")
    want = list(range(n))
    for p in rows:
        if sorted(p) != want:
            raise EnumeratorError(f"{' '.join(cmd)}: row {p} is not a permutation of 0..{n-1}")
    if len(set(rows)) != len(rows):
        raise EnumeratorError(f"{' '.join(cmd)}: duplicate rows")
    if n in CENSUS and len(rows) != CENSUS[n]:
        raise EnumeratorError(f"{' '.join(cmd)}: {len(rows)} arrays, but the order-{n} census has {CENSUS[n]}")
    return rows


def subtree_nodes(n, rows):
    """Number of native search nodes below the prefix with the given rows in columns 0..len(rows)-1."""
    cmd = [SUBTREE, str(n)] + [str(r) for r in rows]
    out = _run(cmd).strip()
    if not re.fullmatch(r'\d+', out):
        raise EnumeratorError(f"{' '.join(cmd)}: expected one integer, got {out[:80]!r}")
    return int(out)

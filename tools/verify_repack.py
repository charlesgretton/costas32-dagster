#!/usr/bin/env python3
"""Check that the repacked archives of mining/independent/ contain exactly what the originals did,
less compiled Python caches.

Release 2.0 repacked seven archives to drop __pycache__ directories and .pyc files and renamed them.
This script makes the claim "otherwise as produced" checkable. For each archive it reads the original
from git history (the commit named in REPACK_PROVENANCE.json), lists every regular member of both with
its SHA-256, and requires:

  - every member of the original that is not a cache file is in the repacked archive, same path, same hash;
  - every member dropped is a cache file (a path with a __pycache__ component, or ending in .pyc);
  - the repacked archive has no member the original lacks;
  - both archives, and every member hash, equal the values recorded in REPACK_PROVENANCE.json.

Usage:  tools/verify_repack.py            verify against the recorded provenance
        tools/verify_repack.py --write    recompute and rewrite the provenance file
Needs the original commit in the local git history (a full clone, not a shallow one)."""
import hashlib, io, json, os, subprocess, sys, tarfile

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
D = 'mining/independent'
PROV = os.path.join(R, D, 'REPACK_PROVENANCE.json')
ORIGIN_COMMIT = '49058be0939654ec7903f4f70192b9a2e18c7a36'
PAIRS = [('independent_costas_dyadic_labelled_tar.gz', 'independent_costas_dyadic_labelled.tar.gz'),
         ('independent_costas_lp_assessment_tar.gz', 'independent_costas_lp_assessment.tar.gz'),
         ('independent_costas_lp_assessment_v2_tar.gz', 'independent_costas_lp_assessment_v2.tar.gz'),
         ('independent_costas_overlapping_windows_tar.gz', 'independent_costas_overlapping_windows.tar.gz'),
         ('independent_costas_paired_hierarchy_tar.gz', 'independent_costas_paired_hierarchy.tar.gz'),
         ('independent_costas_triple_assessment_tar.gz', 'independent_costas_triple_assessment.tar.gz'),
         ('midpoint_programme_TTTHING.tar.gz', 'midpoint_programme.tar.gz')]


def is_cache(path):
    return '__pycache__' in path.split('/') or path.endswith('.pyc')


def members(blob):
    """{normalised path: sha256} for regular files; any other member type except directories is an error."""
    out = {}
    with tarfile.open(fileobj=io.BytesIO(blob), mode='r:gz') as t:
        for m in t:
            p = m.name[2:] if m.name.startswith('./') else m.name
            if m.isdir():
                continue
            if not m.isfile():
                sys.exit(f"REPACK CHECK FAIL: {p} is neither a regular file nor a directory")
            if p in out:
                sys.exit(f"REPACK CHECK FAIL: duplicate member {p}")
            out[p] = hashlib.sha256(t.extractfile(m).read()).hexdigest()
    return out


def original(name):
    r = subprocess.run(['git', '-C', R, 'show', f'{ORIGIN_COMMIT}:{D}/{name}'], capture_output=True)
    if r.returncode:
        sys.exit(f"REPACK CHECK FAIL: cannot read {D}/{name} at commit {ORIGIN_COMMIT[:12]} from git history "
                 f"(a shallow clone? run `git fetch --unshallow`): {r.stderr.decode().strip()[:120]}")
    return r.stdout


def compute():
    rec = {"description": "Member-by-member comparison of the archives of mining/independent/ before and after the "
                          "repacking of release 2.0. Written and checked by tools/verify_repack.py.",
           "original_commit": ORIGIN_COMMIT, "archives": []}
    for old, new in PAIRS:
        ob = original(old); nb = open(os.path.join(R, D, new), 'rb').read()
        om, nm = members(ob), members(nb)
        dropped = sorted(p for p in om if p not in nm)
        added = sorted(p for p in nm if p not in om)
        changed = sorted(p for p in om if p in nm and om[p] != nm[p])
        not_cache = [p for p in dropped if not is_cache(p)]
        kept_cache = [p for p in nm if is_cache(p)]
        if added: sys.exit(f"REPACK CHECK FAIL: {new} has members the original lacks: {added[:5]}")
        if changed: sys.exit(f"REPACK CHECK FAIL: {new} has members whose content differs: {changed[:5]}")
        if not_cache: sys.exit(f"REPACK CHECK FAIL: {new} dropped members that are not cache files: {not_cache[:5]}")
        if kept_cache: sys.exit(f"REPACK CHECK FAIL: {new} still holds cache files: {kept_cache[:5]}")
        rec["archives"].append({"original_name": old, "original_sha256": hashlib.sha256(ob).hexdigest(),
                                "original_members": len(om), "repacked_name": new,
                                "repacked_sha256": hashlib.sha256(nb).hexdigest(), "repacked_members": len(nm),
                                "dropped_cache_files": dropped,
                                "members": {p: nm[p] for p in sorted(nm)}})
    return rec


if __name__ == '__main__':
    rec = compute()
    text = json.dumps(rec, indent=1) + "\n"
    if '--write' in sys.argv:
        open(PROV, 'w').write(text); print("wrote", os.path.relpath(PROV, R))
    elif not os.path.exists(PROV) or open(PROV).read() != text:
        sys.exit("REPACK CHECK FAIL: REPACK_PROVENANCE.json does not match what the archives contain")
    for a in rec["archives"]:
        print(f"{a['repacked_name']}: {a['repacked_members']} of {a['original_members']} members identical by path and "
              f"SHA-256; {len(a['dropped_cache_files'])} cache files dropped")
    print("REPACK CHECK PASS")

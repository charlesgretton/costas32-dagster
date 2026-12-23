#!/bin/bash
# Regression tests for the release gates themselves: each gate is made to fail and must fail closed.
# Run from anywhere: `make test-gates`. Tracked files are restored on exit, whatever happens.
set -uo pipefail
R=$(cd "$(dirname "$0")/.." && pwd); cd "$R"
T=$(mktemp -d); pass=0
RESTORE=()                                   # "backup:original" pairs
cleanup(){ for pr in "${RESTORE[@]:-}"; do [ -n "$pr" ] && cp -p "${pr%%:*}" "${pr#*:}"; done; rm -rf "$T"; }
trap cleanup EXIT
keep(){ local b="$T/$(echo "$1" | tr / _).orig"; cp -p "$1" "$b"; RESTORE+=("$b:$1"); }
sha(){ sha256sum "$1" | cut -d' ' -f1; }
ok(){ echo "ok   - $1"; pass=$((pass+1)); }
die(){ echo "FAIL - $1"; exit 1; }
must_fail(){ local what=$1; shift; if "$@" >"$T/out" 2>&1; then cat "$T/out"; die "$what: command succeeded but must fail"; fi; }

echo "== manifest generation fails closed"
keep MANIFEST.sha256; before=$(sha MANIFEST.sha256)
must_fail "lister exits nonzero" env MANIFEST_LISTER=false tools/make_manifest.sh
[ "$(sha MANIFEST.sha256)" = "$before" ] || die "manifest changed after the lister failed"
ok "lister exits nonzero before emitting paths: target fails, old manifest intact"
cat > "$T/partial.sh" <<'X'
#!/bin/bash
printf './VERSION\0'; exit 1
X
chmod +x "$T/partial.sh"
must_fail "lister emits one path then fails" env MANIFEST_LISTER="$T/partial.sh" tools/make_manifest.sh
[ "$(sha MANIFEST.sha256)" = "$before" ] || die "manifest changed after a partial listing"
ok "lister emits one path then exits 1: target fails, old manifest intact"
must_fail "lister emits nothing" env MANIFEST_LISTER=true tools/make_manifest.sh
[ "$(sha MANIFEST.sha256)" = "$before" ] || die "manifest changed after an empty listing"
ok "lister succeeds with no paths: target fails, old manifest intact"
cat > "$T/missing.sh" <<'X'
#!/bin/bash
printf './VERSION\0./no/such/file\0'
X
chmod +x "$T/missing.sh"
must_fail "listed file cannot be hashed" env MANIFEST_LISTER="$T/missing.sh" tools/make_manifest.sh
[ "$(sha MANIFEST.sha256)" = "$before" ] || die "manifest changed after a hashing failure"
ok "a listed file is missing: target fails, old manifest intact"
ls MANIFEST.sha256.list.* MANIFEST.sha256.new.* >/dev/null 2>&1 && die "temporary files left behind"
ok "no temporary files left behind"

echo "== proceedings-check never writes to the tracked LaTeX"
P=proceedings/costas32_proceedings.tex
make --no-print-directory proceedings-check >"$T/out" 2>&1 || { cat "$T/out"; die "proceedings-check fails on the unmodified tree"; }
ok "unmodified tree passes"
keep proceedings/conclusions.tex; keep "$P"
printf '\n%% deliberate source change made by tools/test_gates.sh\nDELIBERATE DRIFT.\n' >> proceedings/conclusions.tex
tex_before=$(sha "$P")
for attempt in first second; do
  must_fail "$attempt check after a source change" make --no-print-directory proceedings-check
  [ "$(sha "$P")" = "$tex_before" ] || die "$attempt check modified the tracked LaTeX"
done
ok "a source change fails two successive checks; tracked LaTeX identical byte for byte"
printf 'local edit\n' >> "$P"; edited=$(sha "$P")
must_fail "check with a locally edited LaTeX file" make --no-print-directory proceedings-check
[ "$(sha "$P")" = "$edited" ] || die "check overwrote a local edit of the tracked LaTeX"
ok "a local edit of the tracked LaTeX is reported and preserved"
cp -p "$T/proceedings_conclusions.tex.orig" proceedings/conclusions.tex; cp -p "$T/$(echo "$P" | tr / _).orig" "$P"
make --no-print-directory proceedings-check >"$T/out" 2>&1 || { cat "$T/out"; die "proceedings-check fails after restoring the sources"; }
ok "restored tree passes again"

echo "== mining scripts reject an incomplete enumeration"
REAL="$R/build/ordering/listall"; [ -x "$REAL" ] || die "build/ordering/listall missing: run make tools-c"
mk(){ printf '#!/bin/bash\n%s\n' "$2" > "$T/$1"; chmod +x "$T/$1"; }
mk one_row_exit1   "\"$REAL\" exact \"\$2\" | head -1; exit 1"          # one valid row, then failure
mk truncated_exit0 "\"$REAL\" exact \"\$2\" | head -5; exit 0"          # valid prefix, no summary, status 0
mk short_summary   "\"$REAL\" exact \"\$2\" | sed 2d"                   # summary present, one row missing
mk empty_exit0     "exit 0"
mk wrong_order     "\"$REAL\" exact 11"                                 # complete listing of another order
helper(){ COSTAS_LISTALL="$1" python3 -c "import sys; sys.path.insert(0,'$R/mining'); import costas_bins; costas_bins.costas_arrays(12)"; }
helper "$REAL" >"$T/out" 2>&1 || { cat "$T/out"; die "helper rejects the real enumerator"; }
ok "real enumerator accepted at order 12"
for f in one_row_exit1 truncated_exit0 short_summary empty_exit0 wrong_order; do
  must_fail "helper with $f" helper "$T/$f"
  grep -q EnumeratorError "$T/out" || { cat "$T/out"; die "helper with $f failed for another reason"; }
  ok "helper rejects $f"
done
mk sub_exit1 "echo 123; exit 1"; mk sub_garbage "echo 12x"
for f in sub_exit1 sub_garbage; do
  must_fail "subtree helper with $f" env COSTAS_SUBTREE="$T/$f" python3 -c "import sys; sys.path.insert(0,'$R/mining'); import costas_bins; costas_bins.subtree_nodes(12,[0,2])"
  grep -q EnumeratorError "$T/out" || { cat "$T/out"; die "subtree helper with $f failed for another reason"; }
  ok "subtree helper rejects $f"
done
if git -C "$R" grep -n -E "subprocess.*(listall|subtree)|COSTAS_(LISTALL|SUBTREE)" -- 'mining/*.py' ':!mining/costas_bins.py' >"$T/out"; then
  cat "$T/out"; die "a mining script calls an enumerator without going through costas_bins"; fi
ok "no mining script calls an enumerator except through costas_bins"
# The scripts themselves, with the enumerator that prints one valid row and exits 1. They need the
# packages of requirements.txt; without them this part is skipped unless COSTAS_REQUIRE_FULL=1.
printf '0 1 2 3 4 5\n' > "$T/prefixes.txt"
run_script(){ ( cd "$T" && COSTAS_LISTALL="$T/one_row_exit1" timeout 120 python3 "$@" ); }
for spec in "mining/threshold.py 12 6 1 1 1 $T/thr_out.jsonl" "mining/controls.py 12 5 2 1" "mining/boundary_lift.py" "mining/triples.py" "mining/midpoint/null_test.py 12 6 10 $T/prefixes.txt"; do
  set -- $spec; script=$1; shift
  if run_script "$R/$script" "$@" >"$T/out" 2>&1; then cat "$T/out"; die "$script succeeded with a failing enumerator"; fi
  if grep -q EnumeratorError "$T/out"; then ok "$script stops on a failing enumerator"
  elif grep -q -E "ModuleNotFoundError|ImportError" "$T/out" && [ "${COSTAS_REQUIRE_FULL:-0}" != 1 ]; then
    echo "skip - $script (packages of requirements.txt not installed)"
  else cat "$T/out"; die "$script failed for another reason"; fi
done

echo "== registry gate cannot be skipped"
python3 tools/check_status.py >"$T/out" 2>&1 || { cat "$T/out"; die "registry check fails on the unmodified tree"; }
ok "unmodified registry passes"
mutate(){ python3 - "$R/proofs/STATUS.json" "$T/status_$1.json" "$2" <<'PY'
import json,sys
d=json.load(open(sys.argv[1])); exec(sys.argv[3]); json.dump(d,open(sys.argv[2],'w'),indent=1)
PY
}
gate_rejects(){   # name, mutation, text the failure must mention
  mutate "$1" "$2"
  must_fail "registry with $1" env COSTAS_STATUS_JSON="$T/status_$1.json" python3 tools/check_status.py
  grep -q "$3" "$T/out" || { cat "$T/out"; die "registry with $1: failed, but not for the expected reason ($3)"; }
  ok "registry with $1 is rejected"
}
gate_rejects "the proceedings_claims key deleted" "del d['proceedings_claims']"            "proceedings_claims is missing or empty"
gate_rejects "proceedings_claims set to an empty list" "d['proceedings_claims']=[]"        "proceedings_claims is missing or empty"
gate_rejects "one claim removed and the summary adjusted" "d['proceedings_claims'].pop(); d['summary']['proceedings_claims']['total']-=1" "fewer than"
gate_rejects "a basis file renamed away" "d['proceedings_claims'][0]['basis'][0]['path']+='.gone'" "missing basis"
gate_rejects "a pinned hash altered" "d['proceedings_claims'][0]['basis'][0]['sha256_16']='0'*16" "hash drift"
gate_rejects "a claim statement edited without regenerating the table" "d['proceedings_claims'][3]['statement']+=' (edited)'" "PROCEEDINGS_CLAIMS.md does not match"
gate_rejects "an unrecorded output not flagged as a gap" "[c for c in d['proceedings_claims'] if c['recorded']=='no'][0]['note']='fine'" "must be flagged as a GAP"

echo "== site-detail scan: clean, finding and scan error are three different outcomes"
SCAN="$R/tools/check_no_site_details.sh"
expect_rc(){ local want=$1 what=$2; shift 2; "$@" >"$T/out" 2>&1; local got=$?
  [ "$got" = "$want" ] || { cat "$T/out"; die "$what: exit status $got, expected $want"; }; ok "$what: exit $want"; }
newrepo(){ rm -rf "$T/repo"; mkdir -p "$T/repo"; git -C "$T/repo" init -q; printf 'clean text\n' > "$T/repo/a.txt"
  printf '#PBS -P YOUR_PROJECT\n' > "$T/repo/job.pbs"; git -C "$T/repo" add -A; }
HOMEPATH="/ho""me/someuser/data"            # assembled here so that this file holds no such path itself
expect_rc 0 "the repository itself" "$SCAN"
newrepo; expect_rc 0 "a clean tree" "$SCAN" "$T/repo"
newrepo; printf 'see %s\n' "$HOMEPATH" > "$T/repo/b.txt"; git -C "$T/repo" add -A
expect_rc 1 "an injected personal path" "$SCAN" "$T/repo"
grep -q "b.txt" "$T/out" || die "the injected path was not reported"
newrepo; printf '#PBS -P abc123\n' > "$T/repo/other.pbs"; git -C "$T/repo" add -A
expect_rc 1 "a job script without the placeholder" "$SCAN" "$T/repo"
grep -q "other.pbs" "$T/out" || die "the job script was not reported"
mkdir -p "$T/notgit"; printf 'x\n' > "$T/notgit/a.txt"
expect_rc 2 "a directory that is not a git checkout" "$SCAN" "$T/notgit"
rm -rf "$T/empty"; mkdir -p "$T/empty"; git -C "$T/empty" init -q
expect_rc 2 "a checkout with no tracked files" "$SCAN" "$T/empty"
# a scan that errors: a git whose grep subcommand fails with status 2
REALGIT=$(command -v git); mkdir -p "$T/bin"
printf '#!/bin/bash\nfor a in "$@"; do [ "$a" = grep ] && { echo "fatal: simulated failure" >&2; exit 2; }; done\nexec "%s" "$@"\n' "$REALGIT" > "$T/bin/git"; chmod +x "$T/bin/git"
newrepo; expect_rc 2 "a scan whose git grep fails" env PATH="$T/bin:$PATH" "$SCAN" "$T/repo"
newrepo; printf 'see %s\n' "$HOMEPATH" > "$T/repo/b.txt"; git -C "$T/repo" add -A
expect_rc 2 "a failing scan over a dirty tree (never reported clean)" env PATH="$T/bin:$PATH" "$SCAN" "$T/repo"

echo "== rung engine refuses a catalogue it cannot use"
RUNGBIN="$R/rung/costas_rung"; [ -x "$RUNGBIN" ] || die "rung/costas_rung missing: run make"
: > "$T/cat_empty.txt"
tr ' ' ',' < "$R/catalogues/cat30_generated664.txt" > "$T/cat_commas.txt"
{ head -5 "$R/catalogues/cat30_generated664.txt"; echo "1 2 3"; } > "$T/cat_shortline.txt"
head -c 300 "$R/catalogues/cat30_generated664.txt" > "$T/cat_cut.txt"
# the case from review: two arrays on one line joined by a comma; the first 30 integers parse
head -n 2 "$R/catalogues/cat30_generated664.txt" | paste -sd, > "$T/cat_two_joined_by_comma.txt"
head -n 2 "$R/catalogues/cat30_generated664.txt" | paste -sd' ' > "$T/cat_two_joined_by_space.txt"
{ head -3 "$R/catalogues/cat30_generated664.txt"; printf '%s G3\n' "$(sed -n 4p "$R/catalogues/cat30_generated664.txt")"; } > "$T/cat_trailing_label.txt"
{ head -3 "$R/catalogues/cat30_generated664.txt"; printf '%s;\n' "$(sed -n 4p "$R/catalogues/cat30_generated664.txt")"; } > "$T/cat_trailing_garbage.txt"
for c in cat_empty cat_commas cat_shortline cat_cut cat_two_joined_by_comma cat_two_joined_by_space cat_trailing_label cat_trailing_garbage; do
  must_fail "sweep over $c" "$RUNGBIN" run 30 "$T/$c.txt" 0 1 --full
  grep -q "STATUS EXHAUSTED" "$T/out" && die "sweep over $c printed STATUS EXHAUSTED"
  ok "sweep over $c: refused, no EXHAUSTED verdict"
done
must_fail "sweep over a missing file" "$RUNGBIN" run 30 "$T/no_such_file.txt" 0 1 --full
ok "sweep over a missing catalogue file: refused"
# the supported syntax must still load: comment lines, blank lines, trailing comments, tabs
{ echo "# a comment line"; echo; head -n 664 "$R/catalogues/cat30_generated664.txt" | sed '1s/$/   # trailing comment/; 2s/ /\t/g'; } > "$T/cat_commented.txt"
"$RUNGBIN" run 30 "$T/cat_commented.txt" 0 664 >"$T/out" 2>&1 || { cat "$T/out"; die "a catalogue with comments and tabs was refused"; }
grep -q "^CATALOGUE order=30 entries=664 distinct=664 d4_orbits=85" "$T/out" || { cat "$T/out"; die "a catalogue with comments and tabs lost entries"; }
ok "comments, blank lines and tabs are accepted: all 664 entries loaded"

# -- further gate tests are appended below by later changes --

echo "GATE TESTS PASS ($pass checks)"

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

# -- further gate tests are appended below by later changes --

echo "GATE TESTS PASS ($pass checks)"

#!/bin/bash
# Self-test for the tools behind Papers 2, 8, 9 and 10 that `make selftest` did not cover:
# estimate/, ordering/, abc/, learnt/, discovery/ and symmetric/campaign32/.
# Every check compares exact integers: node counts, solution counts and class counts must agree
# between independent implementations, with the recorded result files, and with published counts.
# usage: tools/selftest_papers9_10.sh BUILD_DIR      (binaries are built by `make tools-c`)
set -euo pipefail
B=${1:?usage: selftest_papers9_10.sh BUILD_DIR}; R=$(cd "$(dirname "$0")/.." && pwd)
fail(){ echo "SELFTEST FAIL: $*"; exit 1; }
field(){ sed -n "s/.*[ ]$1=\([0-9]*\).*/\1/p" <<<"$2"; }     # field NAME "line"

# Published counts (OEIS A008404 and the equivalence-class counts of the enumeration literature)
declare -A ARRAYS=([10]=2160 [11]=4368 [12]=7852) CLASSES=([10]=277 [11]=555 [12]=990)

echo "== left-to-right tree: four implementations and the recorded results"
for n in 10 11 12; do
  ref=$(grep "^exact n=$n nodes=[0-9]* solutions=" "$R/ordering/sym_vs_fast.txt") || fail "no recorded line for n=$n"
  rn=$(field nodes "$ref"); rs=$(field solutions "$ref")
  for t in "estimate/costas_tree exact" "ordering/fast exact" "ordering/fast_halflag exact"; do
    out=$("$B"/$t $n); [ "$(field nodes "$out")" = "$rn" ] && [ "$(field solutions "$out")" = "$rs" ] \
      || fail "$t n=$n: got '$out', recorded nodes=$rn solutions=$rs"
  done
  [ "$("$B/learnt/subtree" $n)" = "$rn" ] || fail "learnt/subtree n=$n disagrees with nodes=$rn"
  echo "order $n: nodes=$rn solutions=$rs  (costas_tree, fast, fast_halflag, subtree agree)"
done

echo "== catalogue cross-check: the listed arrays are the published census"
for n in 11 12; do
  c=$(grep -c . "$R/catalogues/cat$n.txt"); [ "$c" = "${ARRAYS[$n]}" ] || fail "cat$n.txt has $c arrays, published ${ARRAYS[$n]}"
done
echo "cat11, cat12 sizes match the published counts"

echo "== symmetry-pruned search: class counts against the literature and the half-lag variant"
for n in 10 11 12; do
  ref=$(grep "^exact n=$n nodes=[0-9]* classes=" "$R/ordering/sym_vs_fast.txt"); rn=$(field nodes "$ref")
  for t in sym halflag frontier; do
    out=$("$B/ordering/$t" exact $n | head -1)
    [ "$(field classes "$out")" = "${CLASSES[$n]}" ] || fail "ordering/$t n=$n: classes $(field classes "$out"), published ${CLASSES[$n]}"
    [ "$(field nodes "$out")" = "$rn" ] || fail "ordering/$t n=$n: nodes $(field nodes "$out"), recorded $rn"
  done
  echo "order $n: classes=${CLASSES[$n]} nodes=$rn  (sym, halflag, frontier agree)"
done

echo "== column orders: every mode against the recorded table"
# Solution counts differ between modes at odd n by design: the symmetry cut is on the first PLACED column.
for n in 10 11 12; do for m in l2r outin midout mrv; do
  ref=$(grep "^$m n=$n " "$R/ordering/results_10_14.txt"); out=$("$B/ordering/orders" $m $n)
  [ "${out% seconds=*}" = "${ref% seconds=*}" ] || fail "ordering/orders $m $n: got '$out', recorded '$ref'"
done; done
echo "orders 10-12, four modes: nodes and solutions equal the recorded table"

echo "== consistency levels must not change the solution set size"
for n in 10 11; do
  want=$(field solutions "$("$B/ordering/fast" exact $n)")
  for mode in 0 1 2; do got=$(field solutions "$("$B/ordering/binac" $mode $n)")
    [ "$got" = "$want" ] || fail "ordering/binac mode $mode n=$n: $got solutions, expected $want"; done
done
echo "binac modes 0, 1, 2 keep every solution at orders 10 and 11"

echo "== A/B/C engine against its validation record"
for n in 8 9 10 11; do
  want=$(sed -n "s/^order $n  config A  solutions \([0-9]*\) .*/\1/p" "$R/abc/VALIDATION.txt")
  for cfg in A B C; do got=$(field solutions "$("$B/abc/abc" $cfg $n full)")
    [ "$got" = "$want" ] || fail "abc $cfg n=$n: $got solutions, validation record says $want"; done
done
echo "abc A, B, C: solution counts equal the validation record at orders 8-11"

echo "== landscape around N32"
out=$("$B/discovery/landscape")
# 1. the whole output must equal the recorded run (every count and minimum of every neighbourhood)
diff <(echo "$out") "$R/discovery/landscape_N32.txt" >/dev/null || { diff <(echo "$out") "$R/discovery/landscape_N32.txt" | head; fail "discovery/landscape: output differs from discovery/landscape_N32.txt"; }
# 2. each bound of claim P2-1, asserted on its own so that a wrong recorded file cannot hide a change
grep -q "^seed N32: delta_m = 2$" <<<"$out" || fail "discovery/landscape: seed defect is not 2"
[ "$(grep -c "collision pair" <<<"$out")" = 4 ] || fail "discovery/landscape: expected the four pairs of one parallelogram"
line(){ grep "^$1 " <<<"$out" | sed "s/^$1 *//" | tr -s ' '; }      # "<states> states min delta_m <m> states with delta_m 0/1/2: a / b / c"
expect(){ local got; got=$(line "$1"); [ "$got" = "$2" ] || fail "discovery/landscape: '$1' gives '$got', expected '$2'"; }
expect "one swap"                 "496 states min delta_m 6 states with delta_m 0/1/2: 0 / 0 / 0"
expect "two swaps"                "122760 states min delta_m 6 states with delta_m 0/1/2: 0 / 0 / 0"
expect "three-cycles"             "9920 states min delta_m 6 states with delta_m 0/1/2: 0 / 0 / 0"
expect "block relocations"        "10912 states min delta_m 6 states with delta_m 0/1/2: 0 / 0 / 0"
expect "block reversals"          "496 states min delta_m 2 states with delta_m 0/1/2: 0 / 0 / 1"
expect "kernel K0 rearrangements" "24 states min delta_m 2 states with delta_m 0/1/2: 0 / 0 / 1"
expect "K0 plus one dot"          "3360 states min delta_m 2 states with delta_m 0/1/2: 0 / 0 / 28"
echo "N32 has defect 2 (one parallelogram); minimum defect 6 over 496 swaps, 122,760 pairs of distinct swaps,"
echo "9,920 three-cycles and 10,912 block relocations; defect 2 recurs only at the full reversal and the identity"

echo "== order-30 catalogue: generated set, reported census, two-point sweep"
python3 "$R/tools/check_order30.py" "$R/rung/costas_rung"

echo "== order-32 residue-cap witnesses (Paper 7), from first principles"
python3 "$R/tools/verify_residue_witness.py"

echo "== smallest integral/fractional separation, exact"
python3 "$R/tools/verify_fractional_certificate.py"

echo "== near-miss data file, from first principles"
python3 "$R/tools/verify_near_miss.py" | tail -3

echo "== transpose-symmetric search: split-and-merge equals the unsplit search (orders ${CAMPAIGN_ORDERS:=16 18 20})"
BIN="$B/symmetric/campaign32/inv32" ORDERS="$CAMPAIGN_ORDERS" bash "$R/symmetric/campaign32/selftest.sh"

echo "PAPERS 9-10 SELFTEST PASS"

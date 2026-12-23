CXX      ?= g++
CXXFLAGS ?= -O3 -march=native -std=c++17

BINS = solver/costas_fast solver/costas_dump rung/costas_rung rung/one_dot \
       propagation/ra_closure propagation/f3_complete propagation/tm_propagator \
       propagation/gen_benchmark12 propagation/verify_split propagation/f3prime_solver algebraic/gf32_expanded

all: $(BINS)

%: %.cpp
	$(CXX) $(CXXFLAGS) $< -o $@

# every self-test in the repository; all must pass before any result is trusted
selftest: check-files all
	@echo "== augmentation rung engine"
	./rung/costas_rung selftest
	@echo "== coordinate screening"
	python3 screening/costas_algebraic_screen.py selftest
	python3 screening/dual_exponential_screen.py selftest
	@echo "== SAT encoder vs brute force"
	python3 sat/gen_costas_dagster.py selftest
	@echo "== dyadic parity floor"
	python3 dyadic/dyadic_profile.py verify
	@echo "== m_2 >= 1 (signed-clique exhaustion)"
	python3 dyadic/m2_clique_search.py
	@echo "== F3 regression (guards both fixed bugs)"
	cd propagation && ./regression_f3.sh

clean:
	rm -f $(BINS)

.PHONY: all selftest clean

# reproducibility manifest: checksums of every tracked artefact plus toolchain.
# The file list comes from tools/manifest_files.py: the tracked files in a git checkout, every
# file in the tree in an unpacked archive (run `make clean` first). tools/make_manifest.sh builds
# the manifest in a temporary file and renames it into place only if every step succeeded.
manifest:
	@CXX="$(CXX)" tools/make_manifest.sh

# the gates' own regression tests: each gate is made to fail and must fail closed
test-gates: tools-c rung/costas_rung
	@tools/test_gates.sh

# refuse to proceed if any expected artefact is missing
check-files:
	@for f in report/costas32_report.pdf catalogues/cat28.txt \
	          catalogues/cat29_census.txt rung/results/rung4_units.tar.gz \
	          rung/results/rung3_census164.txt propagation/f3_complete.cpp \
	          propagation/regression_f3.sh propagation/f3prime_results.json \
          proofs/INVENTORY.md proofs/STATUS.json VERSION README.md; do \
	    test -f $$f || { echo "MISSING: $$f"; exit 1; }; done
	@echo "all expected artefacts present"

.PHONY: manifest check-files test-gates

# proof-certification tracker
proof-status:
	@python3 tools/check_status.py
	@python3 -c "import json;d=json.load(open('proofs/STATUS.json'));s=d['summary'];\
print('report claims  :',s['report_claims']['total'],s['report_claims']['by_tier']);\
print('symmetric      :',s['symmetric_claims']['total'],s['symmetric_claims']['by_evidence']);\
print('registry total :',s['registry_objects_total']);\
print('proceedings    :',s['proceedings_claims']['total'],s['proceedings_claims']['by_evidence'],'recorded:',s['proceedings_claims']['by_recorded']);\
print('withdrawn      :',len(d['withdrawn']));\
print('known gaps     :',len(d['known_gaps']))"


.PHONY: proof-status

# typecheck the Lean proofs (needs a lean 4.15.0 toolchain on PATH)
lean:
	cd proofs/lean && ./check.sh
.PHONY: lean

# --- registry and release gates ---------------------------------------------
registry-check:
	@python3 tools/check_status.py

release-check: check-files registry-check
	@python3 tools/check_compile.py
	@sha256sum -c MANIFEST.sha256 >/dev/null && echo "MANIFEST OK"
	@python3 tools/check_manifest_coverage.py
	@echo "RELEASE CHECK PASS"

check: registry-check
	@echo "CHECK PASS"

.PHONY: check registry-check release-check

# --- proceedings -------------------------------------------------------------
# The proceedings' LaTeX is generated from report/, symmetric/ and the sources in proceedings/.
PROC = proceedings/costas32_proceedings.tex
proceedings-tex:
	cd proceedings && python3 build.py && python3 assemble.py && python3 fixrefs.py && python3 revise.py

# Regenerate the LaTeX into proceedings/_build and require it to equal the tracked file (no LaTeX
# installation needed). The check never writes to the tracked file: only proceedings-tex does.
proceedings-check:
	@mkdir -p proceedings/_build && rm -f proceedings/_build/check.tex
	@cd proceedings && export COSTAS_PROC_OUT="$$PWD/_build/check.tex" \
	  && python3 build.py >/dev/null && python3 assemble.py >/dev/null \
	  && python3 fixrefs.py >/dev/null && python3 revise.py >/dev/null
	@test -s proceedings/_build/check.tex || { echo "PROCEEDINGS CHECK FAIL: nothing was generated"; exit 1; }
	@cmp -s proceedings/_build/check.tex $(PROC) \
	  && echo "PROCEEDINGS CHECK PASS: generated LaTeX equals the tracked file" \
	  || { echo "PROCEEDINGS CHECK FAIL: generated LaTeX differs from the tracked file (which was not modified)"; \
	       diff $(PROC) proceedings/_build/check.tex | head -20; exit 1; }

# full rebuild of the PDF (needs pdflatex)
proceedings: proceedings-tex
	cd proceedings && for i in 1 2 3; do \
	  pdflatex -interaction=nonstopmode -halt-on-error -output-directory=_build costas32_proceedings.tex >/dev/null \
	    || { tail -30 _build/costas32_proceedings.log; exit 1; }; done
	cp proceedings/_build/costas32_proceedings.pdf proceedings/costas32_proceedings.pdf
	@grep -c -E "undefined|multiply defined" proceedings/_build/costas32_proceedings.log | sed 's/^/undefined-or-duplicate warnings: /'

.PHONY: proceedings proceedings-tex proceedings-check

# --- tools for Papers 2, 8, 9, 10 (plain C, and the campaign search) ---------
# Built out of tree into build/, so the source directories stay clean.
CC      ?= gcc
CFLAGS  ?= -O3 -march=native
C_SRCS   = $(wildcard estimate/*.c ordering/*.c abc/*.c learnt/*.c discovery/*.c dyadic/*.c)
C_BINS   = $(patsubst %.c,build/%,$(C_SRCS)) build/symmetric/campaign32/inv32

build/%: %.c
	@mkdir -p $(dir $@)
	$(CC) $(CFLAGS) $< -o $@ -lm

build/symmetric/campaign32/inv32: symmetric/campaign32/inv32.cpp
	@mkdir -p $(dir $@)
	$(CXX) $(CXXFLAGS) $< -o $@

tools-c: $(C_BINS)

# exact-integer cross-checks of those tools (about a minute)
selftest-papers9-10: tools-c rung/costas_rung
	@tools/selftest_papers9_10.sh build

# the campaign's own self-test at all five orders, as the cluster job runs it (a few minutes)
selftest-campaign: build/symmetric/campaign32/inv32
	BIN=build/symmetric/campaign32/inv32 bash symmetric/campaign32/selftest.sh

# everything that can be checked on a laptop
selftest-all: selftest selftest-papers9-10 test-gates proceedings-check release-check
	@echo "ALL SELF-TESTS PASS"

distclean: clean
	rm -rf build proceedings/_build

.PHONY: tools-c selftest-papers9-10 selftest-campaign selftest-all distclean

# the repacked archives of mining/independent/ hold exactly the originals' members, less Python caches
# (reads the originals from git history, so it needs a full clone)
verify-repack:
	@python3 tools/verify_repack.py
.PHONY: verify-repack

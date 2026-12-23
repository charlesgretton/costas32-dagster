#!/usr/bin/env python3
"""Write proofs/PROCEEDINGS_CLAIMS.md from the proceedings_claims list of proofs/STATUS.json.
With --check, write nothing and fail if the file on disk differs from what would be generated."""
import json, os, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
REC = {"yes": "output recorded", "rerun": "deterministic; rerun by the self-test",
       "summary": "summary recorded; raw results not in repository", "ledger": "ledger recorded",
       "partial": "partly recorded", "no": "**not recorded**"}

def render():
    C = json.load(open(os.environ.get('COSTAS_STATUS_JSON') or os.path.join(R, 'proofs', 'STATUS.json'))).get('proceedings_claims') or []
    L = ["# Claims of Papers 2 and 8-10, and of the later sections of Paper 7, and their evidential basis", "",
         "The registries in `INVENTORY.md` (consolidated report, Papers 1-7) and `../symmetric/CLAIMS.md` (the early",
         "transpose-symmetric programme) stop before the direct-search campaign and Papers 9 and 10. This file covers",
         "what they omit. It is generated from the `proceedings_claims` list of `STATUS.json` by",
         "`tools/gen_proceedings_claims.py`; `make registry-check` verifies that it is current, that every file named",
         "here exists, and that each pinned file still has its recorded hash.", "",
         "Evidence classes: **D** deductive; **F** finite computation with a complete terminal status; **F+** the same,",
         "by two independent implementations; **M** measurement; **S** sampled or estimated, with stated error.", "",
         "The last column says whether the output behind the number is in the repository. *Not recorded* means the",
         "script is released but the paper's figure cannot be compared with a recorded run. Material missing from",
         "the repository may be requested from the corresponding author (see the top-level README).", "",
         "| id | paper | class | claim | basis | output |", "|---|---|---|---|---|---|"]
    for c in C:
        b = "; ".join("`%s`" % e['path'] for e in c['basis'])
        L.append(f"| {c['id']} | {c['paper']} | {c['evidence']} | {c['statement']} | {b} | {REC[c['recorded']]} |")
    L += ["", "## Notes", ""]
    for c in C:
        if c.get('note') or c.get('rerun'):
            s = f"- **{c['id']}.** " + (c.get('note') or '')
            if c.get('rerun'):
                s += f" Rerun: `{c['rerun']}`."
            L.append(s)
    return "\n".join(L) + "\n"

if __name__ == '__main__':
    p = os.path.join(R, 'proofs', 'PROCEEDINGS_CLAIMS.md'); t = render()
    if '--check' in sys.argv:
        sys.exit(0 if os.path.exists(p) and open(p).read() == t else "proofs/PROCEEDINGS_CLAIMS.md is stale: run tools/gen_proceedings_claims.py")
    open(p, 'w').write(t); print("wrote proofs/PROCEEDINGS_CLAIMS.md")

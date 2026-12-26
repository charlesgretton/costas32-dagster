#!/usr/bin/env python3
"""Registry consistency gate. Fails the build on any drift between
proofs/STATUS.json, the files it cites, and the human-readable registries."""
import json,sys,os,re,hashlib,collections
R=os.path.join(os.path.dirname(__file__),'..')
# COSTAS_STATUS_JSON substitutes another registry file (used by tools/test_gates.sh to test this gate)
STATUS=os.environ.get('COSTAS_STATUS_JSON') or os.path.join(R,'proofs','STATUS.json')
d=json.load(open(STATUS))
bad=[]
rep,sym=d['report_claims'],d['symmetric_claims']
# derived summary
t1=collections.Counter(c['tier'] for c in rep); t2=collections.Counter(c['evidence'] for c in sym)
s=d['summary']
if s['report_claims']['total']!=len(rep) or s['report_claims']['by_tier']!=dict(t1):
    bad.append("report_claims summary not derived from list")
if s['symmetric_claims']['total']!=len(sym) or s['symmetric_claims']['by_evidence']!=dict(t2):
    bad.append("symmetric_claims summary not derived from list")
if s['registry_objects_total']!=len(rep)+len(sym): bad.append("registry_objects_total wrong")
# duplicate ids across BOTH lists
ids=[c['id'] for c in rep]+[c['id'] for c in sym]
dup=[k for k,v in collections.Counter(ids).items() if v>1]
if dup: bad.append(f"duplicate ids: {dup}")
# every report claim in INVENTORY.md and vice versa
inv=set(re.findall(r'^\|\s*([ABC]\d+)\s*\|',open(os.path.join(R,'proofs','INVENTORY.md')).read(),re.M))
if inv and inv!={c['id'] for c in rep}:
    bad.append(f"STATUS/INVENTORY mismatch: only-inventory={sorted(inv-{c['id'] for c in rep})} only-status={sorted({c['id'] for c in rep}-inv)}")
# G6: every symmetric basis must resolve on disk, hash-match, and not point at scratch
for c in sym:
    b=c.get('basis')
    if not b: bad.append(f"{c['id']}: no basis"); continue
    if (c['evidence'].startswith('F') and not c.get('derives_from')
        and not any(e['type'] in ('certificate','release','manifest','source') for e in b)):
        bad.append(f"{c['id']}: finite claim with no certificate, source or derives_from")
    for e in b:
        p=os.path.join(R,e['path'])
        if not os.path.exists(p): bad.append(f"{c['id']}: missing basis {e['path']}"); continue
        if 'scratch' in e['path']: bad.append(f"{c['id']}: basis points into scratch/")
        if e.get('pinned_by')=='sha256' and 'sha256_16' not in e:
            bad.append(f"{c['id']}: {e['path']} claims sha256 pinning but has no hash")
        if 'sha256_16' in e:
            h=hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
            if h!=e['sha256_16']: bad.append(f"{c['id']}: {e['path']} hash drift")
        if e['type']=='report' and 'label' in e:
            if ('\\label{%s}'%e['label']) not in open(p,encoding='utf-8',errors='ignore').read():
                bad.append(f"{c['id']}: label {e['label']} not found in {e['path']}")
    # G7: F+ needs two implementation records
    if c['evidence']=='F+' and len(c.get('implementations',[]))<2:
        bad.append(f"{c['id']}: labelled F+ with fewer than two implementation records")
# G5: withdrawn count must match the human registry
md=open(os.path.join(R,'symmetric','CLAIMS.md')).read()
wsec=md.split('## Withdrawn')[1].split('\n## ')[0] if '## Withdrawn' in md else ''
nmd=len([l for l in wsec.splitlines() if re.match(r'^\|\s*W\d+\s*\|',l)]) if wsec else -1
if nmd>=0 and nmd!=len(d['withdrawn']):
    bad.append(f"withdrawn: CLAIMS.md has {nmd}, STATUS.json has {len(d['withdrawn'])}")
# documentation drift: backtick-delimited paths must resolve, either
# repo-relative or relative to the markdown file's own directory
DOCS=["README.md","mining/independent/README.md","fractional/README.md","NEGATIVE_RESULTS.md","ASSUMPTIONS.md","proofs/PROCEEDINGS_CLAIMS.md","symmetric/sym32_sat/ledgers/README.md","symmetric/README.md","symmetric/CLAIMS.md",
      "symmetric/scratch/README.md","symmetric/z1/retired/README.md",
      "symmetric/z1/closed_cells/HISTORICAL_NOTE.md"]
checked=0
FILES={f for _,_,fs in os.walk(R) for f in fs}
for md in DOCS:
    fp=os.path.join(R,md)
    if not os.path.exists(fp): continue
    base=os.path.dirname(os.path.join(R,md))
    txt=open(fp,encoding='utf-8',errors='ignore').read()
    for ref in sorted(set(re.findall(r'`([\w./-]+\.(?:cpp|py|sh|md|tex|csv|txt|json|lean|gz|sha256))`',txt))):
        if '/' in ref:
            # asserts a location: must resolve repo-relative or file-relative
            if os.path.exists(os.path.join(R,ref)) or os.path.exists(os.path.join(base,ref)):
                checked+=1
            else:
                bad.append(f"{md}: path reference does not resolve: {ref}")
        else:
            # bare filename used in context: must exist somewhere in the tree
            if ref in FILES: checked+=1
            else: bad.append(f"{md}: names a file that no longer exists: {ref}")
    for ref in sorted(set(re.findall(r'`((?:\.\./)*(?:symmetric|proofs|report|tools)/[^`\s]*/)`',txt))):
        if os.path.exists(os.path.join(R,ref)) or os.path.exists(os.path.join(base,ref)): checked+=1
        else: bad.append(f"{md}: directory reference does not resolve: {ref}")

# proceedings claims (Papers 2, 8-10). This gate is unconditional: a missing or empty list is a failure,
# not a reason to skip, and every check below runs whatever the list contains.
MIN_PROCEEDINGS_CLAIMS=33   # claims registered so far; the list may grow, never silently shrink
pc=d.get('proceedings_claims')
if not isinstance(pc,list) or not pc:
    bad.append("proceedings_claims is missing or empty"); pc=[]
elif len(pc)<MIN_PROCEEDINGS_CLAIMS:
    bad.append(f"proceedings_claims has {len(pc)} entries, fewer than the {MIN_PROCEEDINGS_CLAIMS} registered")
sp=s.get('proceedings_claims')
if not isinstance(sp,dict) or sp.get('total')!=len(pc) \
   or sp.get('by_evidence')!=dict(collections.Counter(c.get('evidence') for c in pc)) \
   or sp.get('by_recorded')!=dict(collections.Counter(c.get('recorded') for c in pc)):
    bad.append("proceedings_claims summary not derived from list")
pid=[c.get('id') for c in pc]
if len(set(pid))!=len(pid) or set(pid)&set(ids): bad.append("duplicate ids in proceedings_claims")
for c in pc:
    cid=c.get('id','?')
    if c.get('evidence') not in ('D','F','F+','M','S'): bad.append(f"{cid}: unknown evidence class")
    if c.get('recorded') not in ('yes','rerun','summary','ledger','partial','no'): bad.append(f"{cid}: unknown recorded state")
    if c.get('recorded')=='no' and 'GAP' not in c.get('note',''): bad.append(f"{cid}: unrecorded output must be flagged as a GAP in its note")
    if c.get('evidence')=='F+' and len(c.get('implementations',[]))<2: bad.append(f"{cid}: labelled F+ with fewer than two implementation records")
    if not c.get('statement'): bad.append(f"{cid}: no statement")
    if not c.get('basis'): bad.append(f"{cid}: no basis")
    for e in c.get('basis',[]):
        p=os.path.join(R,e['path'])
        if not os.path.exists(p): bad.append(f"{cid}: missing basis {e['path']}"); continue
        if 'sha256_16' in e and hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]!=e['sha256_16']:
            bad.append(f"{cid}: {e['path']} hash drift")
gaps={i for g in d.get('known_gaps',[]) for i in g.get('applies_to',[])}
for c in pc:
    if 'GAP' in c.get('note','') and c.get('id') not in gaps: bad.append(f"{c.get('id')}: GAP in note but not listed in known_gaps")
# the readable table must be exactly what the registry generates, and must exist
import subprocess
g=subprocess.run([sys.executable,os.path.join(R,'tools','gen_proceedings_claims.py'),'--check'],capture_output=True,text=True,
                 env=dict(os.environ,COSTAS_STATUS_JSON=STATUS))
if g.returncode: bad.append("proofs/PROCEEDINGS_CLAIMS.md does not match the registry: "+(g.stderr.strip() or g.stdout.strip())[:160])
if bad:
    print("STATUS CHECK FAIL"); [print("  -",b) for b in bad]; sys.exit(1)
print(f"STATUS CHECK PASS: {len(rep)} report claims {dict(t1)}, "
      f"{len(sym)} symmetric {dict(t2)}, {len(d['withdrawn'])} withdrawn, "
      f"{len(d['known_gaps'])} known gaps, {checked} doc paths resolved; "
      f"{len(pc)} proceedings claims {dict(collections.Counter(c['recorded'] for c in pc))}")

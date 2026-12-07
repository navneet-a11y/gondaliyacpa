"""Stronger than mktpl's word list: no SRC copy string may survive the
substitution, and every DST copy string must be present. Works for any slug,
including one whose own wording overlaps the source industry's vocabulary.

Four fields are excluded from the "must be present" side, because none of them
reaches the page body: `title` and `kw` are Rank Math fields, `title_hook` is the retired
hand-written title kept only for the record, `fee` and `overflow` are the
sales-tax migration's mechanism, `short` is used
in prose only where a page happens to need it, and `plural` appears with its
first letter raised, so the lower-case form is legitimately absent. Batch 12
recorded all four as the expected absences and read the resulting exit code as
a pass; naming them here means a non-zero exit is a real finding.
"""
import json, sys, os
sys.path.insert(0,'build/f1')
from vertical_copy import VERTICALS
SRC='medicine-professional-corporations'
def flat(e):
    out=[]
    def w(x):
        if isinstance(x,str): out.append(x)
        else:
            for i in x: w(i)
    for k in e: w(e[k])
    return [s for s in out if s]
fails=0
for slug in sys.argv[1:]:
    raw=open(f'build/f1/out/corpnil-vertical-{slug}.json').read()
    def enc(s): return json.dumps(s,ensure_ascii=False)[1:-1]
    survived=[s for s in set(flat(VERTICALS[SRC])) if len(s)>=12
              and s not in set(flat(VERTICALS[slug]))
              and (enc(s) in raw or s in raw)]
    NOT_IN_BODY = ('title', 'title_hook', 'kw', 'short', 'plural',
                   'fee', 'overflow')
    body = {k: v for k, v in VERTICALS[slug].items() if k not in NOT_IN_BODY}
    missing=[s for s in set(flat(body)) if len(s)>=12
             and enc(s) not in raw and s not in raw]
    ok = not survived and not missing
    print(f'{"PASS" if ok else "FAIL"} {slug}: {len(survived)} source strings survived, {len(missing)} own strings missing')
    for s in survived[:3]: print('   SURVIVED:',s[:110])
    for s in missing[:3]:  print('   MISSING :',s[:110])
    fails += 0 if ok else 1
print('strong check:', 'all pass' if not fails else f'{fails} FAILED')
sys.exit(1 if fails else 0)

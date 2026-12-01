"""Stronger than mktpl's word list: no SRC copy string may survive the
substitution, and every DST copy string must be present. Works for any slug,
including one whose own wording overlaps the source industry's vocabulary."""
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
    missing=[s for s in set(flat(VERTICALS[slug])) if len(s)>=12
             and enc(s) not in raw and s not in raw]
    ok = not survived and not missing
    print(f'{"PASS" if ok else "FAIL"} {slug}: {len(survived)} source strings survived, {len(missing)} own strings missing')
    for s in survived[:3]: print('   SURVIVED:',s[:110])
    for s in missing[:3]:  print('   MISSING :',s[:110])
    fails += 0 if ok else 1
print('strong check:', 'all pass' if not fails else f'{fails} FAILED')
sys.exit(1 if fails else 0)

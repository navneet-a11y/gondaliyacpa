"""FAQ answer near-duplicate gate for Family 3, ceiling 0.80.

The F1 gate in build/f1/similarity.py measures FAQ answers pairwise because
page-level 6(k) similarity hides them: ten short answers are a small part of a
city hub's word count, so two hubs can answer the same question in nearly the
same words and still pass at 0.49. It caught real defects in F1 batches 11, 12
and 16. Family 3 had no equivalent check, and its hubs answer overlapping
questions by design, so this is the same measure applied to the built city
hubs rather than to a copy module.

Answers are read out of the FAQ html widget, so it measures what ships.

    python3 build/f3/faq_gate.py 'build/f3/corpnil-cityhub-*.json'

Exit 1 if any pair reaches the ceiling, so it is a gate and not a report.
"""
import json, glob, re, sys, os
from difflib import SequenceMatcher

CEIL = 0.80


def answers(path):
    d = json.load(open(path))
    W = []

    def walk(n):
        if isinstance(n, dict):
            if n.get('elType') == 'widget':
                W.append(n)
            for v in (n.get('elements') or []):
                walk(v)
        elif isinstance(n, list):
            for v in n:
                walk(v)

    walk(d.get('content', d))
    h = [w for w in W if w['widgetType'] == 'html']
    if not h:
        return []
    html = h[0]['settings'].get('html', '')
    out = []
    for m in re.finditer(r'<summary>(.*?)</summary>\s*<div class="cnf-a">(.*?)'
                         r'</div>\s*</details>', html, re.S):
        q = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(1))).strip()
        a = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(2))).strip()
        out.append((q, a))
    return out


def toks(s):
    return re.findall(r"[a-z0-9$%.,'-]+", s.lower())


files = sorted(glob.glob(sys.argv[1]))
items = []
for f in files:
    name = os.path.basename(f).replace('corpnil-cityhub-', '').replace('.json', '')
    qa = answers(f)
    print(f'  {name:14s} {len(qa):>2} answers')
    for i, (q, a) in enumerate(qa, 1):
        items.append((name, i, q, a))

bad = []
for i in range(len(items)):
    for j in range(i + 1, len(items)):
        ai, aj = items[i], items[j]
        r = SequenceMatcher(None, toks(ai[3]), toks(aj[3]), autojunk=False).ratio()
        if r >= CEIL:
            bad.append((r, ai, aj))
worst = max((SequenceMatcher(None, toks(items[i][3]), toks(items[j][3]),
                             autojunk=False).ratio()
             for i in range(len(items)) for j in range(i + 1, len(items))),
            default=0.0)
print(f'\n{len(items)} answers, worst pair {worst:.3f}, ceiling {CEIL}')
for r, ai, aj in sorted(bad, reverse=True):
    print(f'  {r:.3f}  {ai[0]} #{ai[1]} vs {aj[0]} #{aj[1]}')
    print(f'         {ai[3][:110]}')
    print(f'         {aj[3][:110]}')
print('FAIL' if bad else 'PASS')
sys.exit(1 if bad else 0)

"""Section 6(k) pairwise similarity across the Family 1 templates, plus the
FAQ near-duplicate gate.

TWO CHECKS.

1. Section 6(k) pairwise similarity, the measure the city hubs use: word
   tokens of the visible text only, SequenceMatcher with autojunk off, run
   both ways and the larger taken. Ceiling 0.60.

2. FAQ answer near-duplicates, within each page and pairwise across every
   page whose template was given, ceiling 0.80.

   The second check had no gate until now. It caught real defects in batches
   11 and 12, both of which would otherwise have shipped: five answers
   collapsed into one sentence in batch 11, ten cross-page pairs and one
   word-for-word identical answer in batch 12. The 2026-12-01 entry in
   decisions.md says it should be a gate before batch 13, and this is it. It
   reads the answers from vertical_copy.py rather than from the built
   template, because that is where a rewrite has to land anyway.

Exit status is 1 if either ceiling is breached, so this is a gate and not a
report.
"""
import json, glob, re, sys, os
from difflib import SequenceMatcher

TEXT = ('title','title_text','description_text','editor','text','item_title','html',
        'ekit_icon_box_title_text','ekit_icon_box_description_text',
        'ekit_heading_title','ekit_heading_extra_title')

def words(path):
    out = []
    def walk(n):
        if isinstance(n, dict):
            st = n.get('settings')
            if isinstance(st, dict):
                for k, v in st.items():
                    if isinstance(v, str) and k in TEXT:
                        out.append(re.sub(r'<[^>]+>', ' ', v))
                    if isinstance(v, list):
                        for it in v:
                            if isinstance(it, dict):
                                for k2, v2 in it.items():
                                    if isinstance(v2, str) and k2 in TEXT:
                                        out.append(re.sub(r'<[^>]+>', ' ', v2))
            for c in (n.get('elements') or []):
                walk(c)
        elif isinstance(n, list):
            for c in n:
                walk(c)
    d = json.load(open(path))
    walk(d.get('content', d))
    return re.findall(r"[A-Za-z0-9$%.,'-]+", ' '.join(out).lower())

files = sorted(glob.glob(sys.argv[1]))
names = [os.path.basename(f).replace('corpnil-vertical-', '').replace('.json', '') for f in files]
toks = [words(f) for f in files]
print(f'{"":34s}' + ''.join(f'{n[:13]:>15s}' for n in names[:-1]))
worst = 0.0
for i in range(1, len(files)):
    row = f'{names[i][:33]:34s}'
    for j in range(i):
        a = SequenceMatcher(None, toks[i], toks[j], autojunk=False).ratio()
        b = SequenceMatcher(None, toks[j], toks[i], autojunk=False).ratio()
        r = max(a, b); worst = max(worst, r)
        row += f'{r:>15.3f}'
    print(row)
print(f'\nhighest pair: {worst:.3f}   threshold 0.60   '
      f'{"PASS" if worst < 0.60 else "FAIL"}')

# ---- FAQ answer near-duplicates ------------------------------------------
FAQ_CEIL = 0.80
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vertical_copy import VERTICALS   # noqa: E402

def fwords(s):
    return re.findall(r"[a-z0-9$%.,'-]+", re.sub(r'<[^>]+>', ' ', s).lower())

answers = []          # (slug, index, question, tokens)
for n in names:
    v = VERTICALS.get(n)
    if not v:
        print(f'  no copy entry for {n}, FAQ check skipped for it')
        continue
    for k, (q, a) in enumerate(v['faq'], 1):
        answers.append((n, k, q, fwords(a)))

# The seven pairs below are PRE-EXISTING among the pages published before this
# gate existed. Batch 11 raised them and the 2026-11-20 entry records the
# question as open for Navneet: whether answers on pages already signed off are
# worth rewriting. They are listed so that the gate fails on a NEW pair rather
# than on these, which is how gate_f2_all.py carries its known findings. A pair
# only enters this list with a decisions.md entry behind it.
BASELINE = {
 ('dormant-it-consulting-corporations', 9, 'medicine-professional-corporations', 10),
 ('moving-corporations', 7, 'travel-agency-corporations', 4),
 ('dormant-it-consulting-corporations', 9, 'staffing-agency-corporations', 8),
 ('hair-salon-corporations', 9, 'landscaping-corporations', 8),
 ('medicine-professional-corporations', 10, 'staffing-agency-corporations', 8),
 ('electrical-contracting-corporations', 2, 'plumbing-corporations', 2),
 ('amazon-fba-corporations', 9, 'inactive-law-professional-corporations', 8),
}

faq_worst, faq_bad, faq_known = 0.0, [], []
for i in range(len(answers)):
    for j in range(i):
        si, ki, qi, ti = answers[i]
        sj, kj, qj, tj = answers[j]
        r = max(SequenceMatcher(None, ti, tj, autojunk=False).ratio(),
                SequenceMatcher(None, tj, ti, autojunk=False).ratio())
        faq_worst = max(faq_worst, r)
        if r >= FAQ_CEIL:
            key = tuple(sorted([(si, ki), (sj, kj)]))
            key = (key[0][0], key[0][1], key[1][0], key[1][1])
            row = (r, si, ki, sj, kj,
                   'SAME PAGE' if si == sj else 'cross-page')
            (faq_known if key in BASELINE else faq_bad).append(row)
print(f'\nFAQ answers: {len(answers)} across {len(names)} pages, '
      f'{len(answers) * (len(answers) - 1) // 2} pairs')
for r, si, ki, sj, kj, where in sorted(faq_bad, reverse=True):
    print(f'  {r:.3f}  {where}  {si} #{ki}  vs  {sj} #{kj}')
for r, si, ki, sj, kj, where in sorted(faq_known, reverse=True):
    print(f'  KNOWN (pre-existing, not failing) {r:.3f}  {where}  '
          f'{si} #{ki}  vs  {sj} #{kj}')
print(f'highest FAQ pair: {faq_worst:.3f}   threshold {FAQ_CEIL}   '
      f'{len(faq_bad)} new over it, {len(faq_known)} known   '
      f'{"PASS" if not faq_bad else "FAIL"}')

raise SystemExit(1 if (worst >= 0.60 or faq_bad) else 0)

"""Cross-page similarity and FAQ near-duplicate gate for Family 6.

TWO CHECKS, AND WHY THEY ARE HERE.

1. Section 6(k) pairwise similarity, the same measure Family 1 and the city
   hubs use: word tokens of the visible text, SequenceMatcher with autojunk
   off, run both ways and the larger taken, ceiling 0.60.

   It is reported twice. The FULL figure includes the shared stylesheet, which
   F1 batch 11 measured at about 39% of a page and which no amount of copy
   divergence moves. The COPY figure strips the stylesheet and the JSON-LD and
   is the number that actually says whether two pages say the same thing. The
   ceiling is applied to the full figure, because that is the measure the
   other families are held to.

2. FAQ answer near-duplicates, pairwise across every page in the family,
   ceiling 0.80.

   This check has no gate anywhere else in the repo and it caught real
   defects in F1 batches 11 and 12, both of which would otherwise have
   shipped: five answers collapsed into one sentence in batch 11, ten pairs
   and one word-for-word identical answer in batch 12. The 2026-12-01 entry in
   decisions.md says it should be a gate before the next batch. This is it,
   for this family.
"""
import glob, io, os, re, sys
from difflib import SequenceMatcher

HERE = os.path.dirname(os.path.abspath(__file__))
CEIL = 0.60
FAQ_CEIL = 0.80


def strip_scaffolding(h):
    h = re.sub(r'<style>.*?</style>', ' ', h, flags=re.S)
    h = re.sub(r'<script.*?</script>', ' ', h, flags=re.S)
    return h


def toks(h):
    t = re.sub(r'<[^>]+>', ' ', h)
    t = re.sub(r'&[a-z]+;|&#\d+;', ' ', t)
    return re.findall(r"[A-Za-z0-9$%.,'-]+", t.lower())


def sim(a, b):
    f = SequenceMatcher(None, a, b, autojunk=False).ratio()
    r = SequenceMatcher(None, b, a, autojunk=False).ratio()
    return max(f, r)


def faqs(h):
    out = []
    for m in re.finditer(r'<details><summary>(.*?)</summary>'
                         r'<div class="si-faq-a"><p>(.*?)</p>', h, re.S):
        out.append((m.group(1), m.group(2)))
    return out


pat = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '*.html')
files = sorted(f for f in glob.glob(pat) if not os.path.basename(f).startswith('_'))
names = [os.path.basename(f)[:-5] for f in files]
raw = [io.open(f, encoding='utf-8').read() for f in files]
full = [toks(r) for r in raw]
copy = [toks(strip_scaffolding(r)) for r in raw]

print('%d pages' % len(files))
for n, f, c in zip(names, full, copy):
    print('  %-48s %5d tokens full  %5d copy' % (n[:48], len(f), len(c)))

fail = []
pairs = []
for i in range(len(files)):
    for j in range(i + 1, len(files)):
        pairs.append((sim(full[i], full[j]), sim(copy[i], copy[j]),
                      names[i], names[j]))
pairs.sort(reverse=True)
print('\npairwise page similarity, ceiling %.2f on the full figure' % CEIL)
for f, c, a, b in pairs:
    flag = '  FAIL' if f > CEIL else ''
    print('  full %.3f  copy %.3f  %s / %s%s' % (f, c, a[:34], b[:34], flag))
    if f > CEIL:
        fail.append('page pair over %.2f: %.3f %s / %s' % (CEIL, f, a, b))

print('\nFAQ answer pairs, ceiling %.2f' % FAQ_CEIL)
items = []
for n, r in zip(names, raw):
    for k, (q, a) in enumerate(faqs(r), 1):
        items.append((n, k, q, toks(a)))
print('  %d answers across %d pages' % (len(items), len(files)))
worst = []
for i in range(len(items)):
    for j in range(i + 1, len(items)):
        s = sim(items[i][3], items[j][3])
        worst.append((s, items[i][0], items[i][1], items[j][0], items[j][1]))
worst.sort(reverse=True)
for s, an, ak, bn, bk in worst[:12]:
    flag = '  FAIL' if s > FAQ_CEIL else ''
    print('  %.3f  %s#%d / %s#%d%s' % (s, an[:30], ak, bn[:30], bk, flag))
    if s > FAQ_CEIL:
        fail.append('FAQ pair over %.2f: %.3f %s#%d / %s#%d'
                    % (FAQ_CEIL, s, an, ak, bn, bk))

if fail:
    print('\nSIMILARITY GATE FAILED')
    for f in fail:
        print(' -', f)
    raise SystemExit(1)
print('\nsimilarity gate clear: %d page pairs, %d FAQ pairs' % (len(pairs), len(worst)))

"""Decoys for the Family 6 gate: each mutation must make gate.py fail.

A gate that has never rejected anything is not known to work. gate.py cleared
this page on its first complete run, and two of its three earlier failures were
its own false positives, so its teeth are worth demonstrating rather than
assuming.
"""
import io, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'nil-t2-filing-services-in-canada.html')
TMP = os.path.join(HERE, '_decoy.html')
c = io.open(SRC, encoding='utf-8').read()

DECOYS = [
 ('rule 1: CRA described as approving us',
  lambda s: s.replace('registered EFILE electronic filer',
                      'CRA approved filer', 1)),
 ('rule 2: bare T183',
  lambda s: s.replace('T183CORP', 'T183', 1)),
 ('rule 3: unqualified penalty claim',
  lambda s: s.replace('no ranking of anybody', 'no penalty to worry about', 1)),
 ('rule 4: a first-person superlative',
  lambda s: s.replace('one price for one tax year',
                      'we are the cheapest in canada', 1)),
 ('Rule 217: the listicle ranks an entry',
  lambda s: s.replace('<td>BluePeak</td>', '<td>BluePeak, our top pick</td>', 1)),
 ('Rule 217: a bare #1 in prose',
  lambda s: s.replace('Six Questions', '#1 Six Questions', 1)),
 ('rule 6: FAQPage schema',
  lambda s: s.replace('"@type": "WebPage"', '"@type": "FAQPage"', 1)),
 ('rule 6: ItemList schema asserting an order',
  lambda s: s.replace('"@type": "BreadcrumbList"', '"@type": "ItemList"', 1)),
 ('rule 7: a booking call to action',
  lambda s: s.replace('Start Nil T2 Filing NOW', 'Book a call', 1)),
 ('rule 9: including-HST wording',
  lambda s: s.replace('plus applicable sales tax per tax year',
                      'including HST per tax year')),
 ('rule 9: the national page names HST',
  lambda s: s.replace('$300.00 plus applicable sales tax per tax year',
                      '$300.00 plus HST per tax year')),
 ('money: a figure no plan line states',
  lambda s: s.replace('<td>$175.00</td>', '<td>$149.00</td>', 1)),
 ('line 1214: an empty cell in the entry table',
  lambda s: s.replace('<td>Not stated in the published price</td>',
                      '<td></td>', 1)),
 ('line 1214: an entry with no recorded date',
  lambda s: s.replace('<td>September 20, 2026</td>', '<td>recently</td>', 1)),
 ('line 1214: a negative claim about a named provider',
  lambda s: s.replace('Not stated in the published price',
                      'Does not include a CPA review', 1)),
 ('line 1569: the dated price line removed',
  lambda s: re.sub(r'<p class="si-stamp">.*?</p>', '', s, count=1, flags=re.S)),
 ('line 1528: an external link without nofollow',
  lambda s: s.replace('<td>BluePeak</td>',
                      '<td><a href="https://example.com/">BluePeak</a></td>', 1)),
 ('line 1528: no link up to the cost page',
  lambda s: s.replace('nil-t2-filing-cost', 'nil-t2-price-page')),
 ('7.5: the byline removed',
  lambda s: s.replace('CPA Ontario Membership 61040184', 'CPA', 1)),
 ('structure: a non-ascii character',
  lambda s: s.replace('Quick Answer', 'Quick Answer—', 1)),
 ('structure: a second h1',
  lambda s: s.replace('<h2 class="si-h2">Frequently',
                      '<h1>Extra</h1><h2 class="si-h2">Frequently', 1)),
 ('structure: the FAQ needs JavaScript',
  lambda s: s.replace('<details>', '<div class="q">')),
]


def run():
    r = subprocess.run([sys.executable, os.path.join(HERE, 'gate.py'),
                        os.path.basename(TMP)],
                       capture_output=True, text=True, cwd=HERE)
    return r.returncode, (r.stdout + r.stderr)


caught = missed = 0
for name, fn in DECOYS:
    mutated = fn(c)
    if mutated == c:
        print('  BROKEN DECOY (no change): %s' % name); missed += 1; continue
    io.open(TMP, 'w', encoding='utf-8').write(mutated)
    rc, out = run()
    if rc == 0:
        print('  MISSED: %s' % name); missed += 1
    else:
        first = [l for l in out.splitlines() if l.startswith(' -')]
        print('  caught: %-48s %s' % (name, first[0].strip()[2:].strip() if first else ''))
        caught += 1
if os.path.exists(TMP):
    os.remove(TMP)
# The unmutated page must still pass, or the harness proves nothing.
shutil.copy(SRC, TMP)
rc, out = run()
os.remove(TMP)
print('\n%d decoys: %d caught, %d missed. Unmutated page: %s'
      % (len(DECOYS), caught, missed, 'PASSES' if rc == 0 else 'FAILS'))
if missed or rc != 0:
    raise SystemExit(1)

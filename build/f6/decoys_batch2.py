"""Decoys for the four batch 2 listicles.

decoys.py mutates strings that only exist on the pilot, so running it against
a batch 2 page would no-op and report a false all-clear. These mutations are
anchored on strings every batch 2 page carries, and each one is run against
all four. A gate that clears five pages on its first run is exactly the gate
worth distrusting, which is the whole point of this file.
"""
import io, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
# Every page render2() builds, which is batch 2 and batch 3. The mutations are
# anchored on strings all of them carry, so a new batch needs only its slug
# here. Batch 3 added four on 2026-12-07.
PAGES = ['way-to-file-a-nil-t2-online-in-canada',
         'way-to-file-a-nil-t2-for-a-holding-company',
         'way-to-file-a-nil-t2-for-multiple-back-years',
         'way-to-file-a-nil-t2-after-a-cra-demand-letter',
         'way-to-file-a-nil-t2-before-dissolving',
         'way-to-file-a-nil-t2-for-a-short-first-tax-year',
         'way-to-file-a-nil-t2-when-you-live-outside-canada',
         'way-to-file-a-nil-t2-when-you-have-lost-your-records',
         'way-to-file-a-nil-t2-for-a-startup-with-no-revenue',
         'way-to-file-a-nil-t2-with-a-fixed-fee',
         'way-to-file-a-nil-t2-for-a-federal-corporation',
         'way-to-file-a-nil-t2-every-year-on-time',
         'way-to-file-a-nil-t2-for-an-ontario-corporation',
         'way-to-file-a-nil-t2-for-an-alberta-corporation',
         # Batch 7, 2026-12-09. The first F6 page whose URL comes from the
         # plan's section 6 rather than from Appendix A.
         'order-to-file-six-unfiled-t2-years',
         # Batch 8, 2026-12-14. The first three pages taken from Appendix
         # A's `cheapest-way-to-` half, chosen by subject rather than by
         # token, with the superlative stripped exactly as the best- half
         # strips its own.
         'way-to-avoid-late-filing-penalties-on-a-t2',
         'way-to-bring-an-old-corporation-back-into-good-standing',
         'way-to-file-a-nil-t2-for-a-second-corporation',
         # batch 9: the last F6 URL the plan names by hand (line 1167)
         'ways-to-catch-up-unfiled-corporate-tax-returns']
TMP = os.path.join(HERE, '_decoy2.html')
FILER = 'registered EFILE electronic filer'
STAMP = '<p class="si-rev">Last reviewed: '

DECOYS = [
 ('rule 1: CRA described as approving us',
  lambda s: s.replace(FILER, 'CRA approved filer', 1)),
 ('rule 1: CRA described as authorizing us',
  lambda s: s.replace(FILER, 'CRA authorized electronic filer', 1)),
 ('rule 1: EFILE outside the approved phrase',
  lambda s: s.replace(FILER, 'EFILE filer registered with CRA', 1)),
 ('rule 2: bare T183',
  lambda s: s.replace('T183CORP', 'T183', 1)),
 ('rule 3: unqualified penalty claim',
  lambda s: s.replace(STAMP, '<p>A quiet year has no penalty.</p>' + STAMP, 1)),
 ('rule 4: a first-person superlative',
  lambda s: s.replace('<h2>Quick Answer</h2>',
                      '<h2>Quick Answer</h2><p>We are the cheapest.</p>', 1)),
 ('rule 4: a guarantee',
  lambda s: s.replace('<h2>Quick Answer</h2>',
                      '<h2>Quick Answer</h2><p>Acceptance guaranteed.</p>', 1)),
 ('rule 4: a comparative against an unnamed other',
  lambda s: s.replace('<h2>Quick Answer</h2>',
                      '<h2>Quick Answer</h2><p>This is better than the '
                      'alternatives.</p>', 1)),
 ('Rule 217: an entry marked as the pick',
  lambda s: s.replace('<tbody>', '<tbody><tr><td>Our pick</td><td>a</td>'
                                 '<td>b</td><td>c</td></tr>', 1)),
 ('Rule 217: an entry ranked #1',
  lambda s: s.replace('<h2 class="si-h2">', '<h2 class="si-h2">#1 ', 1)),
 ('Rule 217: the list described as ranked',
  lambda s: s.replace('<h2>Quick Answer</h2>',
                      '<h2>Quick Answer</h2><p>The routes are ranked '
                      'below.</p>', 1)),
 ('rule 6: FAQPage schema',
  lambda s: s.replace('"@type": "WebPage"', '"@type": "FAQPage"', 1)),
 ('rule 6: ItemList schema, asserting an order',
  lambda s: s.replace('"@type": "BreadcrumbList"', '"@type": "ItemList"', 1)),
 ('rule 6: an aggregate rating',
  lambda s: s.replace('<h2>Quick Answer</h2>',
                      '<h2>Quick Answer</h2><p>Rated 4.9 out of 5.</p>', 1)),
 ('rule 7: a booking call to action',
  lambda s: s.replace('Start Nil T2 Filing NOW', 'Book a call', 1)),
 ('rule 7: a link to the consultation page',
  lambda s: s.replace('/pricing/', '/consultation/', 1)),
 ('rule 9: the pre-ruling HST wording on a national page',
  lambda s: s.replace('$300.00 plus applicable sales tax per tax year',
                      '$300.00 plus HST per tax year')),
 ('rule 9: including-HST wording',
  lambda s: s.replace('$300.00 plus applicable sales tax per tax year',
                      '$300.00 including HST per tax year', 1)),
 ('money: a figure no plan line states',
  lambda s: s.replace('<h2>Quick Answer</h2>',
                      '<h2>Quick Answer</h2><p>Some years cost $149.00.</p>',
                      1)),
 ('branch B: a competitor price with the attribution stripped off',
  lambda s: s.replace('<h2>Quick Answer</h2>',
                      '<h2>Quick Answer</h2><p>Others charge $100.00.</p>',
                      1)),
 ('branch B: a partial table, one competitor named',
  lambda s: s.replace('<tbody>', '<tbody><tr><td>BluePeak</td><td>$100.00</td>'
                                 '<td>b</td><td>September 20, 2026</td></tr>',
                      1)),
 ('branch B: a price-checked stamp with no prices under it',
  lambda s: s.replace('<table class="si-tbl">',
                      '<p class="si-stamp">Prices checked November 29, 2026'
                      '</p><table class="si-tbl">', 1)),
 ('line 1214: an empty cell in the list table',
  lambda s: re.sub(r'<td>[^<]+</td>', '<td></td>', s, count=1)),
 ('line 1214: the list table removed entirely',
  lambda s: re.sub(r'<table class="si-tbl".*?</table>', '', s,
                   count=1, flags=re.S)),
 ('7.5: the byline removed',
  lambda s: s.replace('CPA Ontario Membership 61040184', 'a CPA', 1)),
 ('7.5: the review date removed',
  lambda s: s.replace('Last reviewed: ', 'Reviewed around ', 1)),
 ('line 1528: the pillar link up to /pricing/ removed',
  lambda s: s.replace('href="https://corpnilfilingfor300.ca/pricing/"',
                      'href="https://corpnilfilingfor300.ca/form/"')),
 ('line 1528: the breadcrumb flattened to two levels',
  lambda s: s.replace(' &rsaquo; <span aria-current="page">',
                      ' <span aria-current="page">', 1)),
 ('structure: a non-ascii character',
  lambda s: s.replace('Quick Answer', 'Quick Answer—', 1)),
 ('structure: a second h1',
  lambda s: s.replace('<h2 class="si-h2">', '<h1>Second</h1><h2 '
                                            'class="si-h2">', 1)),
 ('structure: the FAQ needs JavaScript',
  lambda s: s.replace('<details>', '<div class="q">').replace('</details>',
                                                              '</div>')),
 ('6(g): the mandatory t2-short comparison target removed',
  lambda s: s.replace('/compare/nil-t2-filing-vs-t2-short-filing/',
                      '/compare/diy-vs-cpa-nil-t2/', 1)),
 ('rule 5: the EFILE number on the page',
  lambda s: s.replace('<h2>Quick Answer</h2>',
                      '<h2>Quick Answer</h2><p>Our EFILE number is on '
                      'file.</p>', 1)),
 # Four pages went live with a description over the 160-character Rank Math cap
 # because nothing in this family measured it. The gate measures it now, and
 # this holds the gate to it.
 ('rank math: description past the 160-character cap',
  lambda s: s.replace('", "inLanguage"',
                      ' and this tail exists only to push the description '
                      'past the one hundred and sixty character cap that '
                      'Rank Math truncates a snippet at.", "inLanguage"', 1)),
 ('rank math: title past the 60-character cap',
  lambda s: s.replace('"name": "', '"name": "A Deliberately Overlong Title '
                      'Written Only to Pass Sixty Characters and Fail the '
                      'Gate, ', 1)),
]


def gate(path):
    r = subprocess.run([sys.executable, os.path.join(HERE, 'gate.py'),
                        os.path.basename(path)],
                       capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr)


caught = missed = noop = 0
for slug in PAGES:
    src = io.open(os.path.join(HERE, slug + '.html'), encoding='utf-8').read()
    rc, out = gate(os.path.join(HERE, slug + '.html'))
    print('%s: unmutated %s' % (slug, 'PASSES' if rc == 0 else 'FAILS ' + out))
    if rc != 0:
        raise SystemExit('the unmutated page must pass before decoys mean '
                         'anything')
    for name, fn in DECOYS:
        m = fn(src)
        if m == src:
            print('   NO-OP   %-58s (anchor absent)' % name)
            noop += 1
            continue
        io.open(TMP, 'w', encoding='utf-8').write(m)
        rc, out = gate(TMP)
        if rc != 0:
            caught += 1
        else:
            missed += 1
            print('   MISSED  %-58s' % name)
    print('   %d decoys: %d caught, %d missed, %d no-op'
          % (len(DECOYS), caught, missed, noop))
    caught = missed = noop = 0

if os.path.exists(TMP):
    os.remove(TMP)

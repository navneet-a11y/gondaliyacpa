"""Jurisdiction hub gate: the CLAUDE.md hard rules plus the 7.6 banned list."""
import json, re, sys

recs = json.load(open('jurisdictions-manifest.json'))

# /ontario/ (page 516) is built by build_ontario.py, not build_jurisdiction.py,
# so it was never written into jurisdictions-manifest.json and this gate never
# saw it. Found 2026-12-28 while extending the page: the gate reported "clear
# on all 12 jurisdiction hubs" while the thirteenth, the oldest and the only one
# already live, went unchecked. Read it off disk so it is gated with the rest.
# Only slug and content are read below, so no other manifest field is needed.
import io as _io, os as _os
_ont = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'ontario.html')
if _os.path.exists(_ont):
    recs.append({'slug': 'ontario',
                 'content': _io.open(_ont, encoding='utf-8').read()})
else:
    raise SystemExit('gate.py: ontario.html is missing; run build_ontario.py first')

fail = []

BANNED = ['cheapest', 'lowest price', 'best price', 'unbeatable', 'guarantee',
          'risk-free', 'risk free', 'fastest', 'instant filing', 'no obligation',
          'penalty free', 'penalty-free', 'zero penalty', 'no penalty',
          'authorized', 'authorised', 'cra agent', 'cra approved', 'cra partner',
          'cra endorsed', 'book a call', 'calendly', 'starting from', 'simply',
          'easily', 'such as', ' just ', 'five-star', 'money-back']
QUAL_HEAD = 'A true nil return carries no percentage late-filing penalty'

# Hard rule 9 / the standing correction. Also the HST-accuracy check: the
# non-HST jurisdictions must not carry a province-specific HST computation.
HST_JURISDICTIONS = {'ontario', 'new-brunswick', 'nova-scotia',
                     'newfoundland-and-labrador', 'prince-edward-island'}

for r in recs:
    s, c = r['slug'], r['content']
    low = c.lower()

    if 'registered EFILE electronic filer' not in c:
        fail.append('%s: missing the approved EFILE sentence' % s)
    if re.search(r'T183(?!CORP)', c):
        fail.append('%s: bare T183' % s)
    # hard rule 3
    if 'penalt' in low and QUAL_HEAD not in c:
        fail.append('%s: penalty mentioned without the 7.4 qualification block' % s)
    for b in BANNED:
        if b in low:
            fail.append('%s: banned phrase "%s"' % (s, b.strip()))
    for bad in ['FAQPage', 'HowTo', 'aggregateRating', '"Review"']:
        if bad in c:
            fail.append('%s: banned schema %s' % (s, bad))
    # The price line. Navneet, 2026-11-12: name HST only where HST is charged.
    # So the gate asserts the string that is CORRECT for this jurisdiction, and
    # the two are not interchangeable: a missing price line still fails, and so
    # does the wrong tax for the place.
    if s in HST_JURISDICTIONS:
        if '$300.00 plus HST' not in c:
            fail.append('%s: price line missing (HST jurisdiction)' % s)
        if 'gondaliyacpa.ca at $350.00 plus HST' not in c:
            fail.append('%s: missing the overflow routing line' % s)
    else:
        if '$300.00 plus applicable sales tax' not in c:
            fail.append('%s: price line missing (non-HST jurisdiction)' % s)
        if 'gondaliyacpa.ca at $350.00 plus applicable sales tax' not in c:
            fail.append('%s: missing the overflow routing line' % s)
        # The real protection: HST must not be named at all where it is not
        # charged. This is what the old hardcoded assertion was preventing
        # anyone from fixing, because it REQUIRED the wrong string.
        if 'HST' in c.replace('GST/HST', ''):
            fail.append('%s: HST named on a non-HST jurisdiction' % s)
    if 'including HST' in c:
        fail.append('%s: "including HST" contradicts the standing correction' % s)
    # No tax rate and no tax-inclusive total anywhere, in either group: the
    # 2026-10-21 ruling dropped the computation rather than localising it.
    for m in re.finditer(r'(\d+)\s*per cent HST|HST[^.]{0,30}\$[\d,]+\.\d\d', c):
        fail.append('%s: HST computation on the page: "%s"' % (s, m.group(0)))
    # hard rule 8: the not-nil routing block
    if 'is not nil' not in c:
        fail.append('%s: missing the not-nil statement' % s)
    # structure
    if c.count('<h1>') != 1:
        fail.append('%s: %d H1' % (s, c.count('<h1>')))
    # Navneet, 2026-12-29: the visible byline (plan 7.5 rule 3) and the visible
    # last-reviewed line (7.5 rule 1) were removed from the jurisdiction hubs,
    # so neither is required here any longer. Logged in docs/decisions.md. The
    # checks are inverted instead: if either comes back, it is unintended, and
    # the superseded byline form is still rejected outright.
    if 'Written and reviewed by' in c or 'class="cnf-by"' in c:
        fail.append('%s: visible byline is back; it was removed on 2026-12-29' % s)
    if 'Last reviewed:' in c or 'class="cnf-rev"' in c:
        fail.append('%s: visible last-reviewed line is back' % s)
    if re.search(r'By <a[^>]*>Sharad Gondaliya, CPA</a>, registered EFILE', c):
        fail.append('%s: superseded byline form' % s)
    # Authorship still has to be in the structured data, where it now lives
    # alone: the schema is the only remaining record of who wrote the page.
    if '"author"' not in c or 'CPA Ontario Membership' not in c:
        fail.append('%s: schema author or its membership credential is missing' % s)
    if '"reviewedBy"' not in c:
        fail.append('%s: schema reviewedBy is missing' % s)
    if not re.search(r'"dateModified": "\d{4}-\d{2}-\d{2}"', c):
        fail.append('%s: schema dateModified is missing' % s)
    if any(ord(ch) > 0x2100 for ch in c):
        fail.append('%s: non-ASCII symbol that may be an emoji' % s)
    # No invented statistics. This used to reject every thousands-separated
    # integer in a data cell, which was the right instinct and the wrong rule:
    # it also rejected a count that names its source in the same row, and so
    # banned the one local-data figure 6(k) requires these hubs to carry. A
    # count is allowed only where its own row attributes it.
    # Relaxed a second time, 2026-12-09, and tightened in the same pass. The
    # row-level rule could not express a six-year series: a table of one
    # figure per tax year cannot repeat its source in every row, and the
    # series is the only sourced content that differs jurisdiction by
    # jurisdiction, which is what 6(k) asks these hubs for. So the unit is now
    # the TABLE together with the caption that follows it, which is where this
    # template puts its attribution. It is stricter than the old rule in two
    # ways at once: the old pattern matched a bare <tr> only, so every row
    # carrying a class escaped the check entirely, and a sourced row no longer
    # licenses an unsourced table around it.
    SOURCED = ('Canada Revenue Agency', 'Corporations Canada')
    for m in re.finditer(r'<table.*?</table>', c, re.S):
        tbl = m.group(0)
        counts = re.findall(r'<td>([\d]{1,3}(?:,\d{3})+)</td>', tbl)
        if not counts:
            continue
        # the caption this template writes directly after the table
        tail = c[m.end():m.end() + 600]
        if not any(src in tbl or src in tail for src in SOURCED):
            fail.append('%s: counts %s in a table that names no source'
                        % (s, ', '.join('"%s"' % x for x in counts[:3])))
    # no internal references
    for pat in [r'\bthe plan\b', r'appendix a', r'6\([a-k]\)', r'line 1[0-9]{3}']:
        for m in re.finditer(pat, c, re.I):
            fail.append('%s: internal reference "%s"' % (s, m.group(0)))
    # "a Alberta", "a Ontario": the template built articles by concatenation,
    # which only ever read correctly for consonant-initial province names.
    text = re.sub(r'<[^>]+>', ' ', c)
    for m in re.finditer(r'\ba (?=(?:Alberta|Ontario|Alta)\b)', text):
        fail.append('%s: "a %s" needs "an"' % (s, text[m.end():m.end() + 7]))

    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', c, re.S)
    json.loads(m.group(1))

if fail:
    print('GATE FAILED')
    for f in fail:
        print(' -', f)
    sys.exit(1)

print('gate clear on all %d jurisdiction hubs' % len(recs))
for r in recs:
    links = set(re.findall(r'href="(https://corpnilfilingfor300\.ca[^"]*)"', r['content']))
    print('  %-20s out:%2d  %6d bytes' % (r['slug'], len(links),
                                          len(r['content'].encode())))

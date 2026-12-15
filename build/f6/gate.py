"""Hard-rule gate for the Family 6 listicles.

Carries the hard rules every family gate carries, plus the four specific to F6:

  line 1214  a published price column and a published feature column, every
             cell filled, for every entry, and no negative claim
  line 1569  a dated price-checked line above the first entry
  line 1528  30 outbound links at most, and any external competitor link
             nofollow
  line 35    "Never say we are the cheapest or the best" -- checked as a
             first-person claim, which is the plan's own wording, and
             separately as a ranking of the entries, which Rule 217 reaches

Modelled on build/f7/gate.py. The money allowlist is F7's, because line 1569
says F6 carries "the same price set as F7".
"""
import io, os, re, sys

NAME = sys.argv[1] if len(sys.argv) > 1 else 'nil-t2-filing-services-in-canada.html'
c = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME),
            encoding='utf-8').read()
low = c.lower()
fail = []
def bad(m): fail.append(m)

# ---- rule 1, CRA wording -------------------------------------------------
low1 = low.replace('authorized signing officer', '')
for w in ('cra authorized', 'authorized by cra', 'cra agent', 'cra approved',
          'cra partner', 'cra endorsed', 'endorsed by the cra', 'cra logo'):
    if w in low1: bad('rule 1 banned CRA wording "%s"' % w)
if re.search(r'\bauthorized\b', low1): bad('rule 1 stray "authorized"')
for m in re.finditer(r'EFILE', c):
    if not c.startswith('EFILE electronic filer', m.start()):
        bad('rule 1 EFILE outside the approved phrase')
        break
# ---- rule 2 --------------------------------------------------------------
if re.search(r'\bT183\b(?!CORP)', c): bad('rule 2 bare T183')
# ---- rule 3 --------------------------------------------------------------
for m in re.finditer(r'(no penalty|penalty[- ]free|zero penalty)', low):
    bad('rule 3 unqualified penalty phrase "%s"' % m.group(1))
if 'no percentage late-filing penalty' in low and 'stays open forever' not in low:
    bad('rule 3 qualification sentence incomplete')
# ---- rule 4 and Rule 217 -------------------------------------------------
# Line 35 bans the first-person claim, which is what this family turns on: the
# URL carries "best" because the nil_listicle rewrite slug forces it, so a
# bare-word test would fail every one of the 38 by construction. These are the
# claim forms.
# Deliberately on the raw file rather than on the prose the ranking test
# below uses: a claim can sit in an alt or title attribute, and none of these
# phrases collides with a hex colour or an HTML entity the way "#1" does.
# A disclaimer therefore trips it too. The first draft of this page wrote
# "no row says this service is cheaper or better than another" and failed
# here, correctly: the gate cannot tell a disclaimer from a claim, so the
# page says "no row is marked as preferable to another" instead.
for w in ('we are the cheapest', 'we are the best', 'we are cheaper',
          'cheapest in canada', 'lowest price in canada', 'the best service',
          'best value', 'better than', 'worse than', 'beats ', 'unbeatable',
          'guaranteed', 'guarantee', 'risk-free', 'risk free',
          'instant filing', 'same-day filing', 'filed in minutes'):
    if w in low: bad('rule 4 or Rule 217 banned claim "%s"' % w)
# A ranking is a claim even without a superlative, so no entry may be marked as
# a pick and the table may not be sorted by price.
# Run the ranking test on visible prose only. The first draft tested the
# whole file for "#1" and failed this page twice over: the stylesheet's navy
# is #1a2340 and the hero eyebrow separator is &#183;. Neither is a ranking.
_prose = re.sub(r'<style>.*?</style>', ' ', c, flags=re.S)
_prose = re.sub(r'<script.*?</script>', ' ', _prose, flags=re.S)
_prose = re.sub(r'<[^>]+>', ' ', _prose)
_prose = _prose.replace('&rsquo;', "'").replace('&#183;', '.')
_prose = re.sub(r'&[a-z]+;|&#\d+;', ' ', _prose).lower()
for w in ('our pick', 'top pick', "editor's choice", 'editors choice',
          'recommended choice', 'number one', 'ranked', 'rank 1',
          'winner', 'runner-up'):
    if w in _prose: bad('Rule 217 the listicle ranks an entry: "%s"' % w)
# Bare superlatives on the PROMOTIONAL surfaces. Added 2026-12-15 after batch
# 9 shipped the word "cheapest" past every gate: the phrase list above only
# catches it in "cheapest in canada" and "we are the cheapest", so a negated
# use in the quick answer ("not which route is cheapest") rendered clean.
#
# The first version of this check banned the word in all prose and
# immediately failed a LIVE page, correctly refusing to distinguish a claim
# from a description -- way-to-file-a-nil-t2-every-year-on-time says "the
# cheapest filing on the list is the one that can end the corporation",
# meaning a registry annual return is inexpensive and therefore underrated.
# That is not a Rule 4 claim: it is a factual comparative about a third
# party's fee, used as a warning, and it has been reviewed and is live.
#
# So the check is scoped to where a superlative would read as this service's
# own claim -- the title, meta description, H1, every H2 and H3, the quick
# answer and the closing call to action -- and leaves body prose to say that
# someone else's filing is cheap. Hard rule 4 bans the CLAIM, and these are
# the surfaces that make one.
# These pages render as a body module, so there is no <title> or <meta> in
# the file: the SEO title and description reach Rank Math separately and
# appear here only inside the JSON-LD, which is where the length check below
# reads them from too. Both are pulled in by the same pattern it uses.
_promo = ' '.join(re.findall(
    r'<h1[^>]*>.*?</h1>|<h2[^>]*>.*?</h2>|<h3[^>]*>.*?</h3>|'
    r'<div class="si-answer">.*?</div>|<section class="si-cta".*?</section>',
    c, flags=re.S))
_sd = re.search(r'"name": "(.*?)", "description": "(.*?)", "inLanguage"', c)
if _sd:
    _promo += ' ' + _sd.group(1) + ' ' + _sd.group(2)
_promo = re.sub(r'<[^>]+>', ' ', _promo)
_promo = re.sub(r'&[a-z]+;|&#\d+;', ' ', _promo).lower()
for w in ('cheapest', 'fastest', 'risk-free', 'risk free', 'best value'):
    if w in _promo:
        bad('rule 4 superlative on a promotional surface: "%s"' % w)
if re.search(r'(^|[^\w])#\s?1($|[^\d])', _prose):
    bad('Rule 217 the listicle ranks an entry: "#1"')
if re.search(r'review\s*(count|rating|score)|aggregaterating|\d+(\.\d)?\s*(out of|/)\s*5', low):
    bad('rule 6 review claim in prose')
# ---- rule 5 --------------------------------------------------------------
if re.search(r'efile\s*(number|#|no\.)', low) or 'groupid' in low:
    bad('rule 5 EFILE number or GroupID')
# ---- rule 6 --------------------------------------------------------------
for w in ('faqpage', 'howto', 'aggregaterating', '"review"', 'trustindex'):
    if w in low: bad('rule 6 forbidden schema or widget "%s"' % w)
# ItemList by @type, not as a substring: BreadcrumbList's own required
# property is itemListElement, which a bare substring test failed this page on.
if re.search(r'"@type"\s*:\s*"ItemList"', c):
    bad('rule 6 ItemList schema, which asserts an order this page does not have')
# ---- rule 7 --------------------------------------------------------------
for w in ('book a call', 'schedule a meeting', 'free consultation', 'calendly',
          'book a consultation'):
    if w in low: bad('rule 7 booking call to action "%s"' % w)
if '/consultation/' in c: bad('rule 7 link to the consultation page')
# ---- rule 9 --------------------------------------------------------------
if 'including HST' in c: bad('rule 9 "including HST"')
_PRICES = ('$300.00 plus applicable sales tax per tax year',
           '$300.00 plus HST per tax year')
_used = [x for x in _PRICES if x in c]
if not _used: bad('rule 9 price string missing')
elif len(_used) > 1: bad('rule 9 both the old and the corrected price wording')
# F6 is a national family, so the 2026-11-12 ruling applies and the sales-tax
# form is the only correct one. F7's twenty pages predate it and are excused;
# nothing built here is.
if _used == ['$300.00 plus HST per tax year']:
    bad('the 2026-11-12 ruling: a national page names HST')
# The six providers plan line 1568 prices. Naming any one of them puts the
# page in the "complete dated table" branch below.
COMPETITORS = ('BluePeak', 'TurboTax', 'T2inc', 'TaxDeep', 'H&amp;R Block',
               'H&R Block', 'CloudTax')
NAMED = [w for w in COMPETITORS if w in c]

# Figures any F6 page may carry.
MONEY = {
 '300.00': 'our published fee, hard rule 9',
 '350.00': 'the gondaliyacpa.ca overflow fee, hard rule 8',
 '0.00': 'what a nil return reports, plan line 2073',
 '12.00': 'the Corporations Canada annual return fee, plan section 6(b)',
 '2,500.00': 'the subsection 162(7) ceiling, hard rule 3 qualification block',
 '25.00': 'the non-resident daily charge, hard rule 3 qualification block',
}
# The competitor published prices, every one from plan line 1568, "Prices
# checked September 20, 2026", except the CloudTax tiers captured 2026-11-06.
# Allowed ONLY on a page that names the providers: on a page that names none,
# a bare competitor figure is a price comparison with the attribution stripped
# off, which is worse than the table it came from.
COMPETITOR_MONEY = {
 '100.00': 'BluePeak published price, plan line 1568',
 '175.00': 'TurboTax published price, plan line 1568',
 '199.00': 'T2inc published price, plan line 1568; also the CloudTax nil tier, '
           'captured 2026-11-06',
 '200.00': 'TaxDeep published price, plan line 1568',
 '299.00': 'T2inc second published price, plan line 1568',
 '449.00': 'H&R Block published price, plan line 1568',
}
_allowed = dict(MONEY)
if NAMED:
    _allowed.update(COMPETITOR_MONEY)
for m in re.finditer(r'\$(\d{1,3}(?:,\d{3})*\.\d\d)', c):
    if m.group(1) not in _allowed:
        if m.group(1) in COMPETITOR_MONEY:
            bad('a competitor published price $%s on a page that names no '
                'provider: a price comparison with the attribution stripped '
                'off' % m.group(1))
        else:
            bad('unexpected money figure $%s' % m.group(1))
# ---- 7.5 byline and stamp ------------------------------------------------
if 'CPA Ontario Membership 61040184' not in c: bad('7.5 rule 3 byline missing')
if 'Last reviewed:' not in c: bad('7.5 rule 1 review date missing')
# ---- lines 1569 and 1214, in two branches ---------------------------------
# Navneet's 2026-11-30 decision, enforced structurally rather than trusted.
#
#   Branch A, the page names competitors -> it must carry the COMPLETE dated
#   table: all six providers of plan line 1568 plus our own row, every cell
#   filled, every row dated, a dated price-checked stamp above it, and no
#   negative claim.
#
#   Branch B, the page names none -> it must carry no competitor price (the
#   money block above) and no price-checked stamp, because a stamp with no
#   competitor prices under it implies prices that are not there.
#
# The dangerous version is the partial table: some competitors and not others.
# It fails branch A for being incomplete and branch B for naming anybody. That
# is the whole reason this is written as two branches instead of one.
PLAN_SIX = ('BluePeak', 'TurboTax', 'T2inc', 'TaxDeep', 'CloudTax')
stamp = re.search(r'class="si-stamp">Prices checked [A-Z][a-z]+ \d{1,2}, \d{4}', c)
tbl = re.search(r'<table class="si-tbl".*?</table>', c, re.S)

if NAMED:
    missing = [w for w in PLAN_SIX if w not in c]
    if 'H&amp;R Block' not in c and 'H&R Block' not in c:
        missing.append('H&R Block')
    if missing:
        bad('line 1214 the page names %d of the six providers and leaves out '
            '%s. A published-price table must be complete or absent: a partial '
            'one makes a comparison by selection.'
            % (len(NAMED), ', '.join(missing)))
    if not stamp:
        bad('line 1569 dated price-checked line missing')
    elif not tbl or stamp.start() > c.find('<table class="si-tbl"'):
        bad('line 1569 the price line is not above the first entry')
    if not tbl:
        bad('line 1214 no entry table')
    else:
        t = tbl.group(0)
        heads = re.findall(r'<th[^>]*>(.*?)</th>', t, re.S)
        rows = re.findall(r'<tr[^>]*>((?:\s*<td.*?</td>)+)\s*</tr>', t, re.S)
        if len(rows) < 7:
            bad('line 1214 %d entries; the complete set is 7 (six providers '
                'plus our own)' % len(rows))
        priced = dated = 0
        for r in rows:
            cells = re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)
            if len(cells) != len(heads):
                bad('line 1214 an entry has %d cells against %d headers'
                    % (len(cells), len(heads)))
                continue
            for cell in cells:
                if not re.sub(r'<[^>]+>|&[a-z]+;|\s', '', cell):
                    bad('line 1214 an empty cell in the entry table')
            if re.search(r'\$\d', cells[1]) or 'applicable sales tax' in cells[1]:
                priced += 1
            if re.search(r'[A-Z][a-z]+ \d{1,2}, \d{4}', cells[-1]):
                dated += 1
        if priced != len(rows):
            bad('line 1214 %d of %d entries carry a published price'
                % (priced, len(rows)))
        if dated != len(rows):
            bad('line 1214 %d of %d entries carry the date it was recorded'
                % (dated, len(rows)))
else:
    if stamp:
        bad('a dated price-checked stamp on a page that carries no competitor '
            'price implies prices that are not on the page')
    if not tbl:
        bad('line 1214 no list table at all; a listicle lists something')
    else:
        t = tbl.group(0)
        heads = re.findall(r'<th[^>]*>(.*?)</th>', t, re.S)
        rows = re.findall(r'<tr[^>]*>((?:\s*<td.*?</td>)+)\s*</tr>', t, re.S)
        if len(rows) < 3:
            bad('line 1214 only %d entries; a listicle needs at least 3'
                % len(rows))
        for r in rows:
            cells = re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)
            if len(cells) != len(heads):
                bad('line 1214 an entry has %d cells against %d headers'
                    % (len(cells), len(heads)))
                continue
            for cell in cells:
                if not re.sub(r'<[^>]+>|&[a-z]+;|\s', '', cell):
                    bad('line 1214 an empty cell in the list table')

# No negative claim. Scoped to the branch that names providers: a negative
# claim needs a subject, and on a page naming nobody this was failing a neutral
# route category ("a tax preparer who is not a CPA") for the phrase "not a cpa".
if tbl and NAMED:
    for w in ('does not include', 'fails to', 'hidden fee', 'no cpa',
              'not a cpa', 'unqualified', 'cheap and'):
        if w in tbl.group(0).lower():
            bad('line 1214 negative claim in the list table: "%s"' % w)

# ---- line 1528, links ----------------------------------------------------
if 'nil-t2-filing-cost' not in c: bad('line 1528 no link up to the cost page')
if 'href="https://corpnilfilingfor300.ca/"' not in c:
    bad('line 1528 no link up to the home page')
if 'href="https://corpnilfilingfor300.ca/pricing/"' not in c:
    bad('6(b) line 1201 no link up to the /pricing/ pillar')
if '/guides/' not in c: bad('6(g) no matching guide link')
# 6(g) names TWO mandatory link targets for this family: /pricing/ and the
# t2-short comparison. Only the first was tested, and on 2026-12-06 all
# thirteen live pages turned out to be missing the second -- a rule breach that
# had been shipped eight times because nothing looked for it.
if '/compare/nil-t2-filing-vs-t2-short-filing/' not in c:
    bad('6(g) mandatory link target /compare/nil-t2-filing-vs-t2-short-filing/ '
        'is missing')
crumbs = re.findall(r'<nav class="si-crumb".*?</nav>', c, re.S)
if len(crumbs) != 1 or crumbs[0].count('&rsaquo;') != 2:
    bad('breadcrumb is not the 3 levels home, pricing, page')
outbound = len(re.findall(r'href="https://corpnilfilingfor300\.ca', c))
if outbound > 30: bad('line 1528 outbound cap exceeded: %d' % outbound)
for m in re.finditer(r'href="https?://(?!corpnilfilingfor300\.ca)([^/"]+)', c):
    tag = c[c.rfind('<a', 0, m.start()):c.find('>', m.start())]
    if 'nofollow' not in tag:
        bad('line 1528 external link to %s is not nofollow' % m.group(1))
# ---- structure -----------------------------------------------------------
if c.count('<h1') != 1: bad('h1 count %d' % c.count('<h1'))
if '<details>' not in c:
    bad('the FAQ is not built on details, so it needs JavaScript to open')
# WordPress texturizes a straight quote, a double hyphen and three dots on
# output, so a page carrying them in prose cannot be byte-diffed against its
# build: the live page is right and the comparison is wrong, which is a whole
# verification sweep lost (F1 batch 12 lost one to apostrophes, and the first
# publish of this batch lost one to a pair of double quotes). The entities are
# written explicitly instead, and this test holds the family to that.
# Tested on prose with the ENTITIES STILL INTACT. _prose above normalises
# &rsquo; to a straight apostrophe for the ranking tests, which would make
# every page fail this one.
_rawprose = re.sub(r'<style>.*?</style>', ' ', c, flags=re.S)
_rawprose = re.sub(r'<script.*?</script>', ' ', _rawprose, flags=re.S)
_rawprose = re.sub(r'<[^>]+>', ' ', _rawprose)
for _s, _n in (('"', 'straight double quote'), ("'", 'straight apostrophe'),
               ('--', 'double hyphen'), ('...', 'three dots')):
    if _s in _rawprose:
        bad('wptexturize would rewrite a %s in the prose: write the entity '
            'instead, or the live page cannot be byte-diffed' % _n)
# ---- Rank Math title and description lengths -----------------------------
# The page's own #webpage JSON-LD carries exactly the two strings that go to
# Rank Math: "name" is rank_math_title and "description" is
# rank_math_description. build_f2.py has asserted 70 to 160 on a description
# since Family 2 began; this family had no such test, and four pages went live
# over the 160-character cap (3064 at 163, 3065 at 163, 3067 at 170 and 3073
# at 171), where Rank Math truncates the snippet. gate_rank_math.py found them
# afterwards, from the JSON file, which is one publish too late. Checked here,
# on the page, before anything is published.
_m = re.search(r'"name": "(.*?)", "description": "(.*?)", "inLanguage"', c)
if not _m:
    bad('the #webpage JSON-LD has no name and description pair to measure')
else:
    _t, _d = _m.group(1), _m.group(2)
    if len(_t) > 60:
        bad('rank_math_title is %d characters, over the 60 Rank Math shows'
            % len(_t))
    if not 70 <= len(_d) <= 160:
        bad('rank_math_description is %d characters, outside 70 to 160'
            % len(_d))

nb = sorted({ch for ch in c if ord(ch) > 127})
if nb: bad('non-ascii %r' % nb)
if '647-212-9559' in c: bad('the sister office phone number is on the page')

if fail:
    print('GATE FAILED')
    for f in fail: print(' -', f)
    raise SystemExit(1)
print('gate clear on %s' % NAME)
print('  %d bytes  outbound %d  entries %d  FAQ %d'
      % (len(c.encode()), outbound,
         len(re.findall(r'<tr[^>]*>(?:\s*<td.*?</td>)+\s*</tr>', c, re.S)),
         c.count('<details>')))

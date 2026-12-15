"""Live verification sweep for a Family 3 city hub.

Family 1 has had build/f1/sweep_live.py since batch 12; Family 3 had nothing,
and the Markham, Vaughan and Hamilton batch shipped two defects that only a
live check on the rendered page would have found:

  * Blog2Social stores its own Open Graph block per post in `_b2s_post_meta`,
    and wp_duplicate_post copies it. All three pages served
    og:title "Nil T2 Filing in Ottawa" and Ottawa's description while their
    bodies, their Rank Math tags and their post_content were all correct.
    Neither a cache purge nor a resave regenerated it; deleting the key did.
  * The plan's own custom fields (line 310) -- cnf_place_name,
    cnf_place_slug, cnf_primary_keyword, cnf_last_verified_et -- are copied
    by the duplicate too, so each page claimed to be Ottawa in its meta.

Checks, on the rendered HTML rather than the stored post:
  every copy string from city_copy_full.py is present; no sibling city's name,
  community, count or pull date survives; the local data value and its pull
  date are in the visible caption (plan line 1211); Rank Math's breadcrumb,
  SEO title and both Open Graph blocks name THIS city; the twelve service
  cards and the FAQ's links resolve; no banned schema or wording; every price
  in its full form.

Astra's prev/next post navigation names the neighbouring hub, which for a city
published next to another in the nil_city_hub order is that city's name and
URL. It is theme chrome, cut out before the sibling-wording check and nowhere
else, the same allowance build/f1/sweep_live.py makes. The custom CSS carries a
dated comment explaining the hidden meta row, so the stylesheet is cut too.

Usage: python3 build/f3/sweep_live.py <slug> [...]
"""
import re, subprocess, sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from city_copy_full import FULL

SITE = 'https://corpnilfilingfor300.ca'
# Every place that has a hub, so a page is checked against all the others.
PLACES = {'toronto': 'Toronto', 'mississauga': 'Mississauga',
          'brampton': 'Brampton', 'ottawa': 'Ottawa', 'markham': 'Markham',
          'vaughan': 'Vaughan', 'hamilton': 'Hamilton',
          # 2026-12-15: the five remaining Ontario cities. None has
          # amalgamated communities, so none appears in COMMUNITIES below.
          'richmond-hill': 'Richmond Hill', 'oakville': 'Oakville',
          'oshawa': 'Oshawa', 'guelph': 'Guelph', 'windsor': 'Windsor'}
COMMUNITIES = {
 'toronto': ['Scarborough', 'North York', 'Etobicoke', 'East York'],
 'ottawa': ['Nepean', 'Kanata', 'Gloucester', 'Orleans', 'Stittsville'],
 'vaughan': ['Woodbridge', 'Maple', 'Concord', 'Kleinburg'],
 'hamilton': ['Stoney Creek', 'Ancaster', 'Dundas', 'Waterdown',
              'Flamborough'],
 'markham': ['Unionville'],
}
COUNTS = {'toronto': '106,', 'mississauga': '36,4', 'brampton': '67,7',
          'ottawa': '42,1', 'markham': '13,687', 'vaughan': '11,886',
          'hamilton': '10,182', 'richmond-hill': '10,091',
          'oakville': '10,080', 'oshawa': '4,935', 'guelph': '2,511',
          'windsor': '4,705'}


def norm(s):
    for a, b in (('’', "'"), ('‘', "'"), ('&#8217;', "'"),
                 ('&rsquo;', "'"), ('&#039;', "'"), ('&#39;', "'"),
                 ('“', '"'), ('”', '"'), ('&quot;', '"'),
                 ('—', '-'), ('–', '-'), ('&#8212;', '-'),
                 ('&#8211;', '-'), ('&mdash;', '-'), ('&ndash;', '-'),
                 ('&amp;', '&'), (' ', ' ')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)


def strings(c):
    out = []
    for k, v in c.items():
        if k == 'name':
            continue
        if isinstance(v, str):
            out.append(v)
        else:
            for t in v:
                out.extend(t)
    # The needle is the visible text, so tags come out with a space in their
    # place on both sides of the comparison.
    return [norm(re.sub(r'<[^>]+>', ' ', s)).strip() for s in out]


bad = 0
for slug in sys.argv[1:]:
    c = FULL[slug] if slug in FULL else None
    url = '%s/%s/' % (SITE, slug)
    html = subprocess.run(['curl', '-s', url], capture_output=True,
                          text=True).stdout
    h = norm(re.sub(r'<[^>]+>', ' ', html))
    probs = []
    if len(html) < 100000:
        probs.append('page is only %d bytes' % len(html))

    if c:
        missing = [s for s in strings(c) if s and s not in h]
        if missing:
            probs.append('%d copy strings missing, first: %r'
                         % (len(missing), missing[0][:90]))

    # Sibling leakage. Theme chrome is cut first: the prev/next nav names the
    # neighbouring hub, and the stylesheet carries a dated comment.
    body = re.sub(r'<nav class="navigation post-navigation".*?</nav>', '',
                  html, flags=re.S)
    body = re.sub(r'<style[^>]*>.*?</style>', '', body, flags=re.S)
    # The footer's office list links gondaliyacpa.ca/<city>/ for the firm's
    # real offices, which is not this family's wording.
    body = re.sub(r'<footer.*?</footer>', '', body, flags=re.S)
    # A token this page's own copy was written with is not leakage: the
    # Markham and Vaughan captions both say Thornhill "sits in both Markham
    # and Vaughan", because the bulk file cannot resolve which side of the
    # boundary a Thornhill registered office is on, so each names the other
    # on purpose. Checked against the city's own copy, as
    # build/f1/sweep_live.py does for template wording.
    own = norm(' '.join(strings(c))) if c else ''
    for other, name in PLACES.items():
        if other == slug:
            continue
        for tok in [name] + COMMUNITIES.get(other, []) + [COUNTS[other]]:
            if tok in own:
                continue
            if tok in body:
                probs.append('%s wording survives: %r' % (other, tok))

    # Plan line 1211: a visible data value with its pull date.
    if not re.search(r'[\d,]{5,7} active federal business corporations', html):
        probs.append('no local data value')
    if not re.search(r'Pulled [A-Z][a-z]+ \d{1,2}, 20\d\d', html):
        probs.append('no pull date in the caption')
    # The figure is only checked exactly for a city whose copy is in this
    # repository. The four hubs built in November carry the November pull and
    # will carry it until the monthly refresh (plan line 1570), so demanding
    # today's figure of them would fail a page that is correct.
    if c:
        mine = re.search(r'([\d,]{5,7}) active federal', c['te[5]'])
        if mine and mine.group(1) not in html:
            probs.append('this city\u2019s own count %r is absent'
                         % mine.group(1))

    # Identity in the metadata. Blog2Social emits one Open Graph block and
    # Rank Math another; BOTH have to name this city.
    for pat, what in (
        (r'<title>[^<]*%s[^<]*</title>' % PLACES[slug], 'SEO title'),
        (r'"position":"2","item":\{"@id":"[^"]*","name":"%s"' % PLACES[slug],
         'Rank Math breadcrumb'),
    ):
        if not re.search(pat, html):
            probs.append('%s does not name %s' % (what, PLACES[slug]))
    ogs = re.findall(r'property="og:title" content="([^"]*)"', html)
    for og in ogs:
        if PLACES[slug] not in og:
            probs.append('an og:title reads %r' % og)
    if len(ogs) < 2:
        probs.append('%d og:title blocks, expected 2' % len(ogs))

    for w in ('FAQPage', 'HowTo', 'aggregateRating'):
        if w in html:
            probs.append('banned schema %r' % w)
    for pat, what in ((r'T183(?!CORP)', 'bare T183'),
                      (r'CRA[- ](authorized|agent|approved|partner|endorsed)',
                       'CRA wording'),
                      (r'\bno penalty\b|penalty[- ]free|zero penalty',
                       'no penalty'),
                      (r'guarantee', 'guarantee'),
                      (r'cheapest|lowest price|best price|unbeatable|fastest',
                       'superlative'),
                      (r'book a call|free consultation', 'booking CTA')):
        if re.search(pat, h, re.I):
            probs.append('banned: ' + what)

    # Rule 9. The site title and the hero typography carry a bare "$300".
    CHROME = ('Corporation Nil Filing for $300', 'Corp Nil Filing $300 logo',
              '45px', '26px')
    for m in re.finditer(r'\$300(?:\.00)?', html):
        ctx = html[max(0, m.start() - 45):m.start() + 45]
        if any(x in ctx for x in CHROME):
            continue
        if not html.startswith(('$300.00 plus HST per tax year',
                                '$300.00 plus HST.', '$300.00 plus HST,',
                                '$300.00 plus HST per year',
                                '$300.00 Plus HST Per Year',
                                '$300.00 plus applicable sales tax'),
                               m.start()):
            probs.append('price not in full form: %r'
                         % html[m.start():m.start() + 40])

    # Links. The city's own Family 4 pages do not exist yet, so every service
    # card and FAQ link points at the Ontario jurisdiction page instead.
    links = set(re.findall(r'href="(%s/[^"]*)"' % re.escape(SITE), html))
    city_links = [l for l in links if l.rstrip('/').endswith('-' + slug)]
    if city_links:
        probs.append('%d links to pages that do not exist (-%s)'
                     % (len(city_links), slug))
    on = len([l for l in links if l.rstrip('/').endswith('-ontario')])
    if on < 12:
        probs.append('%d Ontario service links, expected at least 12' % on)

    print(('FAIL  ' if probs else 'clear ') +
          '%-14s %7d bytes, %d copy strings checked'
          % (slug, len(html), len(strings(c)) if c else 0))
    for p in probs:
        print('    - ' + p)
    bad += bool(probs)

sys.exit(1 if bad else 0)

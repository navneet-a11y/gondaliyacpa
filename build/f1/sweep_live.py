"""Live verification sweep for a Family 1 page.

Checks, on the rendered HTML rather than on the stored post:
  every copy string from vertical_copy.py is present; no template 2682 wording
  survives anywhere, excerpt and breadcrumb included; the breadcrumb and
  Service JSON-LD name this page; two JSON-LD blocks and no third; no FAQPage,
  HowTo or aggregateRating; the accordion carries ten items; the price lines
  appear in their full form; "registered EFILE electronic filer" and no other
  CRA wording; no bare T183; CO-17 and AT1 each named.

Quotes and dashes are normalised on BOTH sides before comparing. Batch 12's
sweep first reported misses on all ten pages because WordPress texturizes a
straight apostrophe into a curly one on output: the pages were right and the
comparison was wrong.

Usage: python3 sweep_live.py <slug> [...]
"""
import re, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vertical_copy import VERTICALS

SITE = 'https://corpnilfilingfor300.ca'
TPL = 'numbered-holding-corporations'


def norm(s):
    for a, b in (('’', "'"), ('‘', "'"), ('&#8217;', "'"),
                 ('&rsquo;', "'"), ('&#039;', "'"), ('&#39;', "'"),
                 ('“', '"'), ('”', '"'), ('&#8220;', '"'),
                 ('&#8221;', '"'), ('&quot;', '"'), ('—', '-'),
                 ('–', '-'), ('&#8212;', '-'), ('&#8211;', '-'),
                 ('&mdash;', '-'), ('&ndash;', '-'), ('&amp;', '&'),
                 (' ', ' ')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)


def flat(v):
    out = []
    def w(x):
        if isinstance(x, str):
            out.append(x)
        else:
            for i in x:
                w(i)
    for k in v:
        # 'title' and 'title_hook' are Rank Math fields, never body copy:
        # title_hook is the retired hand-written SEO title, kept only for
        # the record. 'fee' and 'overflow' are the sales-tax migration's
        # mechanism; the fee reaches the page through geo_html and schema.
        if k in ('title', 'title_hook', 'kw', 'short', 'plural',
                 'fee', 'overflow'):
            continue
        w(v[k])
    return [s for s in out if len(s) >= 12]


bad = 0
for slug in sys.argv[1:]:
    v = VERTICALS[slug]
    url = '%s/nil-t2-filing-for-%s/' % (SITE, slug)
    html = subprocess.run(['curl', '-s', url], capture_output=True,
                          text=True).stdout
    h = norm(html)
    probs = []
    if len(html) < 20000:
        probs.append('page is only %d bytes' % len(html))
    missing = [s for s in flat(v) if norm(s) not in h]
    if missing:
        probs.append('%d copy strings missing, first: %r'
                     % (len(missing), missing[0][:90]))
    # Template wording and the template's own slug must be gone -- except on
    # the template itself. Post 2682 IS the numbered-holding page as well as
    # the page every other F1 vertical is duplicated from, so its own wording
    # belongs there and this check does not apply to it.
    # A phrase this page's own copy was written with is not leftover template
    # text: numbered-corporations carries an FAQ contrasting itself with a
    # numbered holding corporation on purpose, so the phrase is skipped there.
    # Astra's prev/next post navigation names the two neighbouring posts in
    # the nil_vertical order. On the page next to post 2682 in that order
    # that is the numbered-holding page, by title and by URL, and it is
    # theme chrome rather than copy -- the same reasoning as CHROME below.
    # It is cut out before the wording check and nowhere else.
    nav = re.compile(r'<nav class="navigation post-navigation".*?</nav>',
                     re.S)
    body = norm(nav.sub('', html))
    if slug != TPL:
        own = norm(' '.join(flat(v)))
        for w in ('numbered holding corporation', 'Numbered Holding',
                  TPL, 'A numbered holding corporation files a T2'):
            if norm(w) in own:
                continue
            if norm(w) in body:
                probs.append('template 2682 wording survives: %r' % w)
    # this page's own identity in the graph
    for w in ('#service', '#breadcrumb', 'nil-t2-filing-for-%s/' % slug):
        if w not in html:
            probs.append('missing from the graph: %r' % w)
    # Rank Math's own BreadcrumbList, which is separate from the hand-built
    # graph above, takes its last crumb from rank_math_breadcrumb_title. A
    # duplicate of 2682 inherits that field, so a page published without it
    # being set names "Numbered Holding Corporations" as itself. Five pages
    # did until 2026-12-08. What the crumb has to do is name THIS page: since
    # task 22 switched every F1 page to the family pattern, the live crumb
    # reads "Nil T2 Filing for <Name> Corporations". The short form is still
    # accepted, because older pages were written that way; anything else,
    # and the template's own wording above all, is the defect this catches.
    crumb = re.search(r'"position":"2","item":\{"@id":"[^"]*","name":'
                      r'"([^"]*)"', html)
    short = v['title'].replace('Nil T2 Filing for ', '')
    family = 'Nil T2 Filing for %s' % short
    if not crumb:
        probs.append('no Rank Math breadcrumb crumb 2 found')
    elif norm(crumb.group(1)) not in (norm(short), norm(family)):
        probs.append('breadcrumb names %r, expected %r or %r'
                     % (crumb.group(1), family, short))
    n_ld = html.count('application/ld+json')
    if n_ld != 2:
        probs.append('%d JSON-LD blocks, expected 2' % n_ld)
    for w in ('FAQPage', 'HowTo', 'aggregateRating'):
        if w in html:
            probs.append('banned schema %r' % w)
    # Every CTA must be a real link. Until 2026-12-07 twelve of the thirteen
    # buttons on every F1 page rendered as <a role="button"> with no href,
    # because the button widgets' link setting was empty in template 2682 and
    # all 55 pages are duplicates of it. Targets match /toronto/ and the home
    # page, which carry the identical button text already linked.
    btns = re.findall(r'(<a class="elementor-button[^>]*>)\s*'
                      r'<span class="elementor-button-content-wrapper">\s*'
                      r'(?:<span[^>]*>)?\s*'
                      r'<span class="elementor-button-text">([^<]*)</span>',
                      html, re.S)
    WANT = {'Start Nil T2 Filing NOW': SITE + '/form/',
            'See the price': SITE + '/pricing/',
            'Start now and enter your corporation name': SITE + '/form/'}
    for tag, txt in btns:
        txt = txt.strip()
        href = re.search(r'href="([^"]*)"', tag)
        if not href:
            probs.append('button has no href (not clickable): %r' % txt)
        elif txt in WANT and href.group(1) != WANT[txt]:
            probs.append('button %r points at %r, expected %r'
                         % (txt, href.group(1), WANT[txt]))
    if len(btns) != 13:
        probs.append('%d buttons, expected 13' % len(btns))

    items = len(re.findall(r'e-n-accordion-item', html))
    if items < 10:
        probs.append('%d accordion item markers, expected at least 10' % items)
    # Site chrome carries the brand, which IS the domain name: the site title,
    # the logo alt text, the two RSS feed titles and a CSS comment. Those are
    # on all 55 F1 pages and on every other page of the site; they are not a
    # price. Rule 9 governs the prices the page quotes, checked below.
    CHROME = ('Corporation Nil Filing for $300', 'Corp Nil Filing $300 logo',
              'a short price ("$300.00" at 45px)')
    for m in re.finditer(r'\$300(?:\.00)?', html):
        if any(c in html[m.start() - 40:m.start() + 40] for c in CHROME):
            continue
        if not (html.startswith('$300.00 plus HST per tax year', m.start())
                or html.startswith('$300.00 plus HST.', m.start())
                or html.startswith('$300.00 plus HST fee', m.start())
                or html.startswith('$300.00 plus HST and', m.start())
                or html.startswith('$300.00 plus HST per year', m.start())
                or html.startswith('$300.00", "priceCurrency', m.start())):
            probs.append('price not in full form: %r'
                         % html[m.start():m.start() + 40])
            break
    for m in re.finditer(r'EFILE', html):
        if not html.startswith('EFILE electronic filer', m.start()):
            probs.append('EFILE outside the approved phrase')
            break
    if re.search(r'\bT183\b(?!CORP)', html):
        probs.append('bare T183')
    for w in ('CO-17', 'AT1'):
        if w not in html:
            probs.append('%s not named' % w)
    for w in ('cra authorized', 'authorized by cra', 'cra approved',
              'cra agent', 'cheapest', 'guarantee'):
        if w in h.lower():
            probs.append('banned phrase %r' % w)
    print(('FAIL  ' if probs else 'clear ') + '%-34s %6d bytes, %3d copy '
          'strings checked' % (slug, len(html), len(flat(v))))
    for p in probs:
        print('    -', p)
        bad = 1
sys.exit(bad)

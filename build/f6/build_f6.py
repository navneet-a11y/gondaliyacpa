"""Family 6, best and route listicles. The pilot page, one of 38.

WHY THIS PAGE FIRST. Plan line 1271 makes it the family's flagship: the head
keyword `how to choose a nil t2 filing service canada`, 90 a month, Commercial
intent, mapped to `/best/nil-t2-filing-services-in-canada/` with the click path
"Listicle to /pricing/ to /". It is also the page whose apparatus the other 37
reuse, so building it first settles that once.

THE URL. Appendix A lists 38 root-level F6 slugs (`/best-way-to-file-a-nil-t2-
online-in-canada/`, `/cheapest-way-to-...`). Four other places say
`/best/<listicle>/`: lines 1144, 1167, 1214 and 1271. Line 313 settles it rather
than the count of mentions -- the `nil_listicle` post type is registered with
rewrite slug `best`, so `/best/<slug>/` is the only URL the CPT can produce, and
the live site confirmed it. Appendix A's root slugs would also run at the Family
4 catch-all rewrite and its reserved-slug list (line 325).

THE TITLE, AND RULE 4. Plan line 35 reads "Never say we are the cheapest or the
best." That is a first-person claim ban, not a word ban, and it has to be:
Appendix A's own slugs carry "best" or "cheapest" 38 times and line 1167 writes
the title "Best Ways to Catch Up Unfiled Corporate Tax Returns". This page takes
the narrow reading and then does not lean on it. The URL carries `best` only
because the rewrite forces it; the title, H1 and every H2 carry the keyword with
no superlative at all.

NO COMPETITOR IS NAMED, AND NO COMPETITOR PRICE APPEARS. Navneet decided this on
2026-11-30, after the page had published with a seven-row published-price table
built from plan lines 1568 and 1569.

  He asked whether the entries priced below ours should come out. They should
  not come out *selectively*: the table's own caption said it carried published
  prices, so deleting every entry under $300.00 would have left H&R Block at
  $449.00 as the only competitor, on a page that still read as a market
  comparison. That is a claim by selection, and it is harder to defend than a
  claim in words because nothing on the page would have been false. CPA Ontario
  Rule 217 is what the plan points at for exactly this, at lines 1214, 1215 and
  2218, with Sharad Gondaliya in the review seat.

  So the whole table came out instead of part of it, and the page now compares
  ROUTES rather than providers. That is squarely within the family, which plan
  line 1214 calls "best and ROUTE listicles", and it is what the keyword asks:
  "how to choose", not "who is cheapest". The head-to-head published prices
  remain on the six Family 7 `/compare/` brand pages, where each is one against
  one and inherently balanced, and the route comparison this page links carries
  links to all six.

  gate.py now enforces the decision structurally: a page that names any of the
  six competitors must carry the complete dated table for all of them, and a
  page that names none must carry no competitor price and no price stamp. The
  partial table -- the risky version -- cannot pass either branch.

THE DESIGN. `listicle.css` is the Family 7 stylesheet, extracted byte for byte
from build/f7/diy-vs-cpa-nil-t2.html (sha256 ce0140e9e613). F7 is the sibling
family, so the listicle reuses it rather than introducing a third design system
beside `si-*` and Family 2's `ei-*`. The body uses only si- classes it defines.
"""
import io, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://corpnilfilingfor300.ca'
FORM = SITE + '/form/'
PRICE = '$300.00 plus applicable sales tax per tax year'
OVERFLOW = '$350.00 plus applicable sales tax per year'
REVIEWED = 'November 30, 2026'
ISO = '2026-11-30'

SLUG = 'nil-t2-filing-services-in-canada'
URL = SITE + '/best/' + SLUG + '/'
H1 = 'How to Choose a Nil T2 Filing Service in Canada'
TITLE = 'How to Choose a Nil T2 Filing Service in Canada'
DESC = ('The four routes to getting a nil T2 filed, what each asks of you, and '
        'the six questions a price does not answer. No provider is named and '
        'none is ranked.')
KW = 'how to choose a nil t2 filing service canada'

# The four routes, which is what a route listicle lists. The price column says
# what the price is FOR rather than what it is: a licence, an hourly rate, a
# monthly plan and a per-return fee are not comparable figures, and that
# incomparability is the point the page makes. Only our own fee is a figure,
# because it is ours to state.
ROUTES = [
 ('File it yourself with certified software',
  'The GIFI coding, the schedule selection, the year-end check and the whole '
  'return',
  'The corporation, through CRA Corporation Internet Filing',
  'A software licence, priced by the product rather than by the return',
  False),
 ('A tax preparer or bookkeeper',
  'You hand over the records; the preparer does the return',
  'The preparer, if they are a registered EFILE electronic filer',
  'Usually an hourly rate or a quoted fee, so the figure depends on the hours',
  False),
 ('An accounting firm on an ongoing engagement',
  'You hand over the records; bookkeeping is usually bundled in',
  'The firm, as a registered EFILE electronic filer',
  'Usually a monthly or annual plan, in which the return is one item',
  False),
 ('A fixed-fee nil return service, which is this one',
  'You give the corporation name and the years; the return is prepared for you',
  'Gondaliya CPA Professional Corporation, a registered EFILE electronic filer',
  PRICE + ', one price for one tax year',
  True),
]

QUESTIONS = [
 'Is the person who transmits the return a registered EFILE electronic filer? '
 'Electronic filing is mandatory for virtually all corporations for a tax year '
 'beginning after 2023, so the question is not whether the return is '
 'transmitted electronically but who transmits it.',
 'Is the price for one tax year, or for a year of service? Each unfiled tax '
 'year is its own return, so a corporation with four quiet years behind it is '
 'buying four returns.',
 'Who does the GIFI coding and who selects the schedules? A zero-activity '
 'return is not an empty return: the balance sheet still carries share capital '
 'issued on incorporation, any shareholder loan, and retained earnings brought '
 'forward.',
 'What happens if the first transmission is refused? A refused transmission is '
 'not a filed return, so the tax year stays exactly as open as it was.',
 'Is the year actually nil? A holding corporation with investment income, a '
 'rental corporation and a corporation that paid or received a dividend are '
 'not nil, and a service priced for a nil return is not priced for those.',
 'Which filings does the price not cover? A nil T2 is the federal corporate '
 'income tax return and nothing else: not an Ontario annual return, not a '
 'federal Corporations Canada annual return at $12.00, not an Alberta AT1, not '
 'a Quebec CO-17, and not a nil GST/HST or payroll filing.',
]

FAQ = [
 ('Does this page name particular filing services?',
  'No. It compares the four routes rather than the providers, and it ranks '
  'neither. Where the question is what a named provider charges, the '
  'published-price comparisons on this site set each one beside our own fee.'),
 ('What is the comparable figure?',
  'The price per tax year. A software licence, an hourly rate, a monthly plan '
  'and a per-return fee are four different things, and only the last of them '
  'is a price for a return.'),
 ('Is a CPA required to file a nil T2?',
  'No. A corporation may file its own return. CPA preparation is what a fee '
  'buys rather than something the rules demand.'),
 ('Is one price always one tax year?',
  'Not necessarily, and it is the question worth asking first. On this site '
  'the fee is ' + PRICE + ', and each unfiled year is its own return at that '
  'fee.'),
 ('Can I file four unfiled years at once?',
  'Each is its own return for its own tax year, prepared oldest first so the '
  'closing balances of one open the next. Four quiet years are four returns on '
  'every route.'),
 ('What is not covered by a nil T2 fee here?',
  'A year that was not quiet. A holding corporation with investment income, a '
  'rental corporation and a corporation that paid or received a dividend are '
  'handled by Gondaliya CPA Professional Corporation at gondaliyacpa.ca at '
  + OVERFLOW + '.'),
 ('Do I still owe a provincial return?',
  'Alberta has its own AT1 and Quebec its own CO-17, and each is a separate '
  'return from the federal T2 whoever files it.'),
 ('Which tool should I run first?',
  'The <a href="' + SITE + '/tools/nil-t2-eligibility-checker/">nil T2 '
  'eligibility checker</a>, which settles whether the year is nil before the '
  'price of filing it matters.'),
]

DISCLAIMER = ('This page compares routes rather than providers. No competitor '
              'is named and no competitor price appears on it.')


def route_row(name, you, who, price, ours):
    cls = ' class="si-hl"' if ours else ''
    return ('<tr%s><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
            % (cls, name, you, who, price))


def render():
    css = io.open(os.path.join(HERE, 'listicle.css'), encoding='utf-8').read()
    p = ['<!-- wp:html -->\n', css.rstrip('\n'), '\n']

    p.append('<div class="si-hero"><div class="si-hero-inner">'
             '<div class="si-hero-eyebrow">How to Choose &#183; Nil T2 Filing '
             '&#183; Canada</div>'
             '<h1>How to Choose a <span>Nil T2 Filing Service</span> in Canada</h1>'
             '<p class="si-hero-sub">Four routes to getting a quiet year filed, '
             'what each one asks of you, and the six questions a price does not '
             'answer.</p>'
             '<div class="si-hero-btns">'
             '<a class="si-btn-blue" href="' + FORM + '">Start Nil T2 Filing '
             'NOW</a>'
             '<a class="si-btn-dark" href="' + SITE + '/pricing/nil-t2-filing-'
             'cost/">What This Fee Covers</a>'
             '</div></div></div>\n')

    p.append('<div class="si-section si-meta"><div class="si-wrap">'
             '<div class="si-answer"><h2>Quick Answer</h2><p>Start with the '
             'route rather than the price, because the four routes are priced '
             'in four different units and the figures are not comparable until '
             'you reduce them to one: the price per tax year. Each unfiled tax '
             'year is its own return, so a corporation with four quiet years '
             'behind it is buying four returns on every route. A corporation '
             'may also file its own return, and electronic filing is mandatory '
             'either way for a tax year beginning after 2023. The fee on this '
             'site is ' + PRICE + ', covering the return, its schedules where '
             'required, a CPA Ontario review and transmission by a registered '
             'EFILE electronic filer.</p></div>\n'
             '<nav class="si-crumb" aria-label="Breadcrumb">'
             '<a href="' + SITE + '/">Nil T2 filing in Canada</a> &rsaquo; '
             '<a href="' + SITE + '/pricing/">Nil T2 filing price</a> &rsaquo; '
             '<span aria-current="page">' + H1 + '</span></nav>\n'
             '<p class="si-by">Written and reviewed by <a href="' + SITE
             + '/sharad-gondaliya-cpa/">Sharad Gondaliya, CPA (Ontario)</a>, '
             'CPA Ontario Membership 61040184.</p>\n'
             '<p class="si-rev">Last reviewed: ' + REVIEWED + '</p>\n'
             '</div></div>\n')

    p.append('<div class="si-section si-lead"><div class="si-wrap article">\n'
             '<h2 class="si-h2">Why the Prices Do Not Line Up</h2>\n'
             '<p>Put four quotes for a nil T2 side by side and the figures look '
             'comparable. They usually are not, because they are prices for '
             'four different things. One is a software licence, priced by the '
             'product. One is an hourly rate, so the figure depends on the '
             'hours. One is a monthly or annual plan in which the return is a '
             'single item among many. One is a fee for a return.</p>\n'
             '<p>Reduce all four to the same unit and the comparison starts to '
             'mean something. The unit is the price per tax year, because the '
             'tax year is what is actually being filed. A corporation with four '
             'unfiled quiet years is buying four returns whichever route it '
             'takes, and a figure quoted for a year of service is not a figure '
             'for four returns.</p>\n'
             '<p>This page names no provider and ranks none. What a price does '
             'not settle at all is whether the year is nil in the first place: '
             'the <a href="' + SITE + '/tools/nil-t2-eligibility-checker/">nil '
             'T2 eligibility checker</a> answers that, and the <a href="' + SITE
             + '/guides/how-to-file-a-nil-t2-return/">guide to filing a nil T2 '
             'return</a> sets out the sequence every route follows.</p>\n'
             '</div></div>\n')

    p.append('<div class="si-section-alt" id="the-routes">'
             '<div class="si-wrap article">\n'
             '<h2 class="si-h2">The Four Routes, and What Each Asks of You</h2>\n'
             '<table class="si-tbl"><thead><tr>'
             '<th scope="col">Route</th>'
             '<th scope="col">What you do</th>'
             '<th scope="col">Who transmits the return</th>'
             '<th scope="col">What the price is for</th></tr></thead><tbody>\n'
             + '\n'.join(route_row(*r) for r in ROUTES)
             + '\n</tbody></table>\n'
             '<p>Read the third column before the fourth. Whoever transmits the '
             'return has to be a registered EFILE electronic filer, or the '
             'corporation transmits it itself through CRA Corporation Internet '
             'Filing. That is the one structural difference between the routes; '
             'the rest is who does the work.</p>\n'
             '<div class="si-info"><p>Our own figure is our <a href="' + SITE
             + '/pricing/nil-t2-filing-cost/">published fee</a>. The other '
             'three rows describe how that kind of route is priced rather than '
             'what any particular provider charges, because that varies by '
             'provider and by the work.</p></div>\n'
             '</div></div>\n')

    p.append('<div class="si-section"><div class="si-wrap article">\n'
             '<h2 class="si-h2">Six Questions to Ask Whichever Route You Take</h2>\n'
             '<p>These apply to filing the return yourself as much as to buying '
             'the work, and none of them is answered by a price:</p>\n'
             '<ul class="si-check">\n'
             + '\n'.join('<li>' + q + '</li>' for q in QUESTIONS)
             + '\n</ul>\n'
             '<div class="si-warn"><p>A corporation may file its own corporate '
             'tax return. No rule reserves a nil T2 for an accountant, and '
             'nothing on this page should be read as saying otherwise.</p></div>\n'
             '<p>The <a href="' + SITE + '/compare/diy-vs-cpa-nil-t2/">'
             'route comparison between filing it yourself and a CPA-filed '
             'return</a> takes the first question further and links the '
             'published-price comparisons for the named providers, the '
             '<a href="' + SITE + '/tools/unfiled-years-cost-calculator/">'
             'unfiled years cost calculator</a> takes the second, and the '
             '<a href="' + SITE + '/tools/penalty-on-zero-balance-owing-checker/">'
             'penalty on a zero balance owing checker</a> sorts what a late '
             'quiet year actually costs.</p>\n'
             '<div class="si-info"><p>Gondaliya CPA Professional Corporation is '
             'a registered EFILE electronic filer. Returns are prepared and '
             'transmitted in Canada. Credentials are never shared and never '
             'used offshore.</p></div>\n'
             '</div></div>\n')

    p.append('<div class="si-section-dark"><div class="si-wrap">\n'
             '<h2 class="si-h2c" style="color:#fff;">What the Fee Here '
             'Covers</h2>\n'
             '<p style="text-align:center;color:rgba(255,255,255,0.65);'
             'max-width:680px;margin:0 auto;">' + PRICE + ', one price for one '
             'tax year.</p>\n'
             '<div class="si-cards" style="margin-top:28px;">\n'
             '<div class="si-card"><h3>One price, one tax year</h3><p>Each '
             'unfiled year is its own return at the same fee, prepared oldest '
             'first so the closing balances of one open the next.</p></div>\n'
             '<div class="si-card"><h3>The schedules are inside the fee</h3>'
             '<p>GIFI Schedules 100, 125 and 141 where required, Schedule 50, '
             'Schedule 24 on a first return, Schedule 8 and loss '
             'continuity.</p></div>\n'
             '<div class="si-card"><h3>What is not inside the fee</h3><p>A year '
             'that was not quiet, and every filing that is not the federal '
             'return. Those years are handled at gondaliyacpa.ca at '
             + OVERFLOW + '.</p></div>\n'
             '</div>\n'
             '<div style="text-align:center;margin-top:28px;">'
             '<a class="si-btn-blue" href="' + FORM + '">Start Nil T2 Filing '
             'NOW</a></div>\n'
             '</div></div>\n')

    p.append('<div class="si-section"><div class="si-wrap article">\n'
             '<h2 class="si-h2">Frequently Asked Questions</h2>\n'
             '<div class="si-faq-list">\n'
             + '\n'.join('<details><summary>' + q + '</summary>'
                         '<div class="si-faq-a"><p>' + a + '</p></div></details>'
                         for q, a in FAQ)
             + '\n</div>\n'
             + '<p>Read next: <a href="' + SITE + '/compare/nil-t2-filing-vs-t2-'
             'short-filing/">Nil T2 Filing vs T2 Short Filing</a>, which '
             'settles whether it is the tax year or the form that is in '
             'question before any of the routes above matter.</p>\n'
             + '</div></div>\n')

    p.append('<div class="si-cta-bottom"><h2>Nil T2 Filing, ' + PRICE
             + '</h2><p>Type your corporation name, pick your unfiled years, '
             'pay, and sign Form T183CORP on a secure screen. Your CRA '
             'confirmation is emailed within 3 business days.</p>'
             '<div class="si-cta-feats">'
             '<div class="si-cta-feat">Registered EFILE electronic filer</div>'
             '<div class="si-cta-feat">Prepared and transmitted in Canada</div>'
             '<div class="si-cta-feat">Reviewed by a CPA Ontario member</div>'
             '<div class="si-cta-feat">One price per tax year</div></div>'
             '<a class="si-btn-blue" href="' + FORM + '">Start Nil T2 Filing '
             'NOW</a></div>\n')

    # WebPage and BreadcrumbList only. Hard rule 6 bars FAQPage, HowTo,
    # aggregateRating and review schema, and an ItemList on a page that
    # deliberately does not rank its entries would assert an order it does not
    # have.
    p.append('<script type="application/ld+json">{"@context": '
             '"https://schema.org", "@graph": [{"@type": "WebPage", "@id": "'
             + URL + '#webpage", "url": "' + URL + '", "name": "' + TITLE
             + '", "description": "' + DESC + '", "inLanguage": "en-CA", '
             '"dateModified": "' + ISO + '", "author": {"@type": "Person", '
             '"name": "Sharad Gondaliya", "honorificSuffix": "CPA", "url": "'
             + SITE + '/sharad-gondaliya-cpa/"}}, {"@type": "BreadcrumbList", '
             '"itemListElement": [{"@type": "ListItem", "position": 1, "name": '
             '"Nil T2 filing in Canada", "item": "' + SITE + '/"}, {"@type": '
             '"ListItem", "position": 2, "name": "Nil T2 filing price", "item": '
             '"' + SITE + '/pricing/"}, {"@type": "ListItem", "position": 3, '
             '"name": "' + H1 + '", "item": "' + URL + '"}]}]}</script>\n')
    p.append('<!-- /wp:html -->')
    return ''.join(p)


def manifest(html):
    """The publish payload, with the five meta keys plan line 313 registers on
    nil_listicle, plus the Astra layout meta every family sets.

    cnf_published_price_source_date is deliberately empty: the page carries no
    competitor published price, so there is no capture date to record, and a
    stale date left in the meta would imply one.
    """
    import json
    rows = [{'route': n, 'what_you_do': y, 'who_transmits': w,
             'what_the_price_is_for': pr, 'ours': bool(o)}
            for n, y, w, pr, o in ROUTES]
    return [{
      'slug': SLUG,
      'title': TITLE,
      'url': URL,
      'content': html,
      'faq_count': html.count('<details>'),
      'site-sidebar-layout': 'no-sidebar',
      'site-content-layout': 'page-builder',
      'ast-site-content-layout': 'full-width-container',
      'site-post-title': 'disabled',
      'ast-breadcrumbs-content': 'disabled',
      'ast-featured-img': 'disabled',
      'cnf_list_rows_json': json.dumps(
          {'rows': rows, 'kind': 'routes',
           'competitors_named': False, 'competitor_prices': False,
           'ranked': False,
           'note': 'Navneet 2026-11-30: the seven-row published-price table '
                   'was removed in full rather than in part. The head-to-head '
                   'prices remain on the six Family 7 /compare/ pages.'}),
      'cnf_published_price_source_date': '',
      'cnf_comparison_disclaimer': DISCLAIMER,
      'cnf_last_verified_et': ISO,
      'cnf_primary_keyword': KW,
      'rank_math_title': TITLE,
      'rank_math_description': DESC,
      'rank_math_focus_keyword': KW,
      'rank_math_breadcrumb_title': H1,
    }]


# ==========================================================================
# BATCH 2, the first four Appendix A listicles. Added 2026-12-07.
#
# The pilot above is untouched, deliberately: render() and manifest() are the
# same code paths they were, so regenerating reproduces the live page byte for
# byte. This is the convention the Family 5 batch 2 entry set and it is what
# makes a regression visible. The records for the four new pages live in
# batch2.py; render2() is the generalised renderer that assembles one.
# ==========================================================================
import sys as _sys
if HERE not in _sys.path:
    _sys.path.insert(0, HERE)
import batch2
import batch3
import batch4
import batch5
import batch6
import batch7
import batch8
import batch9

def _cells(cells, ours):
    cls = ' class="si-hl"' if ours else ''
    return ('<tr%s>%s</tr>'
            % (cls, ''.join('<td>%s</td>' % c for c in cells)))


def _dates(r):
    """Which batch a record belongs to, and therefore its review date. Added
    for batch 3: render2() previously read the module-level B2_* constants, so
    adding a batch with a different date would have restamped the earlier one
    on the next build."""
    for mod in (batch2, batch3, batch4, batch5, batch6, batch7,
                batch8, batch9):
        if any(x is r for x in mod.PAGES):
            return mod.REVIEWED, mod.ISO
    raise KeyError(r.get('slug'))


def render2(r):
    """One batch 2 listicle. Same section order and the same si- classes as
    the pilot, so the family has one design; everything that differs between
    pages comes out of the record."""
    reviewed, iso = _dates(r)
    css = io.open(os.path.join(HERE, 'listicle.css'), encoding='utf-8').read()
    url = SITE + '/best/' + r['slug'] + '/'
    p = ['<!-- wp:html -->\n', css.rstrip('\n'), '\n']

    p.append('<div class="si-hero"><div class="si-hero-inner">'
             '<div class="si-hero-eyebrow">' + r['eyebrow'] + '</div>'
             '<h1>' + r['h1_html'] + '</h1>'
             '<p class="si-hero-sub">' + r['hero_sub'] + '</p>'
             '<div class="si-hero-btns">'
             '<a class="si-btn-blue" href="' + FORM + '">Start Nil T2 Filing '
             'NOW</a>'
             '<a class="si-btn-dark" href="' + SITE + r['btn2'][0] + '">'
             + r['btn2'][1] + '</a>'
             '</div></div></div>\n')

    p.append('<div class="si-section si-meta"><div class="si-wrap">'
             '<div class="si-answer"><h2>Quick Answer</h2><p>'
             + r['quick_answer'] + '</p></div>\n'
             '<nav class="si-crumb" aria-label="Breadcrumb">'
             '<a href="' + SITE + '/">Nil T2 filing in Canada</a> &rsaquo; '
             '<a href="' + SITE + '/pricing/">Nil T2 filing price</a> &rsaquo; '
             '<span aria-current="page">' + r['h1'] + '</span></nav>\n'
             '<p class="si-by">Written and reviewed by <a href="' + SITE
             + '/sharad-gondaliya-cpa/">Sharad Gondaliya, CPA (Ontario)</a>, '
             'CPA Ontario Membership 61040184.</p>\n'
             '<p class="si-rev">Last reviewed: ' + reviewed + '</p>\n'
             '</div></div>\n')

    p.append('<div class="si-section si-lead"><div class="si-wrap article">\n'
             '<h2 class="si-h2">' + r['lead_h2'] + '</h2>\n'
             + ''.join('<p>' + x + '</p>\n' for x in r['lead_paras'])
             + '</div></div>\n')

    p.append('<div class="si-section-alt" id="' + r['table_id'] + '">'
             '<div class="si-wrap article">\n'
             '<h2 class="si-h2">' + r['table_h2'] + '</h2>\n'
             '<table class="si-tbl"><thead><tr>'
             + ''.join('<th scope="col">%s</th>' % h for h in r['heads'])
             + '</tr></thead><tbody>\n'
             + '\n'.join(_cells(c, o) for c, o in r['rows'])
             + '\n</tbody></table>\n'
             + ''.join('<p>' + x + '</p>\n' for x in r['table_after'])
             + '<div class="si-info"><p>' + r['table_info'] + '</p></div>\n'
             '</div></div>\n')

    p.append('<div class="si-section"><div class="si-wrap article">\n'
             '<h2 class="si-h2">' + r['q_h2'] + '</h2>\n'
             '<p>' + r['q_intro'] + '</p>\n'
             '<ul class="si-check">\n'
             + '\n'.join('<li>' + q + '</li>' for q in r['questions'])
             + '\n</ul>\n'
             '<div class="si-warn"><p>' + r['warn'] + '</p></div>\n'
             + ('<div class="si-warn"><p>' + r['warn2'] + '</p></div>\n'
                if r.get('warn2') else '')
             + '<p>' + r['q_after'] + '</p>\n'
             '<div class="si-info"><p>' + r['q_info'] + '</p></div>\n'
             '</div></div>\n')

    p.append('<div class="si-section-dark"><div class="si-wrap">\n'
             '<h2 class="si-h2c" style="color:#fff;">' + r['dark_h2']
             + '</h2>\n'
             '<p style="text-align:center;color:rgba(255,255,255,0.65);'
             'max-width:680px;margin:0 auto;">' + r['dark_sub'] + '</p>\n'
             '<div class="si-cards" style="margin-top:28px;">\n'
             + ''.join('<div class="si-card"><h3>' + h + '</h3><p>' + b
                       + '</p></div>\n' for h, b in r['cards'])
             + '</div>\n'
             '<div style="text-align:center;margin-top:28px;">'
             '<a class="si-btn-blue" href="' + FORM + '">Start Nil T2 Filing '
             'NOW</a></div>\n'
             '</div></div>\n')

    p.append('<div class="si-section"><div class="si-wrap article">\n'
             '<h2 class="si-h2">Frequently Asked Questions</h2>\n'
             '<div class="si-faq-list">\n'
             + '\n'.join('<details><summary>' + q + '</summary>'
                         '<div class="si-faq-a"><p>' + a + '</p></div></details>'
                         for q, a in r['faq'])
             + '\n</div>\n'
             + '<p>Read next: <a href="' + SITE + '/compare/nil-t2-filing-vs-t2-'
             'short-filing/">Nil T2 Filing vs T2 Short Filing</a>, which '
             'settles whether it is the tax year or the form that is in '
             'question before any of the routes above matter.</p>\n'
             + '</div></div>\n')

    p.append('<div class="si-cta-bottom"><h2>Nil T2 Filing, ' + PRICE
             + '</h2><p>Type your corporation name, pick your unfiled years, '
             'pay, and sign Form T183CORP on a secure screen. Your CRA '
             'confirmation is emailed within 3 business days.</p>'
             '<div class="si-cta-feats">'
             '<div class="si-cta-feat">Registered EFILE electronic filer</div>'
             '<div class="si-cta-feat">Prepared and transmitted in Canada</div>'
             '<div class="si-cta-feat">Reviewed by a CPA Ontario member</div>'
             '<div class="si-cta-feat">One price per tax year</div></div>'
             '<a class="si-btn-blue" href="' + FORM + '">Start Nil T2 Filing '
             'NOW</a></div>\n')

    # WebPage and BreadcrumbList only, as the pilot. Hard rule 6 bars FAQPage,
    # HowTo, aggregateRating and review schema, and an ItemList would assert an
    # order none of these pages has.
    p.append('<script type="application/ld+json">{"@context": '
             '"https://schema.org", "@graph": [{"@type": "WebPage", "@id": "'
             + url + '#webpage", "url": "' + url + '", "name": "' + r['title']
             + '", "description": "' + r['desc'] + '", "inLanguage": "en-CA", '
             '"dateModified": "' + iso + '", "author": {"@type": "Person", '
             '"name": "Sharad Gondaliya", "honorificSuffix": "CPA", "url": "'
             + SITE + '/sharad-gondaliya-cpa/"}}, {"@type": "BreadcrumbList", '
             '"itemListElement": [{"@type": "ListItem", "position": 1, "name": '
             '"Nil T2 filing in Canada", "item": "' + SITE + '/"}, {"@type": '
             '"ListItem", "position": 2, "name": "Nil T2 filing price", "item": '
             '"' + SITE + '/pricing/"}, {"@type": "ListItem", "position": 3, '
             '"name": "' + r['h1'] + '", "item": "' + url + '"}]}]}</script>\n')
    p.append('<!-- /wp:html -->')
    return ''.join(p)


def manifest2(r, html):
    """Publish payload for one batch 2 listicle.

    cnf_published_price_source_date is empty on all four for the pilot's
    reason: none of them carries a competitor published price, so there is no
    capture date, and a date left in the meta would imply one.
    """
    import json
    rows = [{'cells': list(c), 'ours': bool(o)} for c, o in r['rows']]
    return {
      'slug': r['slug'],
      'title': r['title'],
      'url': SITE + '/best/' + r['slug'] + '/',
      'appendix_a_slug': r['appendix'],
      'content': html,
      'faq_count': html.count('<details>'),
      'site-sidebar-layout': 'no-sidebar',
      'site-content-layout': 'page-builder',
      'ast-site-content-layout': 'full-width-container',
      'site-post-title': 'disabled',
      'ast-breadcrumbs-content': 'disabled',
      'ast-featured-img': 'disabled',
      'cnf_list_rows_json': json.dumps(
          {'rows': rows, 'kind': 'routes', 'axis': r['table_h2'],
           'headers': r['heads'],
           'competitors_named': False, 'competitor_prices': False,
           'ranked': False}),
      'cnf_published_price_source_date': '',
      'cnf_comparison_disclaimer': batch2.DISCLAIMER,
      'cnf_last_verified_et': _dates(r)[1],
      'cnf_primary_keyword': r['kw'],
      'rank_math_title': r['title'],
      'rank_math_description': r['desc'],
      'rank_math_focus_keyword': r['kw'],
      'rank_math_breadcrumb_title': r['h1'],
    }


if __name__ == '__main__':
    import json
    html = render()
    io.open(os.path.join(HERE, SLUG + '.html'), 'w',
            encoding='utf-8').write(html)
    io.open(os.path.join(HERE, 'f6-manifest.json'), 'w',
            encoding='utf-8').write(
        json.dumps(manifest(html), indent=1) + '\n')
    n = len(re.findall(r'href="' + re.escape(SITE), html))
    print('%s  %d bytes  %d routes  %d outbound  %d FAQ'
          % (SLUG + '.html', len(html.encode()), len(ROUTES), n,
             html.count('<details>')))

    out = []
    for r in (batch2.PAGES + batch3.PAGES + batch4.PAGES + batch5.PAGES
              + batch6.PAGES + batch7.PAGES + batch8.PAGES
              + batch9.PAGES):
        h = render2(r)
        io.open(os.path.join(HERE, r['slug'] + '.html'), 'w',
                encoding='utf-8').write(h)
        out.append(manifest2(r, h))
        n = len(re.findall(r'href="' + re.escape(SITE), h))
        print('%s  %d bytes  %d rows  %d outbound  %d FAQ'
              % (r['slug'] + '.html', len(h.encode()), len(r['rows']), n,
                 h.count('<details>')))
    io.open(os.path.join(HERE, 'f6-manifest-render2.json'), 'w',
            encoding='utf-8').write(json.dumps(out, indent=1) + '\n')

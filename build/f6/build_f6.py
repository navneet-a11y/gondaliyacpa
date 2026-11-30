"""Family 6, best and route listicles. The pilot page, one of 38.

WHY THIS PAGE FIRST. Plan line 1271 makes it the family's flagship: the head
keyword `how to choose a nil t2 filing service canada`, 90 a month, Commercial
intent, mapped to `/best/nil-t2-filing-services-in-canada/` with the click path
"Listicle to /pricing/ to /". It is also the page whose price table the other 37
reuse, so building it first settles the apparatus once.

THE URL. Appendix A lists 38 root-level slugs (`/best-way-to-file-a-nil-t2-
online-in-canada/`, `/cheapest-way-to-...`). Four other places in the plan say
`/best/<listicle>/` instead: lines 1144, 1167, 1214 and 1271. Line 313 settles
it rather than the count of mentions -- the `nil_listicle` post type is
registered with rewrite slug `best`, so `/best/<slug>/` is the only URL the CPT
can produce. Appendix A's root slugs are not reachable without re-registering
the type, and root-level slugs would also run at the Family 4 catch-all rewrite
and its reserved-slug list (line 325). Logged as a deviation from Appendix A.

THE TITLE, AND RULE 4. Hard rule 4 at plan line 35 reads "Never say we are the
cheapest or the best." That is a first-person claim ban, not a word ban, and it
is what lets this family exist at all: Appendix A's own slugs carry "best" and
"cheapest" 38 times, and line 1167 writes the title "Best Ways to Catch Up
Unfiled Corporate Tax Returns". The compressed rule in CLAUDE.md reads as a word
ban, and plan line 2045 bans the bare word "cheapest" -- but line 2045 is the
Family 13 blog drafting prompt, not an F6 rule.

This page takes the narrow reading and then does not rely on it: the URL carries
`best` because the CPT rewrite forces it, and the title, H1 and every heading
carry the actual keyword with no superlative at all. Nothing on the page ranks
the providers, and no sentence says this service is cheaper or better than any
of them. That is the pattern offered for the other 37 and it is Sharad
Gondaliya's to accept or reject under Rule 217 before any of them is built.

THE PUBLISH GATE. Line 1214: "No listicle publishes without published prices
and published features for every entry and no negative claim." The prices are
the plan's own, line 1568 and 1569, "Prices checked September 20, 2026", the
same set the twenty Family 7 pages carry. Line 2217 wants them re-captured
monthly and today is November 30, 2026, so the set is ten weeks old. The page is
therefore BUILT AND HELD: it states the capture date it has, and it does not
publish until Navneet re-captures. Same posture as the Toronto city hub, which
is built and held for the corporation count plan line 1211 demands.

THE FEATURE COLUMN. A published price is a figure, not a description, so for
five of the six providers the published price does not say what it covers. The
cell says exactly that, which is a fact about the source rather than about the
provider. This is the treatment the live /compare/corpnilfilingfor300-vs-
bluepeak/ page already uses and the reason it clears Rule 217.

NO EXTERNAL LINKS. Line 1528 requires any external competitor link to be
nofollow. The Family 7 brand pages carry none at all, which is the stronger
position: the providers are named, not linked. This page does the same.

THE DESIGN. `listicle.css` is the Family 7 stylesheet, extracted byte for byte
from build/f7/diy-vs-cpa-nil-t2.html (sha256 ce0140e9e613). F7 is the sibling
family -- comparison tables, a dated price stamp, highlight rows -- so the
listicle reuses it rather than introducing a third design system. The body uses
only si- classes that stylesheet defines.
"""
import io, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://corpnilfilingfor300.ca'
FORM = SITE + '/form/'
PRICE = '$300.00 plus applicable sales tax per tax year'
OVERFLOW = '$350.00 plus applicable sales tax per year'
REVIEWED = 'November 30, 2026'
ISO = '2026-11-30'
CHECKED = 'September 20, 2026'

SLUG = 'nil-t2-filing-services-in-canada'
URL = SITE + '/best/' + SLUG + '/'
H1 = 'How to Choose a Nil T2 Filing Service in Canada'
TITLE = 'How to Choose a Nil T2 Filing Service in Canada'
DESC = ('Seven published prices for a nil T2, each with the date it was '
        'recorded and what the published price does and does not state. No '
        'ranking and no negative claim.')
KW = 'how to choose a nil t2 filing service canada'

# Every row: provider, published price, what that published price states about a
# nil corporate return, the date it was recorded. Prices from plan line 1568
# except CloudTax, whose tiers were captured 2026-11-06 and are recorded in
# build/f7/gate.py's MONEY allowlist. Order is the order of plan line 1568, not
# price order: sorting by price would rank them, and ranking is the thing Rule
# 217 and hard rule 4 both reach.
NOT_STATED = 'Not stated in the published price'
ROWS = [
 ('This service', PRICE,
  'One price for one tax year, covering the return, its schedules where '
  'required, a CPA Ontario review, and electronic transmission by a registered '
  'EFILE electronic filer', REVIEWED, True),
 ('BluePeak', '$100.00', NOT_STATED, CHECKED, False),
 ('TurboTax', '$175.00', NOT_STATED, CHECKED, False),
 ('T2inc', '$199.00 and $299.00',
  'Two published figures, which the published price does not break down by '
  'what each covers', CHECKED, False),
 ('TaxDeep', '$200.00', NOT_STATED, CHECKED, False),
 ('H&amp;R Block', '$449.00', NOT_STATED, CHECKED, False),
 ('CloudTax', '$199.00',
  'Published as its nil tier, one of several published tiers', 'November 6, 2026',
  False),
]

QUESTIONS = [
 'Is the person who transmits the return a registered EFILE electronic filer? '
 'Electronic filing is mandatory for virtually all corporations for a tax year '
 'beginning after 2023, so the question is not whether the return is '
 'transmitted electronically but who transmits it.',
 'Is the published price for one tax year, or for a year of service? Each '
 'unfiled tax year is its own return, so a corporation with four quiet years '
 'behind it is buying four returns.',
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
 ('Does this page rank the services?',
  'No. The table is in the order the published prices were recorded, not in '
  'price order, and no row is marked as a recommendation.'),
 ('Why does the table not say what each price includes?',
  'Because a published price is a figure rather than a description. Where the '
  'published price does not state what it covers, the cell says so, which is a '
  'fact about the source rather than about the provider.'),
 ('How old are these figures?',
  'Each row carries the date it was recorded. Prices change, and a figure is '
  'only true as at its date.'),
 ('Is a CPA required to file a nil T2?',
  'No. A corporation may file its own return. CPA preparation is what a fee '
  'buys rather than something the rules demand.'),
 ('Is one price always one tax year?',
  'Not necessarily, and it is the question worth asking first. On this site '
  'the fee is ' + PRICE + ', and each unfiled year is its own return at that '
  'fee.'),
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


def row(provider, price, feature, date, ours):
    cls = ' class="si-hl"' if ours else ''
    return ('<tr%s><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
            % (cls, provider, price, feature, date))


def render():
    css = io.open(os.path.join(HERE, 'listicle.css'), encoding='utf-8').read()
    p = ['<!-- wp:html -->\n', css.rstrip('\n'), '\n']

    p.append('<div class="si-hero"><div class="si-hero-inner">'
             '<div class="si-hero-eyebrow">How to Choose &#183; Nil T2 Filing '
             '&#183; Canada</div>'
             '<h1>How to Choose a <span>Nil T2 Filing Service</span> in Canada</h1>'
             '<p class="si-hero-sub">Seven published prices with the date each '
             'was recorded, the six questions that decide which route suits a '
             'quiet corporation, and no ranking of anybody.</p>'
             '<div class="si-hero-btns">'
             '<a class="si-btn-blue" href="' + FORM + '">Start Nil T2 Filing '
             'NOW</a>'
             '<a class="si-btn-dark" href="' + SITE + '/pricing/nil-t2-filing-'
             'cost/">What This Fee Covers</a>'
             '</div></div></div>\n')

    p.append('<div class="si-section si-meta"><div class="si-wrap">'
             '<div class="si-answer"><h2>Quick Answer</h2><p>Compare published '
             'prices on the date each was recorded, then ask what the price is '
             'for. Each unfiled tax year is its own return, so the figure that '
             'matters is the price per tax year rather than the price on the '
             'page. A corporation may file its own return, and electronic '
             'filing is mandatory either way for a tax year beginning after '
             '2023. The fee on this site is ' + PRICE + ', covering the return, '
             'its schedules where required, a CPA Ontario review and '
             'transmission by a registered EFILE electronic filer.</p></div>\n'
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
             '<h2 class="si-h2">What a Published Price Can and Cannot Tell You</h2>\n'
             '<p>This page carries published prices and the date each one was '
             'recorded. That is a narrow thing to carry, and the narrowness is '
             'deliberate. A published price is a figure. It is not a quotation, '
             'it is not an offer, and on its own it does not say what the work '
             'includes.</p>\n'
             '<p>So the table below does two things and stops. It puts the '
             'figures side by side with their dates, and it says, cell by cell, '
             'where the published price does not state what it covers. That '
             'second part is a fact about the source rather than about the '
             'provider. Nothing here ranks anybody, and no row is '
             'marked as preferable to another.</p>\n'
             '<p>What a price does not settle is whether the year is nil at '
             'all. The <a href="' + SITE + '/tools/nil-t2-eligibility-checker/">'
             'nil T2 eligibility checker</a> answers that first, and the '
             '<a href="' + SITE + '/guides/how-to-file-a-nil-t2-return/">guide '
             'to filing a nil T2 return</a> sets out the sequence every route '
             'follows.</p>\n'
             '</div></div>\n')

    p.append('<div class="si-section-alt" id="published-prices">'
             '<div class="si-wrap article">\n'
             '<h2 class="si-h2">The Published Prices, Side by Side</h2>\n'
             '<p class="si-stamp">Prices checked ' + CHECKED + ', and CloudTax '
             'on November 6, 2026. Each figure is that provider&rsquo;s own '
             'published price on the date in its row, recorded by Sharad '
             'Gondaliya, CPA. None is a quotation, and none was obtained by '
             'enquiry. Our own figure is our <a href="' + SITE + '/pricing/'
             'nil-t2-filing-cost/">published fee</a>.</p>\n'
             '<table class="si-tbl"><thead><tr>'
             '<th scope="col">Service</th>'
             '<th scope="col">Published price</th>'
             '<th scope="col">What the published price states</th>'
             '<th scope="col">Recorded on</th></tr></thead><tbody>\n'
             + '\n'.join(row(*r) for r in ROWS)
             + '\n</tbody></table>\n'
             '<p>Read down the third column rather than the second. Five of the '
             'seven published prices do not say what they cover, which is why '
             'the price per tax year is the only figure the table can compare. '
             'A corporation with four unfiled quiet years is buying four '
             'returns whichever route it takes.</p>\n'
             '<div class="si-info"><p>Prices shown are the provider&rsquo;s '
             'published prices on the date in the caption. Published prices '
             'change, and a figure is true only as at its date.</p></div>\n'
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
             'return</a> takes the first question further, the <a href="' + SITE
             + '/tools/unfiled-years-cost-calculator/">unfiled years cost '
             'calculator</a> takes the second, and the <a href="' + SITE
             + '/tools/penalty-on-zero-balance-owing-checker/">penalty on a '
             'zero balance owing checker</a> sorts what a late quiet year '
             'actually costs.</p>\n'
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
             + '\n</div>\n</div></div>\n')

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


DISCLAIMER = ("Prices shown are the provider's published prices on the date "
              "in the caption.")


def manifest(html):
    """The publish payload, with the five meta keys plan line 313 registers on
    nil_listicle, plus the Astra layout meta every family sets."""
    import json
    rows = [{'service': p, 'published_price': pr, 'published_feature': f,
             'recorded_on': d, 'ours': bool(o)} for p, pr, f, d, o in ROWS]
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
          {'rows': rows, 'price_source': 'Plan line 1568 and 1569, the same '
           'set the twenty Family 7 pages carry; CloudTax captured 2026-11-06',
           'ranked': False, 'competitors_linked': False}),
      'cnf_published_price_source_date': '2026-09-20',
      'cnf_comparison_disclaimer': DISCLAIMER,
      'cnf_last_verified_et': ISO,
      'cnf_primary_keyword': KW,
      'rank_math_title': TITLE,
      'rank_math_description': DESC,
      'rank_math_focus_keyword': KW,
      'rank_math_breadcrumb_title': H1,
    }]


if __name__ == '__main__':
    import json
    html = render()
    out = os.path.join(HERE, SLUG + '.html')
    io.open(out, 'w', encoding='utf-8').write(html)
    io.open(os.path.join(HERE, 'f6-manifest.json'), 'w',
            encoding='utf-8').write(
        json.dumps(manifest(html), indent=1) + '\n')
    n = len(re.findall(r'href="' + re.escape(SITE), html))
    print('%s  %d bytes  %d rows  %d outbound  %d FAQ'
          % (SLUG + '.html', len(html.encode()), len(ROWS), n,
             html.count('<details>')))

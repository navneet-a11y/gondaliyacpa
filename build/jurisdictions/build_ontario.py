"""Restyle /ontario/ (page 516) to the /services/ card design.

Presentation only. Every sentence already on page 516 is reproduced verbatim,
including the two CRA figures, the Ontario Filing Note, all twelve child links
and all five questions. Nothing is dropped.

Three things are added, none removed: the trust strip, a heading over the
question block, and a one-line description plus an icon on each card, which the
card design needs in order to be the /services/ design.

Known deviation left alone deliberately: the byline still reads "By Sharad
Gondaliya, CPA, registered EFILE electronic filer", which does not satisfy 7.5
rule 3. That is wording, not design, and Navneet asked for design only. Logged
in docs/decisions.md for a separate sweep. Still true after the 2026-12-28
extension: Navneet again asked for sections, and said to keep what is present.

2026-12-28: extended to the full section set of the live Toronto hub, because
Navneet asked for /ontario/ to carry every section /toronto/ has. This is a
jurisdiction hub, not a city hub, so the sections are reproduced in this page's
own cnf- design rather than by running the Family 3 Elementor generator: page
516 was deliberately converted off Elementor in October, and converting it back
would re-create the edit lock that is still blocking the Toronto hub refresh.

Nothing already on the page was removed. Eight sections were added, in the
order the Toronto hub uses them:

  * a heading over the existing lead paragraph, "Nil T2 Filing for Ontario
    Corporations", which Toronto has and this page did not
  * the three value propositions: One Fee Per Tax Year, Every Unfiled Year
    Counts, Signed and Filed Online
  * What You Get for $300.00 in Ontario, the six fee cards
  * How Nil T2 Filing Works in Ontario, the four steps
  * Nil T2 Filing Price in Ontario
  * What the Fee Does Not Cover

The CRA figures stay as they are. Navneet was offered the Corporations Canada
count of 447,185 active federal corporations with an Ontario registered office,
derived 2026-12-28 from the same open-data file and method the twelve city hubs
use, and chose to keep the existing CRA assessment figures instead.

Duplication was watched. The page already carries an "Ontario Filing Note"
stating that the Ontario annual return is separate and not covered by the fee,
and Toronto states the same thing inside "What the Fee Does Not Cover". The
note is kept whole and the exclusion appears in the new section as one terse
bullet in a list, not as a second explanatory paragraph.
"""
import io, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://corpnilfilingfor300.ca'
FORM = SITE + '/form/'
CARDS = json.load(io.open(os.path.join(HERE, 'ontario-cards.json'), encoding='utf-8'))

# the stylesheet proven on the BC hub, reused rather than retyped
_bc = io.open(os.path.join(HERE, 'british-columbia.html'), encoding='utf-8').read()
CSS = _bc[:_bc.index('</style>') + len('</style>')]

def a(h, t):
    return '<a href="%s">%s</a>' % (h, t)


def _author():
    """The rich author/reviewedBy block the twelve sibling hubs carry.

    Found 2026-12-28: live page 516 has carried this block since the
    2026-12-10 edit, while this generator still emitted a four-key stub
    ({@type, name, honorificSuffix, url}). Publishing the generator's output
    would have silently deleted jobTitle, image, worksFor, knowsAbout, the
    three hasCredential entries and the five sameAs links from the live page,
    and dropped reviewedBy entirely. That is the drift docs/decisions.md
    flagged at line 2505 and nobody reconciled.

    Parsed out of build_jurisdiction.py rather than imported: that module
    rebuilds all twelve hubs and rewrites jurisdictions-manifest.json at
    import time, so importing it here would have side effects.
    """
    import ast
    src = io.open(os.path.join(HERE, 'build_jurisdiction.py'),
                  encoding='utf-8').read()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(
                getattr(t, 'id', None) == 'AUTHOR' for t in node.targets):
            # Not a bare literal: it interpolates SITE, which this module
            # defines to the same value. Evaluate that one expression with
            # SITE bound and no builtins, rather than exec the module.
            return eval(compile(ast.Expression(node.value), '<AUTHOR>', 'eval'),
                        {'SITE': SITE, '__builtins__': {}})
    raise SystemExit('build_ontario.py: AUTHOR not found in build_jurisdiction.py')


AUTHOR = _author()

QA = [
 ('Does an Ontario corporation file a separate provincial corporate tax return?',
  'No. Ontario corporate income tax is reported on the federal T2 return filed '
  'with the Canada Revenue Agency, so a nil T2 covers both.'),
 ('Is the Ontario annual return covered by the nil T2 fee?',
  'No. Since October 2021 the Ontario annual return is filed through the '
  'Ontario Business Registry. It is not covered by the $300.00 fee, and we tell '
  'you if you still owe it.'),
 ('How much does nil T2 filing cost in Ontario?',
  # The rate and the tax-inclusive total are gone. The 2026-10-21 ruling
  # dropped the computation rather than localising it, and gate.py blocks a
  # rate or an HST-inclusive total on every hub, HST jurisdiction or not.
  '$300.00 plus HST per tax year. One price for every year and every province. '
  'No hourly billing and no add-on fees. HST is added at checkout.'),
 ('How is an Ontario nil T2 signed and filed?',
  'You sign Form T183CORP before we transmit. We are a registered EFILE '
  'electronic filer. Your return is transmitted to the Canada Revenue Agency '
  'electronically. Your CRA confirmation is emailed within 3 business days. '
  'Business days are Monday to Friday and exclude Ontario statutory holidays.'),
 ('What if my Ontario corporation is not nil?',
  'This service is for a corporation with no activity in the tax year. A '
  'corporation with investment income, rental income, or dividends paid or '
  'received is not nil. Other cases that are not nil include a corporation that '
  'is not a Canadian-controlled private corporation, an amalgamation, or a '
  'corporation already dissolved or struck. We route you to our sister office '
  'at gondaliyacpa.ca at $350.00 plus HST per year before you pay. If we '
  'find it after you pay, we refund you in full.'),
]

# Added 2026-12-28. The three value propositions, the six fee cards and the
# four steps, carrying the same claims as the live Toronto hub so the two hubs
# answer a reader identically. Ontario is an HST jurisdiction at 13 per cent,
# so "$300.00 plus HST per tax year" is the correct string here; the non-HST
# jurisdictions must not copy these strings.
VP = [
 ('One Fee Per Tax Year',
  'No hourly billing and no add-on charges for schedules or transmission.'),
 ('Every Unfiled Year Counts',
  'Each year is a separate T2 return at $300.00 plus HST per tax year.'),
 ('Signed and Filed Online',
  'Nothing to print. You sign the T183CORP electronically for each tax year.'),
]

GET = [
 ('CPA Prepared and Reviewed',
  'Your T2 is prepared and reviewed by a CPA Ontario registered firm, Firm '
  'Registration 61330051, before it is transmitted.'),
 ('Registered EFILE Electronic Filer',
  'The return goes to the Canada Revenue Agency electronically, not by mail.'),
 ('One Price Per Tax Year',
  '$300.00 plus HST per tax year, quoted before any work starts. No hourly '
  'billing and no add-on charges.'),
 ('T183CORP Signed Online',
  'You receive a T183CORP for each tax year and sign it electronically. One '
  'form per year.'),
 ('CRA Confirmation in Writing',
  'Your CRA confirmation is emailed within 3 business days of transmission.'),
 ('We Tell You If You Are Not Nil',
  'A corporation with investment income, rental income, or dividends paid or '
  'received is not nil. We tell you before any further charge.'),
]

STEPS = [
 ('Send Details',
  'Corporation number, tax year end, and which years are unfiled. Online, '
  'with no appointment.'),
 ('CPA Review',
  'A CPA checks that the year is nil and prepares the T2 return.'),
 ('Sign T183CORP',
  'You sign one T183CORP for each tax year, electronically.'),
 ('CRA Confirmation',
  'The return is transmitted and your CRA confirmation is emailed within 3 '
  'business days.'),
]

# Rule 8 and the exclusions list. The Ontario annual return is one terse
# bullet, because the Ontario Filing Note above already explains it in prose.
NOT_COVERED = [
 'Your Ontario annual return through the Ontario Business Registry. We tell '
 'you if you still owe one.',
 'The federal Corporations Canada annual return, which costs $12.00 and is '
 'due within 60 days of your anniversary date. It is a government fee and HST '
 'does not apply to it.',
 'A corporation that is not nil. Investment income, rental income, or '
 'dividends paid or received all make a corporation not nil, as do an '
 'amalgamation, a corporation that is not a Canadian-controlled private '
 'corporation, and one already dissolved or struck. We route you to our '
 'sister office at gondaliyacpa.ca at $350.00 plus HST per year before you '
 'pay, and refund you in full if we find it afterwards.',
]

# Classes the inherited BC stylesheet does not define. Same palette: #314d8a
# navy, #2087c9 blue, #f5f8fc panel, #dfe6ef border, #636363 body, Poppins
# headings over Lato body.
EXTRA_CSS = (
 '<style>'
 '.cnf-vp{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:30px 0 0;'
 'list-style:none;padding:0}'
 '.cnf-vp li{background:#f5f8fc;border:1px solid #dfe6ef;border-radius:14px;'
 'padding:22px 22px 24px}'
 '.cnf-vp h3{font-family:Poppins,sans-serif;font-size:18px;font-weight:600;'
 'color:#314d8a;margin:0 0 8px;line-height:1.35}'
 '.cnf-vp p{margin:0;color:#636363;font-family:Lato,sans-serif;font-size:16px;'
 'line-height:1.7}'
 '.cnf-get{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:30px 0 0;'
 'list-style:none;padding:0}'
 '.cnf-get li{background:#fff;border:1px solid #dfe6ef;border-left:4px solid #2087c9;'
 'border-radius:12px;padding:20px 22px}'
 '.cnf-get h3{font-family:Poppins,sans-serif;font-size:17px;font-weight:600;'
 'color:#314d8a;margin:0 0 7px;line-height:1.35}'
 '.cnf-get p{margin:0;color:#636363;font-family:Lato,sans-serif;font-size:15.5px;'
 'line-height:1.65}'
 '.cnf-steps{list-style:none;counter-reset:cs;display:grid;'
 'grid-template-columns:repeat(4,1fr);gap:18px;margin:30px 0 0;padding:0}'
 '.cnf-steps li{counter-increment:cs;position:relative;background:#f5f8fc;'
 'border:1px solid #dfe6ef;border-radius:14px;padding:54px 20px 22px}'
 '.cnf-steps li:before{content:counter(cs);position:absolute;left:20px;top:18px;'
 'width:30px;height:30px;border-radius:50%;background:#314d8a;color:#fff;'
 'font-family:Poppins,sans-serif;font-weight:600;line-height:30px;text-align:center;'
 'font-size:15px}'
 '.cnf-steps h3{font-family:Poppins,sans-serif;font-size:17px;font-weight:600;'
 'color:#314d8a;margin:0 0 7px;line-height:1.35}'
 '.cnf-steps p{margin:0;color:#636363;font-family:Lato,sans-serif;font-size:15.5px;'
 'line-height:1.65}'
 '.cnf-excl{margin:26px 0 0;padding:0 0 0 22px;color:#636363}'
 '.cnf-excl li{margin:0 0 12px;line-height:1.7}'
 '.cnf-lead{display:grid;grid-template-columns:1fr 1fr;gap:34px;'
 'align-items:center;margin:28px 0 0}'
 '.cnf-lead>div p{margin:0}'
 '.cnf-lead img{width:100%;height:auto;display:block;border-radius:14px}'
 '.cnf-price-note{background:#f5f8fc;border:1px solid #dfe6ef;border-radius:14px;'
 'padding:22px 24px;margin:30px 0 0;color:#636363;line-height:1.7}'
 '@media(max-width:900px){.cnf-vp,.cnf-get,.cnf-steps{grid-template-columns:repeat(2,1fr)}'
 '.cnf-lead{grid-template-columns:1fr;gap:24px}}'
 '@media(max-width:600px){.cnf-vp,.cnf-get,.cnf-steps{grid-template-columns:1fr}}'
 '</style>'
)

def build():
    b = [CSS, EXTRA_CSS]
    # Toronto's arrangement, matching build_jurisdiction.py: heading and lede
    # left, the firm's standing right, then the two buttons. This module keeps
    # its own copy of the hero because page 516 is built here, not there.
    b.append('<div class="cnf-hero"><div class="cnf-hero-in">'
             '<div class="cnf-hero-cols">'
             '<div><h1>Nil T2 Filing in Ontario</h1>'
             '<p class="cnf-hero-sub">$300.00 Plus HST Per Tax Year</p>'
             '<p class="cnf-hero-lede">Nil T2 filing for Ontario corporations. '
             'One price for every tax year, with no hourly billing and no '
             'add-on fees.</p></div>'
             '<div class="cnf-hero-badge">'
             '<p class="cnf-hero-badge-t">CPA Ontario Registered Firm</p>'
             '<p>Firm Registration 61330051</p>'
             '<p>Registered EFILE electronic filer. Your CRA confirmation is '
             'emailed within 3 business days.</p></div>'
             '</div>'
             '<p class="cnf-hero-btns">'
             '<a class="cnf-hero-btn" href="' + FORM + '">Start Nil T2 Filing '
             'NOW</a><a class="cnf-hero-btn" href="' + SITE + '/pricing/">'
             'See the price</a></p></div></div>')
    b.append('<div class="cnf-w">')
    b.append('<nav class="cnf-crumb" aria-label="Breadcrumb">'
             + a(SITE + '/', 'Nil T2 filing in Canada') + ' &rsaquo; '
             '<span aria-current="page">Nil T2 filing in Ontario</span></nav>')
    # 7.5 rule 3, byte-identical to the twelve sibling hubs. The old form,
    # "By Sharad Gondaliya, CPA, registered EFILE electronic filer", was logged
    # as a deliberate deviation in October and deferred to a wording sweep. It
    # is corrected here because adding /ontario/ to gate.py on 2026-12-28 made
    # the page fail its own gate three times over on this one line, and a page
    # that cannot pass the gate cannot be published.
    b.append('<p class="cnf-by">Written and reviewed by '
             + a(SITE + '/sharad-gondaliya-cpa/', 'Sharad Gondaliya, CPA (Ontario)')
             + ', CPA Ontario Membership 61040184.</p>')
    b.append('<p class="cnf-rev">Last reviewed: December 28, 2026</p>')
    b.append('<ul class="cnf-trust"><li>Registered EFILE electronic filer</li>'
             '<li>CRA confirmation within 3 business days</li>'
             '<li>$300.00 plus HST per tax year</li></ul>')
    b.append('<h2>Nil T2 Filing for Ontario Corporations</h2>')
    # Two columns, text beside the firm's own photo, which is how the live
    # Toronto hub opens. Navneet asked for that on 2026-12-28: the jurisdiction
    # hubs had no content photo at all. The image is the firm's real office
    # shot that Toronto already uses, not the stock picture behind the banner.
    b.append('<div class="cnf-lead">')
    b.append('<div><p>Nil T2 filing in Ontario is the annual T2 return a '
             'corporation with no activity in the tax year still files with the '
             'Canada Revenue Agency. Every Ontario corporation must file it '
             'within six months of its fiscal year-end, every year until it is '
             'dissolved. A corporation with investment income, rental income, '
             'or dividends paid or received is not nil.</p></div>')
    b.append('<img src="' + SITE + '/wp-content/uploads/2026/11/'
             '169A7423-1-scaled-2-1024x768.jpg" width="1024" height="768" '
             'loading="lazy" decoding="async" alt="CPA Ontario registered firm '
             'that files nil T2 corporate returns for Ontario corporations">')
    b.append('</div>')
    b.append('<ul class="cnf-vp">')
    for h, t in VP:
        b.append('<li><h3>%s</h3><p>%s</p></li>' % (h, t))
    b.append('</ul>')

    b.append('<h2>Ontario corporations in numbers</h2>')
    b.append('<table class="cnf-tbl"><thead><tr><th scope="col">Measure</th>'
             '<th scope="col">Source</th><th scope="col">Ontario</th></tr></thead>'
             '<tbody>')
    b.append('<tr><td>T2 returns assessed</td><td>Canada Revenue Agency T2 assessment '
             'table</td><td>1,108,730</td></tr>')
    b.append('<tr><td>First-time T2 filers in 2023</td><td>Canada Revenue Agency '
             '(199,800 in Canada)</td><td>87,990</td></tr>')
    b.append('</tbody></table>')
    b.append('<p class="cnf-cap">Local data pulled October 14, 2026. The T2 assessment '
             'count is refreshed when the Canada Revenue Agency reissues its annual '
             'table.</p>')

    b.append('<h2>Ontario Filing Note</h2>')
    b.append('<p>Ontario corporate income tax is reported on the federal T2 return, so '
             'there is no separate Ontario corporate tax return. The Ontario annual '
             'return is a different filing: since October 2021 it is filed through the '
             'Ontario Business Registry, and it is not covered by the $300.00 fee.</p>')

    b.append('<h2>Ontario Nil T2 Filing Services</h2>')
    b.append('<ul class="cnf-boxes">')
    for c in CARDS:
        b.append('<li class="cnf-box">%s<h3>%s</h3><p>%s</p>'
                 '<a class="cnf-more" href="%s%s">Learn more</a></li>'
                 % (c['svg'], c['title'], c['desc'], SITE, c['href']))
    b.append('</ul>')

    b.append('<h2>What You Get for $300.00 in Ontario</h2>')
    b.append('<ul class="cnf-get">')
    for h, t in GET:
        b.append('<li><h3>%s</h3><p>%s</p></li>' % (h, t))
    b.append('</ul>')

    b.append('<h2>How Nil T2 Filing Works in Ontario</h2>')
    b.append('<p>Four steps, all online. You send the corporation details, a CPA '
             'prepares and reviews the return, you sign the T183CORP, and the return '
             'is transmitted to the Canada Revenue Agency.</p>')
    b.append('<ol class="cnf-steps">')
    for h, t in STEPS:
        b.append('<li><h3>%s</h3><p>%s</p></li>' % (h, t))
    b.append('</ol>')

    b.append('<h2>Nil T2 Filing Price in Ontario</h2>')
    b.append('<p class="cnf-price-note">$300.00 plus HST per tax year. The fee covers '
             'preparation, CPA review, the T183CORP for signature, and electronic '
             'transmission to the Canada Revenue Agency. Each unfiled tax year is a '
             'separate return at the same price. See the '
             + a(SITE + '/pricing/nil-t2-filing-cost/', 'full price breakdown')
             + '.</p>')

    b.append('<h2>What the Fee Does Not Cover</h2>')
    b.append('<ul class="cnf-excl">')
    for t in NOT_COVERED:
        b.append('<li>%s</li>' % t)
    b.append('</ul>')

    b.append('<h2>Nil T2 Filing in Ontario: Frequently Asked Questions</h2>')
    b.append('<div class="cnf-faq">')
    for q, ans in QA:
        b.append('<details open><summary><h3>' + q + '</h3></summary>'
                 '<div class="cnf-faq-a"><p>' + ans + '</p></div></details>')
    b.append('</div>')

    b.append('<p>Start your ' + a(FORM, 'nil T2 filing in Ontario') + ', or go to '
             + a(SITE + '/', 'nil T2 filing in Canada') + '.</p>')
    b.append('<p><a class="cnf-btn" href="' + FORM + '">Start Nil T2 Filing NOW</a></p>')
    b.append('</div>')

    schema = {"@context": "https://schema.org", "@graph": [
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Nil T2 filing in Canada",
         "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Nil T2 filing in Ontario",
         "item": SITE + "/ontario/"}]},
      {"@type": "WebPage", "@id": SITE + "/ontario/#page", "url": SITE + "/ontario/",
       "name": "Nil T2 Filing in Ontario",
       "about": {"@type": "State", "name": "Ontario"},
       "dateModified": "2026-12-28",
       "author": "__AUTHOR__", "reviewedBy": {"@id": AUTHOR["@id"]}}]}
    # Live page 516 carries the author object in compact JSON, because the
    # block was pasted in during the 2026-12-10 edit, while the twelve sibling
    # hubs carry it spaced via json.dumps(schema). The difference is 710 bytes
    # of whitespace and nothing else. Matched to live rather than to the
    # siblings: this file is the record of what is published, and the
    # build-file-equals-live check is what the verification discipline rests
    # on, whereas whitespace consistency between sibling files is not
    # load-bearing. reviewedBy stays spaced, as it is on live.
    doc = json.dumps(schema)
    doc = doc.replace('"__AUTHOR__"',
                      json.dumps(AUTHOR, ensure_ascii=False, separators=(',', ':')))
    b.append('<script type="application/ld+json">' + doc + '</script>')
    return '\n'.join(b) + '\n'

if __name__ == '__main__':
    out = build()
    io.open(os.path.join(HERE, 'ontario.html'), 'w', encoding='utf-8').write(out)
    print('ontario %d bytes' % len(out.encode('utf-8')))

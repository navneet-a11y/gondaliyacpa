"""Jurisdiction hub pages, modelled on /ontario/ (page 516).

Plan basis, stated plainly because there is a problem with it. The plan has no
jurisdiction-hub family:

  F3  City hubs            /<city>/      15, and the listed slugs are all
                                         Ontario cities (toronto, hamilton...)
  F4  Service x place      12 slugs x place, e.g. /nil-t2-filing-ontario/
  F16 Hub and index pages  5 named hubs: /services/, /tools/, /locations/,
                                         /guides/, /blog/

So a bare /ontario/ or /british-columbia/ belongs to none of them. Page 516
was built anyway, and it also shares its exact title with its own child
/nil-t2-filing-ontario/ (item 512). Logged as the 20th plan conflict. This
generator follows Navneet's instruction to match /ontario/, and differentiates
the title and H1 from the F4 child so the two do not compete.

Template is page 516's, reproduced in the same CSS, with three departures that
the Ontario page gets wrong or cannot carry for another province:

1. The corporation-count table. Page 516 carries "T2 returns assessed
   1,108,730" and "first-time T2 filers 87,990" sourced to a Canada Revenue
   Agency assessment table. This generator originally carried no count table at
   all, on the grounds that no per-province count was findable.

   That was wrong, and it was wrong about the plan rather than about the web:
   line 1743 states the CRA T2 assessment count for each of the three
   jurisdiction hubs outright -- 1,108,730 Ontario, 413,630 British Columbia,
   365,890 Alberta -- and names it as the repeatable source each hub passes the
   6(k) local-data test on. It is the reason these three hubs replaced the three
   failing city hubs, so omitting it removed the page's whole justification.
   Restored 2026-10-30 on Navneet's instruction, as the `t2_assessed` field.

   First-time filers are a separate figure and the plan gives it for Ontario
   only, so no other jurisdiction carries that row. It is not interpolated.

   The table of verifiable filing rules stays; it sits below the counts.

2. No HST computation. Page 516 says "With 13 per cent HST, that is $339.00 in
   total per tax year". That is the Ontario rate. **British Columbia is not an
   HST province.** The computation is omitted here. The standing price string
   "$300.00 plus HST per tax year" is kept for consistency with the other 94
   live URLs, because changing it is Sharad Gondaliya's call, not this
   generator's. Flagged in decisions.md: the string is inaccurate for the eight
   non-HST jurisdictions and needs a decision before 11 more hubs are built.

3. The services grid links the live root service pages rather than
   service-x-place children, because no British Columbia F4 pages exist yet.
   The grid is replaced by the real children as they are built.

Sources for the British Columbia rules, checked 2026-10-21:
  BC Registries annual report, two months from the anniversary, filed online,
  Registrar may dissolve after two consecutive years of non-filing
  https://www.corporateonline.gov.bc.ca/WebHelp/overview_annbc.htm
  https://www.corporateonline.gov.bc.ca/WebHelp/good_standing.htm
  https://www2.gov.bc.ca/assets/gov/employment-business-and-economic-development/business-management/permits-licences-and-registration/registries-forms/form06com-annualreport.pdf
"""
import io
import json, os, re

SITE  = 'https://corpnilfilingfor300.ca'
FORM  = SITE + '/form/'
TODAY, ISO = 'October 30, 2026', '2026-10-30'


def reviewed(j):
    """(date, iso) for this jurisdiction. TODAY was module-level, so a
    jurisdiction added later inherited the review date of the ones built
    before it. The date on a page is the date its own text was checked."""
    return j.get('reviewed', TODAY), j.get('reviewed_iso', ISO)
PRICE = '$300.00 plus HST per tax year'
# Navneet, 2026-11-12: "Plus hst where application dont write hst where
# its not". HST is charged in five jurisdictions only: Ontario, Nova
# Scotia, New Brunswick, Newfoundland and Labrador and Prince Edward
# Island. Everywhere else naming HST states the wrong tax, which
# decisions.md 2026-10-21 called a tax-accuracy problem rather than a
# style one. No rate and no tax-inclusive total appears either way.
PRICE_NO_HST = '$300.00 plus applicable sales tax per tax year'
HST_JURISDICTIONS = frozenset(('ontario', 'nova-scotia', 'new-brunswick',
                               'newfoundland-and-labrador',
                               'prince-edward-island'))


def price(j):
    """The fee string for one jurisdiction."""
    return PRICE if j['slug'] in HST_JURISDICTIONS else PRICE_NO_HST


def price_title(j):
    """Title-case fee string for the hero subtitle."""
    return ('$300.00 Plus HST Per Tax Year'
            if j['slug'] in HST_JURISDICTIONS else
            '$300.00 Plus Applicable Sales Tax Per Tax Year')


def tax_line(j):
    """How the page refers to tax added at checkout. Never a rate."""
    return ('Tax is added at the rate for your province.'
            if j['slug'] in HST_JURISDICTIONS else
            'The sales tax that applies where your corporation is '
            'resident is added at checkout.')

NOT_NIL = ('This service is for a corporation with no activity in the tax year. A '
           'corporation with investment income, rental income, or dividends paid or '
           'received is not nil. Other cases that are not nil include a corporation '
           'that is not a Canadian-controlled private corporation, an amalgamation, '
           'or a corporation already dissolved or struck. We route you to our sister '
           'office at gondaliyacpa.ca at $350.00 plus HST per year before you '
           'pay. If we find it after you pay, we refund you in full.')
NOT_NIL_NO_HST = NOT_NIL.replace('$350.00 plus HST per year',
                                 '$350.00 plus applicable sales tax per year')


def not_nil(j):
    return (NOT_NIL if j['slug'] in HST_JURISDICTIONS else NOT_NIL_NO_HST)

# The six live root service pages, plus the three live hubs. Replaced per
# jurisdiction by the real F4 children once they exist.
# The six service cards are taken verbatim from the live /services/ page:
# its titles, its descriptions and its inline SVG icons, so the two pages carry
# one design and one set of words. Loaded from services-cards.json, which was
# extracted from that page rather than retyped.
# Two deliberate departures, both logged in docs/decisions.md:
#  1. Card links come from the template, which points each card at its own
#     service page. The older rendered page pointed all six at /form/.
#  2. The template gives T2 Short the glyph "icon icon-money". That glyph is
#     ElementsKit's and is not reachable from here, and no page on the site
#     renders it yet, so a document icon stands in. Swap it when available.
# The CRA T2 Corporate Statistical Tables, Table 1, number of corporations by
# jurisdiction, 2018 to 2023, retrieved 2026-11-12 and already in the
# repository because Family 4 needed it. It carries all thirteen
# jurisdictions, and it is the only per-jurisdiction series this site has that
# is both sourced and genuinely different place by place -- the count, the
# six-year direction, the size of the change and the peak year all differ.
# That is what the trend block below is built from. Section 6(k) is the reason
# it exists on the page at all: a hub whose only distinguishing content is its
# own name is the page the plan's line 1721 says the March 2026 updates
# removed.
TREND = json.load(io.open(
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 '..', '..', 'docs', 'seo',
                 'cra-t2-jurisdiction-counts.json'),
    encoding='utf-8'))


def trend(j):
    """This jurisdiction's own six-year series, or None."""
    return TREND['jurisdictions'].get(j['slug'])


SERVICE_CARDS = json.load(io.open(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), 'services-cards.json'),
    encoding='utf-8'))


# The banner photo and its wash are NOT what makes these hubs look unlike the
# city hubs: the live Toronto hero uses this same picture under an overlay of
# rgb(11,26,51) at .82, which is this exact gradient. Measured in the browser
# on 2026-12-28 after a first reading of the markup got it wrong. What differs
# is the arrangement, handled in the hero markup below.
HERO_IMG = (SITE + '/wp-content/uploads/2026/09/'
            'business-executives-having-meeting_1098-18316.jpg')

CSS = """<style>.cnf-hero{background-image:linear-gradient(rgba(11,26,51,.82),rgba(11,26,51,.82)),url('""" + HERO_IMG + """');background-size:cover;background-position:center center;background-repeat:no-repeat;padding:40px 20px}
.cnf-hero-in{max-width:1140px;margin:0 auto;text-align:left;padding:0 20px;box-sizing:border-box}
.cnf-hero h1{color:#fff;font-family:Poppins,sans-serif;font-weight:700;font-size:40px;line-height:1.25;margin:0}
.cnf-hero .cnf-hero-sub{color:#fff;font-family:Poppins,sans-serif;font-weight:600;font-size:25px;margin:10px 0 0}
.cnf-hero .cnf-hero-lede{color:#fff;font-family:Lato,sans-serif;font-size:17px;line-height:1.6;margin:10px 0 0;max-width:860px}
.cnf-hero-cols{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
.cnf-hero-badge{text-align:center;color:#fff;font-family:Lato,sans-serif;font-size:17px;line-height:1.6}
.cnf-hero-badge p{margin:0 0 6px}
.cnf-hero-badge .cnf-hero-badge-t{font-family:Poppins,sans-serif;font-weight:600;font-size:28px;margin:0 0 10px}
.cnf-hero-btns{display:grid;grid-template-columns:1fr 1fr;gap:40px;margin:24px 0 0}
.cnf-hero-btns a{justify-self:start}
@media(max-width:900px){.cnf-hero-btns{grid-template-columns:1fr;gap:14px}}
.cnf-hero .cnf-hero-btn{display:inline-block;background:#2087c9;color:#fff!important;padding:20px 50px;border-radius:35px;font-family:Poppins,sans-serif;font-weight:600;font-size:18px;text-decoration:none!important;margin:0}
.cnf-hero .cnf-hero-btn:hover,.cnf-hero .cnf-hero-btn:focus{background:#314d8a;color:#fff!important;text-decoration:none!important}
@media(max-width:900px){.cnf-hero-cols{grid-template-columns:1fr;gap:26px}.cnf-hero-badge{text-align:left}}
@media(max-width:767px){.cnf-hero{padding:32px 16px}.cnf-hero h1{font-size:28px}.cnf-hero .cnf-hero-sub{font-size:20px}.cnf-hero .cnf-hero-btn{padding:16px 34px;font-size:16px}}
.entry-header{display:none!important}
.ast-article-single,.ast-article-single .entry-content{margin-top:0;padding-top:0}
.cnf-w{max-width:1140px;margin:0 auto;padding:40px 20px 60px;font-family:Lato,sans-serif;color:#333;font-size:17px;line-height:1.65}
.cnf-w h2{font-family:Poppins,sans-serif;color:#314d8a;font-size:24px;font-weight:600;text-align:left;margin:60px 0 30px}
.cnf-w a{color:#314d8a;font-weight:600}.cnf-w a:hover{color:#2087c9}
.cnf-crumb{font-size:14px;color:#636363;margin:0 0 30px}.cnf-crumb a{font-weight:400;text-decoration:none}
.cnf-by{font-size:15px;margin:6px 0 0}.cnf-rev{font-size:15px;color:#636363;margin:2px 0 18px}
.cnf-tbl{width:100%;border-collapse:collapse;font-size:16px}.cnf-tbl th,.cnf-tbl td{border:1px solid #dfe6ef;padding:12px 14px;text-align:left;vertical-align:top}
.cnf-tbl th{background:#314d8a;color:#fff;font-family:Poppins,sans-serif;font-weight:600}.cnf-tbl td:last-child{font-weight:700;color:#314d8a}
.cnf-cap{font-size:14px;color:#636363;margin-top:8px}
.cnf-btn{display:inline-block;background:#314d8a;color:#fff!important;padding:16px 36px;border-radius:35px;font-family:Poppins,sans-serif;font-weight:600;text-decoration:none;margin:20px 12px 8px 0}.cnf-btn:hover{background:#2087c9}
.cnf-trust{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:30px 0 0;list-style:none;padding:0}
.cnf-trust li{background:#f5f8fc;border:1px solid #dfe6ef;border-radius:10px;padding:18px 20px;font-family:Poppins,sans-serif;font-weight:600;color:#314d8a;font-size:16px;line-height:1.45}
.cnf-boxes{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;align-items:stretch}
.cnf-box{position:relative;isolation:isolate;overflow:hidden;display:flex;flex-direction:column;box-sizing:border-box;min-width:0;float:none;list-style:none;margin:0;padding:30px 20px;border:0;border-radius:20px;background:#fff;text-align:center;box-shadow:0 4px 20px rgba(0,0,0,.08)}
.cnf-box::before{content:'';position:absolute;z-index:0;left:0;right:0;bottom:0;height:0;background-image:linear-gradient(rgba(0,0,0,.541),rgba(0,0,0,.541)),url('https://corpnilfilingfor300.ca/wp-content/uploads/2026/09/gondaliya-cpa-office.jpg');background-color:#2087c9;background-size:cover;background-position:center center;background-repeat:no-repeat;transition:height .3s ease}
.cnf-box:hover::before,.cnf-box:focus::before{height:100%}
.cnf-box>*{position:relative;z-index:1}
.cnf-box svg{width:48px;height:48px;display:block;margin:0 auto;padding:15px;box-sizing:content-box;fill:#314d8a;transition:fill .3s ease}
.cnf-box h3{font-family:Poppins,sans-serif;font-size:20px;font-weight:600;color:#314d8a;margin:15px 0 0;padding:10px 20px;line-height:1.35;transition:color .3s ease}
.cnf-box p{margin:0;padding:0 20px 10px;color:#636363;font-family:Lato,sans-serif;font-size:16px;line-height:1.7;font-weight:400;transition:color .3s ease}
.cnf-box .cnf-more{margin:auto auto 0;align-self:center;display:inline-block;background:#2087c9;color:#fff!important;font-family:Poppins,sans-serif;font-weight:500;font-size:15px;padding:10px 26px;border-radius:30px;border:0;text-decoration:none!important;white-space:nowrap}
.cnf-box .cnf-more::after{content:'';position:absolute;left:0;top:0;right:0;bottom:0}
.cnf-box:hover svg{fill:#fff}
.cnf-box:hover h3,.cnf-box:hover p{color:#fff}
@media(max-width:1024px){.cnf-boxes{grid-template-columns:repeat(2,1fr)}}
@media(max-width:900px){.cnf-boxes{grid-template-columns:1fr}}
@media(max-width:767px){.cnf-box h3{font-size:22px}}
.cnf-faq{margin:0}
.cnf-faq details{border:0;border-radius:14px;background:#fff;margin:0 0 14px;box-shadow:0 2px 14px rgba(17,34,68,.08)}
.cnf-faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:22px 28px}
.cnf-faq summary h3{margin:0;font-family:Poppins,sans-serif;font-weight:700;font-size:19px;color:#314d8a;line-height:1.4}
.cnf-faq summary::-webkit-details-marker{display:none}
.cnf-faq summary::after{content:'+';font-weight:400;font-size:28px;line-height:1;color:#2087c9;flex-shrink:0;transition:transform .15s ease}
.cnf-faq details[open] summary::after{transform:rotate(45deg)}
.cnf-faq .cnf-faq-a{padding:0 28px 24px}
.cnf-faq .cnf-faq-a p{margin:0;line-height:1.7}
@media(max-width:900px){.cnf-trust{grid-template-columns:1fr}}
/* Astra's full-width container mode overrides the wrapper's own
   max-width, so .cnf-w and .cnf-hero-in lose their centring and run
   hard against the left edge. Navneet reported it on 2026-11-12; it
   was fixed by hand on the three hubs live at the time and is carried
   here so no later hub ships with the bug. */
.cnf-w{max-width:1140px!important;margin-left:auto!important;margin-right:auto!important;float:none!important}
.entry-content>.cnf-w,.ast-container>.cnf-w{max-width:1140px!important}
.cnf-hero-in{max-width:1140px!important;margin-left:auto!important;margin-right:auto!important;float:none!important}</style>
"""

def art(word):
    """"a" or "an" for a place name. British Columbia never exposed this, so
    the template said "a " + name throughout and Alberta rendered "a Alberta".
    Ontario, Alberta and Prince Edward Island all need "an" or a vowel test."""
    return 'an' if word[:1].upper() in 'AEIOU' else 'a'


def a(href, text):
    return '<a href="%s">%s</a>' % (href, text)

def tbl(head, rows):
    out = ['<table class="cnf-tbl"><thead><tr>'
           + ''.join('<th scope="col">%s</th>' % h for h in head)
           + '</tr></thead><tbody>']
    for r in rows:
        out.append('<tr>' + ''.join('<td>%s</td>' % c for c in r) + '</tr>')
    out.append('</tbody></table>')
    return '\n'.join(out)

# The author/reviewer node, as it is live on the three hubs published before
# Saskatchewan. 7.5 rule 3 wants the membership number on the page and the
# credentials in the schema; the short Person node this builder used carried
# neither.
AUTHOR = {
 "@type": "Person",
 "@id": "https://gondaliyacpa.ca/team/sharad-gondaliya-cpa/#person",
 "name": "Sharad Gondaliya",
 "honorificSuffix": "CPA",
 "jobTitle": "Chartered Professional Accountant",
 "url": SITE + "/sharad-gondaliya-cpa/",
 "image": SITE + "/wp-content/uploads/2026/09/sharad-gondaliya-cpa.png",
 "worksFor": {"@type": "Organization",
              "@id": "https://gondaliyacpa.ca/#organization",
              "name": "Gondaliya CPA Professional Corporation",
              "url": "https://gondaliyacpa.ca/"},
 "knowsAbout": ["T2 corporate tax returns",
                "Nil and dormant corporation filings",
                "T2 Short return eligibility", "Form T183CORP",
                "Corporate dissolution and final returns"],
 "hasCredential": [
   {"@type": "EducationalOccupationalCredential",
    "credentialCategory": "Professional designation",
    "name": "Chartered Professional Accountant, Ontario",
    "recognizedBy": {"@type": "Organization",
                     "name": "Chartered Professional Accountants of Ontario"},
    "identifier": {"@type": "PropertyValue",
                   "name": "CPA Ontario Membership", "value": "61040184"}},
   {"@type": "EducationalOccupationalCredential",
    "credentialCategory": "Professional licence",
    "name": "Certified Public Accountant, Washington",
    "recognizedBy": {"@type": "Organization",
                     "name": "Washington State Board of Accountancy"},
    "identifier": {"@type": "PropertyValue",
                   "name": "Washington CPA Licence", "value": "57629"}},
   {"@type": "EducationalOccupationalCredential",
    "credentialCategory": "Professional licence",
    "name": "Certified Public Accountant, Montana",
    "recognizedBy": {"@type": "Organization",
                     "name": "Montana Board of Public Accountants"},
    "identifier": {"@type": "PropertyValue",
                   "name": "Montana CPA Licence",
                   "value": "PAC-CPAP-LIC-033176"}}],
 "sameAs": ["https://gondaliyacpa.ca/team/sharad-gondaliya-cpa/",
            "https://www.linkedin.com/in/sharadcpa/",
            "https://www.cpaontario.ca/protecting-the-public/directories/member/gondaliya-3gme05",
            "https://ald.nasba.org/search/cpa/525782903?jurisdictionId=123",
            "https://ebizws.mt.gov/PUBLICPORTAL/licensedetail?altid=PAC-CPAP-LIC-033176"],
}

# ---------------------------------------------------------------------------
# Jurisdiction data. Everything province-specific lives here, so the remaining
# eleven are a data change rather than a template change.
#
# separate_return is the hard rule 8 field: Quebec pages must state CO-17 is a
# separate return and Alberta pages the same for AT1. For every other
# jurisdiction the correct statement is the opposite, that provincial corporate
# income tax is collected through the federal T2, and that is said explicitly
# rather than left out.
# ---------------------------------------------------------------------------
BC = dict(
 slug='british-columbia',
 name='British Columbia',
 short='BC',
 title='Nil T2 Filing for British Columbia Corporations',
 h1='Nil T2 Filing in British Columbia',
 meta=('The nil T2 a British Columbia corporation files every year, why there is no '
       'separate BC corporate return, and how the BC annual report differs.'),
 separate_return=None,
 registry='BC Registries and Online Services',
 annual_filing='annual report',
 annual_due='Within two months after each anniversary of the date of incorporation',
 annual_statute='Section 51 of the Business Corporations Act',
 annual_online=True,
 strike_after='Two consecutive years of non-filing',
 # Line 1743, the 6(k) local-data source for this hub. Not findable on the web
 # as a per-province table; stated in the plan itself.
 t2_assessed='413,630',
 # The Ontario page computes the HST total. British Columbia is not an HST
 # province, so no tax computation appears on this page at all.
 quote_tax_total=False,
 # All twelve F4 British Columbia service pages are live: five published
 # 2026-10-21 and the remaining seven 2026-10-23. The hub links its own twelve
 # children directly, so the children map that pointed the gaps at national
 # service pages is no longer needed.
 cards='british-columbia-cards.json',
)

# ---------------------------------------------------------------------------
# Alberta. Held out of the build: six fields could not be sourced.
#
# The environment's network policy denies www.alberta.ca and open.alberta.ca
# (403 on CONNECT at the agent proxy), so the Alberta Corporate Registry pages
# and Information Circular CT-2 could not be read. Web search returned only
# law-firm and filing-service pages, and they contradict each other on every
# figure that matters here:
#
#   annual return due   six months after fiscal year-end, or the incorporation
#                       anniversary month, or 60 days after the anniversary
#   dissolution after   one year, two years, or three years of non-filing
#   annual return fee   $45, $82, or no fee at all
#
# Three different answers is not a source. Per the BC precedent in this file's
# docstring, an unsourceable figure is not invented, so each one is held at
# UNVERIFIED and the guard below refuses to render a jurisdiction holding one.
#
# What IS sourced, from the signed-off plan rather than the web:
#   separate_return   hard rule 8 and line 1212: "Alberta AT1 and Quebec CO-17
#                     are separate provincial returns and are not included in
#                     the fee". This is the one Alberta-specific claim the plan
#                     states itself, and it is the load-bearing one.
#   quote_tax_total   Alberta levies no HST, so the Ontario pages' "13 per cent
#                     HST, so $339.00" arithmetic is omitted, as it is for BC.
#                     This only withholds a computation; it asserts nothing.
#
# Also available but not yet placed: line 1743 gives the CRA T2 assessment
# count for all three hub provinces, 365,890 for Alberta. See decisions.md --
# the BC hub omitted its own figure as unfindable when the plan states it.
UNVERIFIED = '<<UNVERIFIED: see the Alberta note in build_jurisdiction.py>>'

AB = dict(
 slug='alberta',
 name='Alberta',
 short='AB',
 title='Nil T2 Filing for Alberta Corporations',
 h1='Nil T2 Filing in Alberta',
 meta=('The nil T2 an Alberta corporation files every year, why the Alberta AT1 '
       'is a separate return, and how the Alberta annual return differs.'),
 separate_return='Alberta AT1',
 t2_assessed='365,890',          # line 1743, as above
 registry=UNVERIFIED,
 annual_filing=UNVERIFIED,
 annual_due=UNVERIFIED,
 annual_statute=UNVERIFIED,
 annual_online=UNVERIFIED,
 strike_after=UNVERIFIED,
 quote_tax_total=False,
 cards='alberta-cards.json',
 # All twelve published 2026-11-02, so cards_live is gone and the whole file is
 # used, exactly as the note at the filter says. It held the first five while
 # the other seven did not exist, so the hub never linked a dead URL.
)

# The registry annual-return block. These six always travel together: a table
# that sourced three of them and guessed the rest would be worse than one that
# omits the subject, so the guard below enforces all-or-nothing.
ANNUAL_FIELDS = ('registry', 'annual_filing', 'annual_due', 'annual_statute',
                 'annual_online', 'strike_after')


def has_annual(j):
    """True when every annual-return field is sourced, so the block renders."""
    return all(j.get(k) != UNVERIFIED for k in ANNUAL_FIELDS)


# ---------------------------------------------------------------------------
# Quebec, built 2026-11-12 on Navneet's instruction to open the jurisdiction
# half with one province's hub plus five of its service pages, which is the
# same shape British Columbia opened with on 2026-10-21 and Alberta on
# 2026-10-30.
#
# WHAT IS SOURCED, AND FROM WHERE.
#   separate_return  Hard rule 8 and plan line 1212: "Alberta AT1 and Quebec
#                    CO-17 are separate provincial returns and are not included
#                    in the fee." Sourced to the signed-off plan, not the web,
#                    exactly as Alberta's AT1 claim is. It is the spine of all
#                    of these pages, because Quebec and Alberta are the only
#                    two provinces that administer their own corporate income
#                    tax.
#   t2_assessed      553,570, the 2023 tax year, from the CRA's own count
#                    table: "T2 Corporate Statistical Tables, Table 1, Number
#                    of Corporations by Jurisdiction, 2018 to 2023", fetched
#                    2026-11-12 from www.canada.ca and extracted with
#                    pdftotext. decisions.md 2026-10-21 recorded that this
#                    figure could not be found because "the CRA T2 statistics
#                    tables report dollar amounts by jurisdiction, not counts
#                    of returns". That was wrong: Table 1 is a count table, and
#                    its 2023 column reproduces the three figures the plan
#                    states for itself at line 1743 exactly. See
#                    docs/seo/cra-t2-jurisdiction-counts.json.
#
# WHAT IS WITHHELD, AND WHY.
# Revenu Quebec returns 403 to automated clients, so the two corporation income
# tax pages could not be read. No CO-17 deadline, no nil-corporation exemption,
# no CO-17 penalty and no CO-17.SP eligibility is stated anywhere. The
# Registraire des entreprises pages were not read either, so all six
# annual-return fields are UNVERIFIED and the guard drops that block whole
# rather than letting a sourced row sit beside a guessed one. The one claim
# made about the CO-17 is the one the plan makes.
#
# Quebec charges GST plus QST, not HST, so price() gives it the
# applicable-sales-tax string and no rate or tax-inclusive total appears.
QC = dict(
 slug='quebec',
 name='Quebec',
 short='QC',
 title='Nil T2 Filing for Quebec Corporations',
 h1='Nil T2 Filing in Quebec',
 meta=('The nil T2 a Quebec corporation files every year, why the Quebec CO-17 '
       'is a separate return filed with Revenu Quebec, and what the fee covers.'),
 separate_return='Quebec CO-17',
 t2_assessed='553,570',
 registry=UNVERIFIED,
 annual_filing=UNVERIFIED,
 annual_due=UNVERIFIED,
 annual_statute=UNVERIFIED,
 annual_online=UNVERIFIED,
 strike_after=UNVERIFIED,
 quote_tax_total=False,
 cards='quebec-cards.json',
 # All twelve published: five on 2026-11-12 and the remaining seven on
 # 2026-11-13, so cards_live is gone and the whole card file is used,
 # exactly as it is for Alberta and British Columbia.
 reviewed='November 13, 2026',
 reviewed_iso='2026-11-13',
)


# ---------------------------------------------------------------------------
# Saskatchewan, opened 2026-11-16. Fourth jurisdiction by corporate population
# after Ontario, British Columbia and Alberta are counted alongside Quebec;
# first of the nine that remained after Quebec closed.
#
# separate_return is None, and that is the substantive claim: Saskatchewan
# corporate income tax is collected through the federal T2, so the return we
# file settles the provincial side too. Only Quebec and Alberta are otherwise.
#
# Registry facts are held at UNVERIFIED, exactly as Alberta's and Quebec's are.
# The environment's network policy denies www.saskatchewan.ca,
# corporateregistry.isc.ca and www.isc.ca (no CONNECT at the agent proxy), so
# the Corporate Registry pages and The Business Corporations Act could not be
# read, and nothing about the Saskatchewan annual return is asserted here. The
# guard below refuses a half-filled block, so the hub simply omits the subject.
# ---------------------------------------------------------------------------
SK = dict(
 slug='saskatchewan',
 name='Saskatchewan',
 short='SK',
 title='Nil T2 Filing for Saskatchewan Corporations',
 h1='Nil T2 Filing in Saskatchewan',
 meta=('The nil T2 a Saskatchewan corporation files every year, why there is no '
       'separate Saskatchewan corporate return, and what the fee covers.'),
 separate_return=None,
 # Canada Revenue Agency T2 Corporate Statistical Tables, Table 1, 2023.
 t2_assessed='73,110',
 registry=UNVERIFIED,
 annual_filing=UNVERIFIED,
 annual_due=UNVERIFIED,
 annual_statute=UNVERIFIED,
 annual_online=UNVERIFIED,
 strike_after=UNVERIFIED,
 # Saskatchewan charges GST and PST, not HST, so no tax total is computed.
 quote_tax_total=False,
 cards='saskatchewan-cards.json',
 # Five of twelve published on 2026-11-16. cards_live holds the hub to the
 # five that exist, so no card points at a page that is not there yet; it is
 # removed once the remaining seven publish, as it was for the other three.
 cards_live=['/nil-t2-filing-saskatchewan/',
             '/catch-up-nil-t2-filing-saskatchewan/',
             '/dormant-corporation-filing-saskatchewan/',
             '/final-t2-before-dissolution-saskatchewan/',
             '/t2-short-filing-saskatchewan/'],
 reviewed='November 16, 2026',
 reviewed_iso='2026-11-16',
)


# ---------------------------------------------------------------------------
# THE EIGHT REMAINING JURISDICTIONS, 2026-12-09, on Navneet's instruction to
# create the pending Service Areas hubs. The footer lists thirteen and five
# had a page: Ontario, Alberta, British Columbia, Quebec and Saskatchewan.
# These are the other eight.
#
# ALL EIGHT SHIP WITH THE ANNUAL-RETURN BLOCK UNVERIFIED, for the same reason
# Saskatchewan did. Every provincial and territorial registry was tried from
# this session and every one is refused at the agent proxy:
#
#   companiesoffice.gov.mb.ca  beta.novascotia.ca  pnb-rpnb.snb.ca
#   gov.nl.ca  princeedwardisland.ca  yukon.ca  justice.gov.nt.ca
#   nunavutlegalregistries.ca                        all 000, no connection
#
# _guard() refuses a half-filled block, so each hub omits the annual-return
# subject rather than carrying a date or a statute nobody read. Omitting a
# subject asserts nothing; guessing at it would assert something false on a
# CPA firm's site. The block is added per jurisdiction when its registry can
# actually be read.
#
# WHAT EACH PAGE DOES ASSERT, and where it comes from:
#
#   separate_return=None  Alberta and Quebec are the only two provinces that
#                         administer their own corporate income tax, so in
#                         all eight of these the corporate income tax is
#                         reported on the federal T2 and a nil T2 covers it.
#                         This is the same statement the Alberta hub makes
#                         from the other side.
#   t2_assessed           docs/seo/cra-t2-jurisdiction-counts.json, the CRA
#                         T2 Corporate Statistical Tables, Table 1, number of
#                         corporations by jurisdiction, 2023 column, retrieved
#                         2026-11-12. The file already carried all thirteen
#                         jurisdictions, so no new source was needed.
#   quote_tax_total=False No rate and no tax-inclusive total on any of them.
#                         Nova Scotia, New Brunswick, Newfoundland and
#                         Labrador and Prince Edward Island are HST
#                         jurisdictions and get the HST price string from
#                         HST_JURISDICTIONS; Manitoba, Yukon, the Northwest
#                         Territories and Nunavut get the applicable-sales-tax
#                         string, because naming HST there states the wrong
#                         tax (Navneet, 2026-11-12).
#
# No `cards` file either, so the services grid links the six live root service
# pages. None of the eight has a single Family 4 child yet: every
# /nil-t2-filing-<slug>/ in this set returns 404 today. The grid is replaced
# by the real children per jurisdiction as they are built, which is how
# British Columbia and Saskatchewan were handled.
# ---------------------------------------------------------------------------
_PENDING = [
 ('manitoba', 'Manitoba', 'MB', '69,180',
  'the nil T2 a Manitoba corporation files every year, why there is no '
  'separate Manitoba corporate return, and what the fee covers'),
 ('nova-scotia', 'Nova Scotia', 'NS', '47,490',
  'the nil T2 a Nova Scotia corporation files every year, why there is no '
  'separate Nova Scotia corporate return, and what the fee covers'),
 ('new-brunswick', 'New Brunswick', 'NB', '34,960',
  'the nil T2 a New Brunswick corporation files every year, why there is no '
  'separate New Brunswick corporate return, and what the fee covers'),
 ('newfoundland-and-labrador', 'Newfoundland and Labrador', 'NL', '17,800',
  'the nil T2 a Newfoundland and Labrador corporation files every year, why '
  'there is no separate provincial corporate return, and what the fee covers'),
 ('prince-edward-island', 'Prince Edward Island', 'PE', '9,220',
  'the nil T2 a Prince Edward Island corporation files every year, why there '
  'is no separate provincial corporate return, and what the fee covers'),
 ('yukon', 'Yukon', 'YT', '2,430',
  'the nil T2 a Yukon corporation files every year, why there is no separate '
  'Yukon corporate return, and what the fee covers'),
 ('northwest-territories', 'Northwest Territories', 'NT', '1,590',
  'the nil T2 a Northwest Territories corporation files every year, why there '
  'is no separate territorial corporate return, and what the fee covers'),
 ('nunavut', 'Nunavut', 'NU', '630',
  'the nil T2 a Nunavut corporation files every year, why there is no '
  'separate Nunavut corporate return, and what the fee covers'),
]

PENDING = [dict(
 slug=slug,
 name=name,
 short=short,
 title='Nil T2 Filing for %s Corporations' % name,
 h1='Nil T2 Filing in %s' % name,
 meta=(desc[0].upper() + desc[1:] + '.'),
 separate_return=None,
 t2_assessed=count,
 registry=UNVERIFIED,
 annual_filing=UNVERIFIED,
 annual_due=UNVERIFIED,
 annual_statute=UNVERIFIED,
 annual_online=UNVERIFIED,
 strike_after=UNVERIFIED,
 quote_tax_total=False,
 # The clock was checked against the site immediately before publishing, per
 # the Family 6 batch 3 lesson: the build finished on December 9 and the
 # publish ran on December 10, and the stamp is the date the text was last
 # checked, which is the publish date because every gate was re-run on it.
 reviewed='December 10, 2026',
 reviewed_iso='2026-12-10',
) for slug, name, short, count, desc in _PENDING]


JURISDICTIONS = [BC, AB, QC, SK] + PENDING


def _guard(jurisdictions):
    """Keep an unsourced jurisdiction fact from ever reaching a page.

    Nothing was comparing claims against their sources, which is the same shape
    of gap that let the /tools/ hub sit four batches out of date: the defect is
    not the missing fact, it is that nothing refuses to ship without it.

    A jurisdiction may publish with the annual-return block missing, because
    omitting a subject asserts nothing. It may not publish with that block half
    filled, and it may not publish with anything else unsourced: the title, the
    provincial-return answer and the local-data count all have to be real.
    """
    for j in jurisdictions:
        outside = sorted(k for k, v in j.items()
                         if v == UNVERIFIED and k not in ANNUAL_FIELDS)
        assert not outside, (
            '%s cannot publish with %s unsourced. Line 1212 has Sharad '
            'Gondaliya reviewing every jurisdiction claim.'
            % (j['slug'], outside))
        got = [k for k in ANNUAL_FIELDS if j.get(k) != UNVERIFIED]
        assert len(got) in (0, len(ANNUAL_FIELDS)), (
            '%s has a half-sourced annual-return block (%d of %d: %s). It is '
            'all or nothing, so a sourced row never sits beside a guessed one.'
            % (j['slug'], len(got), len(ANNUAL_FIELDS), sorted(got)))


_guard(JURISDICTIONS)

def build(j):
    url = '%s/%s/' % (SITE, j['slug'])
    name, short = j['name'], j['short']

    # Laid out as the live Toronto hub lays its hero out: the heading and lede
    # on the left, the firm's standing on the right, then the two buttons.
    # The EFILE sentence moves into that right-hand block, which is where
    # Toronto carries it, so it is not said twice.
    hero = ('<div class="cnf-hero"><div class="cnf-hero-in">'
            '<div class="cnf-hero-cols">'
            '<div><h1>' + j['h1'] + '</h1>'
            '<p class="cnf-hero-sub">' + price_title(j) + '</p>'
            '<p class="cnf-hero-lede">Nil T2 filing for ' + name + ' corporations. '
            'One price for every tax year, with no hourly billing and no add-on '
            'fees.</p></div>'
            '<div class="cnf-hero-badge">'
            '<p class="cnf-hero-badge-t">CPA Ontario Registered Firm</p>'
            '<p>Firm Registration 61330051</p>'
            '<p>Registered EFILE electronic filer. Your CRA confirmation is '
            'emailed within 3 business days.</p></div>'
            '</div>'
            '<p class="cnf-hero-btns">'
            '<a class="cnf-hero-btn" href="' + FORM + '">Start Nil T2 Filing NOW</a>'
            '<a class="cnf-hero-btn" href="' + SITE + '/pricing/">See the price</a>'
            '</p></div></div>\n')

    b = ['<div class="cnf-w">']
    b.append('<nav class="cnf-crumb" aria-label="Breadcrumb">'
             + a(SITE + '/', 'Nil T2 filing in Canada') + ' &rsaquo; '
             '<span aria-current="page">Nil T2 filing in ' + name + '</span></nav>')
    # Navneet, 2026-12-29: the visible byline and the last-reviewed date come
    # off every jurisdiction hub. That is a deliberate deviation from plan 7.5
    # rule 3 (the byline with the membership number) and 7.5 rule 1 (the
    # visible last-reviewed line), recorded in docs/decisions.md; gate.py no
    # longer requires either on these pages. The breadcrumb above stays.
    # Authorship is NOT lost: the JSON-LD below still carries the full author
    # object, its three credentials and reviewedBy, and dateModified still
    # records when the page was last revised.

    # Navneet, 2026-12-29: the three-up trust strip comes off every hub. Its
    # three claims all survive elsewhere on the page, so nothing is lost: the
    # EFILE line and the 3-business-day confirmation are both in the banner's
    # right-hand block, and the price is in the banner, in the price section
    # and in the FAQ.

    b.append('<p>Nil T2 filing in ' + name + ' is the annual T2 return a corporation '
             'with no activity in the tax year still files with the Canada Revenue '
             'Agency. Every ' + name + ' corporation must file it within six months of '
             'its fiscal year-end, every year until it is dissolved. A corporation with '
             'investment income, rental income, or dividends paid or received is not '
             'nil.</p>')

    # ---- the counts, in page 516's markup and page 516's position ----------
    if j.get('t2_assessed'):
        b.append('<h2>' + name + ' corporations in numbers</h2>')
        b.append('<table class="cnf-tbl"><thead><tr><th scope="col">Measure</th>'
                 '<th scope="col">Source</th><th scope="col">' + name + '</th>'
                 '</tr></thead><tbody>')
        b.append('<tr><td>T2 returns assessed</td><td>Canada Revenue Agency T2 '
                 'assessment table</td><td>' + j['t2_assessed'] + '</td></tr>')
        b.append('</tbody></table>')
        b.append('<p class="cnf-cap">Local data pulled ' + reviewed(j)[0]
                 + '. The T2 '
                 'assessment count is refreshed when the Canada Revenue Agency '
                 'reissues its annual table.</p>')

        # ---- the six-year series, which differs in every jurisdiction ------
        t = trend(j)
        if t:
            yrs, cts = t['years'], t['counts']
            b.append('<h2>How many ' + name + ' corporations filed, 2018 to '
                     '2023</h2>')
            b.append('<table class="cnf-tbl"><thead><tr>'
                     '<th scope="col">Tax year</th>'
                     '<th scope="col">Corporations assessed in ' + name
                     + '</th><th scope="col">Change on the year before</th>'
                     '</tr></thead><tbody>')
            for n, (y, c) in enumerate(zip(yrs, cts)):
                if n == 0:
                    delta = '&mdash;'
                else:
                    d = c - cts[n - 1]
                    delta = ('%+d' % d).replace('+', 'up ').replace('-', 'down ')
                    delta = delta.replace('up ', 'up ').replace('down ', 'down ')
                    delta = ('up {:,}'.format(d) if d > 0 else
                             'down {:,}'.format(-d) if d < 0 else 'no change')
                hl = ' class="cnf-hl"' if y == t['peak_year'] else ''
                b.append('<tr%s><td>%d</td><td>%s</td><td>%s</td></tr>'
                         % (hl, y, '{:,}'.format(c), delta))
            b.append('</tbody></table>')
            # One sentence of reading, and every figure in it is this
            # jurisdiction's own: the direction, the size of the move, the
            # peak year and where the latest year sits against the peak.
            moved = abs(t['change_2018_2023'])
            if moved == 0:
                # A jurisdiction that ends where it started gets a sentence
                # that says so. "held level by 0, a fall of 0 per cent" is
                # not English, and a reader cannot check it.
                lead = ('The number of corporations assessed in ' + name
                        + ' was the same in 2023 as in 2018, at '
                        + '{:,}'.format(cts[-1]) + ', and the peak was '
                        + '{:,}'.format(t['peak']) + ' in '
                        + str(t['peak_year']) + '.')
            else:
                lead = ('The number of corporations assessed in ' + name
                        + ' ' + t['direction'] + ' by '
                        + '{:,}'.format(moved) + ' between 2018 and 2023, a '
                        + ('rise' if t['direction'] == 'grew' else 'fall')
                        + ' of ' + ('%.1f' % abs(t['pct_change'])).rstrip('0')
                          .rstrip('.') + ' per cent, and the peak was '
                        + '{:,}'.format(t['peak']) + ' in '
                        + str(t['peak_year']) + '.')
            b.append('<p>' + lead + ' Every one of those returns was '
                     'filed by a corporation that existed through the tax year, '
                     'and the count includes corporations that were inactive '
                     'and corporations that were tax exempt. A corporation does '
                     'not leave the count by going quiet: it leaves when it is '
                     'dissolved.</p>')
            b.append('<p class="cnf-cap">Source: Canada Revenue Agency T2 '
                     'Corporate Statistical Tables, Table 1, number of '
                     'corporations by jurisdiction, 2018 to 2023. Counts are '
                     'rounded to the nearest ten, are presented on a tax-year '
                     'basis and are as of June 30, 2025. Jurisdiction is '
                     'taken from line 750 of the T2. Retrieved '
                     + TREND['retrieved'] + '.</p>')

    # ---- the place data row: verifiable rules, not invented counts ----------
    sep = ('Yes, the ' + j['separate_return'] if j['separate_return']
           else 'None, collected through the federal T2')
    b.append('<h2>' + name + ' filing obligations at a glance</h2>')
    rows = [('T2 corporate tax return', 'Filed with the Canada Revenue Agency',
             'Within 6 months of the fiscal year-end'),
            ('Separate provincial corporate income tax return',
             'A second income tax return, filed with the province', sep)]
    if has_annual(j):
        rows += [
          ('Corporate ' + j['annual_filing'], 'A registry filing, not a tax return',
           j['annual_due']),
          ('Where the ' + j['annual_filing'] + ' is filed', j['registry'],
           'Online' if j['annual_online'] else 'With the registry'),
          ('Authority for the ' + j['annual_filing'], j['annual_statute'],
           'Provincial'),
          ('Registrar may dissolve the company after', 'Missed registry filings',
           j['strike_after'])]
    else:
        # Existence and fee coverage only. No due date, no statute, no registry
        # name, no strike timeline: see the Alberta note above for why each of
        # those is withheld rather than estimated.
        rows.append(('Corporate annual return',
                     'A registry filing, not a tax return',
                     'Required, and not covered by the fee'))
    rows.append(('Our fee', 'One nil T2 for one corporation for one tax year',
                 price(j).replace(' per tax year', '')))
    b.append(tbl(('Obligation', 'Detail', name), rows))
    if has_annual(j):
        b.append('<p class="cnf-cap">' + name + ' registry rules confirmed '
                 + TODAY + ' against ' + j['registry'] + '. The T2 due date comes '
                 'from the Income Tax Act and does not vary by province.</p>')
    else:
        b.append('<p class="cnf-cap">The T2 due date comes from the Income Tax Act '
                 'and does not vary by province. ' + name + ' registry filing dates '
                 'are confirmed for your corporation before you pay.</p>')

    # ---- the filing note ---------------------------------------------------
    b.append('<h2>' + name + ' Filing Note</h2>')
    if j['separate_return']:
        b.append('<p>' + name + ' administers its own corporate income tax, so '
                 + art(name) + ' ' + name + ' corporation files the '
                 + j['separate_return'] + ', a '
                 'separate provincial income tax return, in addition to the federal '
                 'T2. The ' + j['separate_return'] + ' is not covered by the $300.00 '
                 'fee.</p>')
    else:
        b.append('<p>' + name + ' corporate income tax is reported on the federal T2 '
                 'return, so there is no separate ' + name + ' corporate tax return. '
                 'Alberta and Quebec are the two provinces that do administer their '
                 'own, through the AT1 and the CO-17.</p>')
    if has_annual(j):
        b.append('<p>The ' + name + ' ' + j['annual_filing'] + ' is a different '
                 'filing. It is a registry filing that confirms the '
                 'company&rsquo;s directors and registered office, it carries no '
                 'tax, and it is not covered by the $300.00 fee. It is due '
                 + j['annual_due'][0].lower() + j['annual_due'][1:] + '.</p>')
    else:
        # Saying nothing here would leave a reader thinking the T2, and the
        # provincial return where there is one, are the whole obligation. That
        # would be a misleading omission, so existence is stated and timing is
        # not: every province requires an annual registry filing, and that much
        # needs no provincial source.
        b.append('<p>The ' + name + ' annual return is a different filing again. '
                 'It is a registry filing that confirms the company&rsquo;s '
                 'directors and registered office, it carries no tax, and it is '
                 'not covered by the $300.00 fee. We confirm its date for your '
                 'corporation before you pay.</p>')

    # ---- service boxes, in the /services/ card pattern --------------------
    b.append('<h2>Browse Our Affordable Nil T2 Filing Services in ' + name + '</h2>')
    b.append('<ul class="cnf-boxes">')
    # A jurisdiction with its own full card file links its own twelve children
    # directly. The children map stays for a jurisdiction that has only some of
    # them, where the rest still point at the national service page.
    cards = SERVICE_CARDS
    if j.get('cards'):
        cards = json.load(io.open(os.path.join(HERE, j['cards']), encoding='utf-8'))
    # A province part-way through its twelve cards only the children that are
    # live, so the hub never points at a URL that does not exist yet. Drop
    # cards_live once all twelve are published and the whole file is used.
    if j.get('cards_live'):
        by_href = {c['href']: c for c in cards}
        missing = [h for h in j['cards_live'] if h not in by_href]
        assert not missing, ('%s: cards_live names %d href(s) absent from %s: %s'
                             % (j['slug'], len(missing), j['cards'], missing))
        cards = [by_href[h] for h in j['cards_live']]
    kids = j.get('children', {})
    for c in cards:
        href, title = kids.get(c['href'], (c['href'], c['title']))
        # services-cards.json is the shared fallback grid and its card copy
        # names HST, which is the wrong tax in eight of the thirteen
        # jurisdictions. British Columbia and Quebec never hit it because they
        # have their own card files; the first jurisdiction to use the
        # fallback AND not charge HST was Manitoba, and gate.py caught it.
        # The card text takes this jurisdiction's own fee string.
        desc = c['desc']
        if j['slug'] not in HST_JURISDICTIONS:
            desc = desc.replace('$300.00 plus HST',
                                '$300.00 plus applicable sales tax')
            desc = desc.replace('$350.00 plus HST',
                                '$350.00 plus applicable sales tax')
        b.append('<li class="cnf-box">%s<h3>%s</h3><p>%s</p>'
                 '<a class="cnf-more" href="%s%s">Learn more</a></li>'
                 % (c['svg'], title, desc, SITE, href))
    b.append('</ul>')

    # ---- FAQ accordion ----------------------------------------------------
    # Every answer is open on load, so nothing that was visible before is now
    # hidden; the disclosure only lets a reader collapse what they have read.
    # No FAQPage schema is emitted anywhere on this page (hard rule 6).
    if j['separate_return']:
        a_sep = ('Yes. ' + name + ' corporate income tax is filed on the '
                 + j['separate_return'] + ', separately from the federal T2.')
    else:
        a_sep = ('No. ' + name + ' corporate income tax is reported on the federal '
                 'T2 return filed with the Canada Revenue Agency, so a nil T2 covers '
                 'both.')

    _p = price(j)
    cost = (_p[0].upper() + _p[1:] + '. One price for every year and '
            'every province. No hourly billing and no add-on fees. '
            + tax_line(j))

    faq = [
      ('Does ' + art(name) + ' ' + name + ' corporation file a separate '
       'provincial corporate tax return?', a_sep),
    ]
    if has_annual(j):
        faq += [
          ('Is the ' + name + ' ' + j['annual_filing']
           + ' covered by the nil T2 fee?',
           'No. It is filed with ' + j['registry'] + ', '
           + j['annual_due'][0].lower() + j['annual_due'][1:]
           + '. It is not covered by the $300.00 fee, and we tell you if you '
             'still owe it.'),
          ('What happens if the ' + name + ' ' + j['annual_filing']
           + ' is not filed?',
           'The company stops being in good standing, so the registry will not '
           'issue a certificate of good standing for it. After '
           + j['strike_after'][0].lower() + j['strike_after'][1:]
           + ' the registrar may dissolve the company. None of that cancels an '
             'outstanding T2: the corporate tax account and the registry record '
             'are separate trails.'),
        ]
    else:
        # The fee question answered without a date, and the strike-timeline
        # question dropped rather than answered vaguely. A reader asking how
        # long they have deserves a number, not a hedge.
        faq += [
          ('Is the ' + name + ' annual return covered by the nil T2 fee?',
           'No. It is a registry filing rather than a tax return, it carries no '
           'tax, and it is not covered by the $300.00 fee. We tell you if you '
           'still owe it, and we confirm its date for your corporation.'),
        ]
    faq += [
      ('How much does nil T2 filing cost in ' + name + '?', cost),
      ('How is ' + art(name) + ' ' + name + ' nil T2 signed and filed?',
       'You sign Form T183CORP before we transmit. We are a registered EFILE '
       'electronic filer. Your return is transmitted to the Canada Revenue Agency '
       'electronically. Your CRA confirmation is emailed within 3 business days. '
       'Business days are Monday to Friday and exclude ' + name
       + ' statutory holidays.'),
      ('What if my ' + name + ' corporation is not nil?', not_nil(j)),
    ]
    b.append('<h2>Nil T2 Filing in ' + name + ': Frequently Asked Questions</h2>')
    b.append('<div class="cnf-faq">')
    for q, ans in faq:
        b.append('<details open><summary><h3>' + q + '</h3></summary>'
                 '<div class="cnf-faq-a"><p>' + ans + '</p></div></details>')
    b.append('</div>')

    b.append('<p>For the whole subject in one place, see the '
             + a(SITE + '/guides/nil-t2-return-complete-guide/',
                 'complete guide to the nil T2 return') + ', or the guide to '
             + a(SITE + '/guides/provincial-and-federal-annual-returns/',
                 'provincial and federal annual returns') + '.</p>')
    b.append('<p>Start your ' + a(FORM, 'nil T2 filing in ' + name) + ', or go to '
             + a(SITE + '/', 'nil T2 filing in Canada') + '.</p>')
    b.append('<p><a class="cnf-btn" href="' + FORM + '">Start Nil T2 Filing NOW</a></p>')
    b.append('</div>')

    schema = {"@context": "https://schema.org", "@graph": [
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Nil T2 filing in Canada",
         "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Nil T2 filing in " + name,
         "item": url}]},
      {"@type": "WebPage", "@id": url + "#page", "url": url, "name": j['title'],
       "description": j['meta'], "inLanguage": "en-CA",
       "about": {"@type": "State", "name": name},
       "dateModified": reviewed(j)[1],
       # The full credential block, matching what is live on the Quebec,
       # Alberta and British Columbia hubs. The builder emitted a three-field
       # Person while live carried this, so every hub built from here was
       # going to ship thinner schema than the ones already published.
       "author": AUTHOR, "reviewedBy": {"@id": AUTHOR["@id"]}}]}

    html = (CSS + hero + '\n'.join(b) + '\n<script type="application/ld+json">'
            # No trailing newline: WordPress strips it, so emitting one makes
            # every local-versus-live byte comparison off by one.
            + json.dumps(schema, ensure_ascii=False) + '</script>')
    return html, url

HERE = os.path.dirname(os.path.abspath(__file__))
records = []
for j in JURISDICTIONS:
    html, url = build(j)
    records.append(dict(slug=j['slug'], title=j['title'], h1=j['h1'],
                        meta_description=j['meta'], url=url, content=html))
    open(os.path.join(HERE, j['slug'] + '.html'), 'w', encoding='utf-8').write(html)
json.dump(records, open(os.path.join(HERE, 'jurisdictions-manifest.json'), 'w'),
          ensure_ascii=False, indent=1)
for r in records:
    print('%-20s %6d bytes' % (r['slug'], len(r['content'].encode())))

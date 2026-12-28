# -*- coding: utf-8 -*-
"""Family 4 service x place pages for the Northwest Territories: all twelve.

Twelfth jurisdiction in the family and the SECOND TERRITORY. Selected by the
same rule as the eleven before it: next by corporate population after Yukon's
2,430, at 1,590 assessed returns for 2023. Only Nunavut sits below it.

Design, CSS, section order, schema shape and the not-nil wording are imported
from build_f4_bc and build_f4_qc rather than copied, and the national link
targets come from build_f4_nb, for the reasons those earlier docstrings give.
The three territory fixes Yukon made (the place_rows label, AdministrativeArea
in place of State, and the territory wording in the caption and the excluded
filings) all carry over from jur_data and are re-asserted here rather than
assumed.

A FOURTH PROVINCE ASSUMPTION, AND THIS IS THE JURISDICTION THAT FINDS IT.
jur_data has carried an `article` field since BY_SLUG was written, and no
builder has ever read it, because every one of the eleven jurisdictions built
so far has article=''. The Northwest Territories is the first with 'the ', and
the shared build() would have shipped, on all twelve pages:

    H1            "Nil T2 Filing in Northwest Territories"
    breadcrumb    "Nil T2 filing in Northwest Territories"
    hub link      "nil T2 filing in Northwest Territories hub"
    business days "exclude Northwest Territories statutory holidays"

and, worse than any of those, a cost heading built by replacing ' in ' + PLACE
in the title. With the article in the title that substring is absent, so the
derived heading would have read "Nil T2 Filing in the Northwest Territories
Cost in Northwest Territories". Yukon's build asserts against ' Cost Cost ',
which is a different malformation and would not have caught this one.

PLACE_IN below is article + name, derived rather than typed, and every prose
position that needs the article takes it from there. The bare name is still
what the schema, the data table header and the meta fields carry, because that
is the jurisdiction's name rather than a sentence. Nunavut has article='', so
it will not exercise this path; the derivation is kept anyway because a typed
"the " would be a fifth assumption of the same kind.

THE STORED PARAGRAPH WAS CHECKED FIRST, AND ONE SENTENCE WAS ADDED.
Every claim in jur_data's Northwest Territories paragraph was verified against
docs/seo/cra-t2-jurisdiction-counts.json before a word of these pages was
written, which is the fourth jurisdiction running that this has been worth
doing:

  1,590 for 2023 and 1,770 for 2018        both exact
  steepest proportional fall in Canada     -10.2%, against -9.0% for
                                             Newfoundland and Labrador, the
                                             only other jurisdiction that fell
                                             at all over the six years
  the count fell in every year of it       1770 1730 1710 1690 1670 1590,
                                             strictly decreasing
  the whole decline is 180                 1770 - 1590

What the paragraph did not say was that the fall is lopsided: 80 of the 180,
very nearly half of a six-year decline, lands in 2023 alone. Nor did it give
the range the rounding allows. Both ends are rounded to the nearest ten, so
the true decline is between 171 and 189 rather than the flat 180 the
subtraction suggests. A sentence was added carrying both, the same treatment
Prince Edward Island's and Yukon's closing sentences got.

THE ANGLE: THE COUNT IS OF RETURNS ASSESSED, NOT OF CORPORATIONS THAT EXIST.

British Columbia is the opening end of corporate life, Saskatchewan the closing
end, Manitoba the flattened middle, Nova Scotia the register itself, New
Brunswick reading a record year by year, Newfoundland and Labrador the record
following the corporation rather than the address, Prince Edward Island the
smallness that changes nothing, and Yukon the territory as a code on the return.
None of those is available here, and the two closest to hand, smallness and
territory, are both spent.

What is specific to this jurisdiction is the shape of its own number. The
Northwest Territories fell further in proportion than any other jurisdiction in
the country, and its count fell in every year of the series. An owner reading
that reasonably assumes the register is emptying out and wonders whether a quiet
company has already drifted off it.

A FIRST DRAFT OF THESE PAGES CLAIMED FALLING EVERY YEAR WAS UNIQUE TO THIS
JURISDICTION. It is not. Newfoundland and Labrador falls in every year of the
series too, at 19,560 down to 17,800, and the assertion below caught the claim
before it was built. What IS unique here is the PROPORTION, -10.2% against
-9.0%, and that is all the copy claims. The monotone set is pinned at both
members so the stronger sentence cannot come back.

The useful fact is what the figure actually measures. The Canada Revenue
Agency's own notes on the table say the counts are of income tax returns that
were ASSESSED OR REASSESSED, and that they INCLUDE TAX-EXEMPT AND INACTIVE
CORPORATIONS. So an inactive Northwest Territories corporation that files a
nil return is inside the 1,590. A corporation that stopped filing is not, and
being outside the number is not relief from anything: the years stay open, the
demand can still come, and the clearance certificate is still blocked. The
table cannot distinguish a corporation that dissolved in good order from one
that simply went silent, and nothing in a falling count tells an owner which
of those happened to theirs.

That is an honest reading of a sourced limit rather than a claim about the
North, and it is the one thing these twelve pages are about.

THE NORTHWEST TERRITORIES HAS NO SEPARATE TERRITORIAL RETURN. Plan line 1212
requires this stated rather than left out. ONE_RETURN below is worded
differently from the seven jurisdictions that have already said it, Yukon
included: the fact is shared and mandatory, the sentence does not have to be,
and 6(k) measures sentences.

PRICE. The Northwest Territories is NOT in jur_data's HST set, so the pages
read "$300.00 plus applicable sales tax per tax year" and the build asserts
that string while refusing both "including HST" and any bare "plus HST".
cnf_price_incl_hst stays empty, as on the eleven before it.

NO INVENTED FIGURES. Nothing about the territorial registry's annual return
fee, its due date, its statutory authority, or how long non-filing runs before
a registrar may strike a corporation appears anywhere; none of it was
sourceable in this pass. Nothing is claimed about northern tax treatment,
remote-area deductions or any territorial credit, none of which was sourced
either and none of which is a nil-return matter. Above all, nothing is claimed
about WHY the count fell, which the table does not say.
"""
import io, json, os

from build_f4_bc import NOT_NIL_1, NOT_NIL_2, a, SITE, FORM
from build_f4_qc import CSS           # the 2026-11-12 container fix
import build_f4_nb as _NB             # for its live-verified national targets

import jur_data as JD

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE_SLUG = 'northwest-territories'
J = JD.BY_SLUG[PLACE_SLUG]
PLACE = J['name']
HUB = SITE + J['hub']
TODAY, ISO = 'December 28, 2026', '2026-12-28'
FEE = JD.fee(PLACE_SLUG)
FEE_TITLE = JD.fee_title(PLACE_SLUG)
OVERFLOW = JD.overflow(PLACE_SLUG)
PROV_RETURN = JD.prov_return(PLACE_SLUG)        # None: no separate return
PLACE_PARA = JD.trajectory(PLACE_SLUG, PLACE)

# The article, derived from jur_data rather than typed. See the docstring: this
# is the first jurisdiction in the family whose name takes one, and the shared
# build() has no notion of it.
PLACE_IN = J['article'] + PLACE                 # 'the Northwest Territories'
PLACE_IN_CAP = PLACE_IN[0].upper() + PLACE_IN[1:]
assert J['article'] == 'the ', J['article']
assert PLACE_IN == 'the Northwest Territories', PLACE_IN

# Schema.org State is "a state or province of a country". A Canadian territory
# is neither, so the family's hardcoded State is derived from ptype here, as
# Yukon did.
AREA_TYPE = 'AdministrativeArea' if J['ptype'] == 'territory' else 'State'
assert AREA_TYPE == 'AdministrativeArea', J['ptype']
ADJ = 'territorial' if J['ptype'] == 'territory' else 'provincial'

# The twelve cnf_service terms, verbatim from plan line 304.
SERVICE_SLUGS = (
 'nil-t2-filing', 'catch-up-nil-t2-filing', 'dormant-corporation-filing',
 'final-t2-before-dissolution', 't2-short-filing', 'nil-t2-filing-cost',
 'unfiled-corporate-tax-returns', 'no-activity-corporation-tax-return',
 'numbered-corporation-nil-filing', 'inactive-holding-corporation-t2-filing',
 'nil-t2-filing-deadline', 'nil-t2-filing-for-non-resident-owned-corporations')

# Derived, never retyped. See the docstring.
NATIONAL = {s['service']: s['national'] for s in _NB.SERVICES}
assert set(NATIONAL) == set(SERVICE_SLUGS), sorted(set(SERVICE_SLUGS) ^ set(NATIONAL))

# Not an HST jurisdiction, so British Columbia's not-nil paragraph already
# names the right overflow price and nothing is substituted. Asserted rather
# than assumed, because the four HST jurisdictions do substitute here.
assert PLACE_SLUG not in JD.HST, PLACE_SLUG
assert OVERFLOW == '$350.00 plus applicable sales tax per year', OVERFLOW
assert OVERFLOW in NOT_NIL_2, 'the shared not-nil price is not this territory\'s'
NOT_NIL_2_NT = NOT_NIL_2

QUAL = ('A true nil return carries no percentage late-filing penalty, because '
        'that penalty is a percentage of tax owing and the corporation owes '
        '$0.00. The unfiled year still stays open forever, invites a demand to '
        'file and an arbitrary assessment, blocks a clearance certificate and '
        'dissolution, and costs a non-resident-owned corporation $25.00 per '
        'day up to $2,500.00.')

ONE_RETURN = (
 'The territorial share of a Northwest Territories corporation&rsquo;s income '
 'tax is worked out on the federal T2 and collected with it, so there is no '
 'second corporate income tax return to file anywhere. Only Quebec and Alberta '
 'run their own, through the CO-17 and the AT1, and neither arrangement '
 'reaches north of sixty.')

# The subject these twelve share, stated once and referenced rather than
# re-typed. It goes on ONE page only: Prince Edward Island's first build hit
# 0.84 because its shared note sat on two pages that also shared a second
# paragraph, and ONE_RETURN is already on all twelve here.
COUNT_NOTE = (
 'The Canada Revenue Agency publishes a count of corporations for the '
 'territory, set out below, and what that count measures is worth knowing '
 'before reading anything into it. Its own notes on the table say the '
 'counts are of income tax '
 'returns that were assessed or reassessed, and that they include inactive and '
 'tax-exempt corporations. A quiet corporation that files a nil return is '
 'therefore inside the 1,590. A corporation that has stopped filing is outside '
 'it, and being outside it is not relief: the years stay open, a demand can '
 'still arrive, and dissolution stays blocked. The table cannot tell a company '
 'that was wound up properly apart from one that simply went silent.')


def N(service):
    """The national link target for a service, from the derived map."""
    return NATIONAL[service]


SERVICES = [

 dict(
  slug='nil-t2-filing-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing',
  title='Nil T2 Filing in ' + PLACE_IN,
  keyword='nil t2 filing northwest territories',
  lead_h2='A Filed Quiet Year Is a Counted Year',
  lead=['A Northwest Territories corporation files the federal T2 for every '
        'tax year it was in existence, and a year in which it did nothing is '
        'filed as a nil year rather than not filed at all. The return reports '
        'no income and no expenses, names the jurisdiction the corporation '
        'reports from, and goes in on the same form and by the same date as '
        'any other year. That return is ' + FEE + '.',
        COUNT_NOTE, ONE_RETURN],
  extra=[('What Makes a Return Nil',
          ['A nil return reports no income and no expenses for the tax year. '
           'The corporation still exists, still holds a Business Number and '
           'still has a year end, so the return is still expected. Filing it '
           'is what keeps the corporation&rsquo;s record with the Canada '
           'Revenue Agency current.']),
         ('A Falling Count Is Not an Expiring Obligation',
          ['The corporate population here has fallen in every year of the '
           'Canada Revenue Agency&rsquo;s six-year series, and fallen further '
           'in proportion than in any other jurisdiction in the country. None '
           'of that reaches an individual corporation. A company comes off the '
           'rolls when it is '
           'dissolved, amalgamated or continued elsewhere, and each of those '
           'is something somebody did on purpose.',
           'Nothing happens to a corporation because the figure around it '
           'moved. The obligation to file runs from the corporation existing, '
           'and it ends when the corporation does.'])],
  excerpt='Nil T2 filing for a Northwest Territories corporation that existed '
          'through the year and did nothing in it. ' + FEE + '.'),

 dict(
  slug='catch-up-nil-t2-filing-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='catch-up-nil-t2-filing',
  title='Catch-Up Nil T2 Filing in ' + PLACE_IN,
  keyword='catch-up nil t2 filing northwest territories',
  lead_h2='Back Years Are Prepared in the Order They Happened',
  lead=['Where a Northwest Territories corporation has several quiet years '
        'behind it, they are prepared from the earliest forward, because each '
        'return opens on the closing position of the one before it. There is '
        'no separate northern channel for late returns and no backlog desk '
        'that handles them differently. Each year is its own return at '
        + FEE + '.',
        ONE_RETURN],
  extra=[('Each Return Starts Where the Last One Finished',
          ['Share capital as issued, retained earnings or the accumulated '
           'deficit, and any shareholder loan running in either direction are '
           'carried into the following year as its opening balances. A '
           'corporation that traded through those years has a great many '
           'figures to carry forward. One that did nothing has very few, which '
           'is why a missing year in the middle of a run shows up at once '
           'instead of hiding.']),
         ('Nothing About a Run of Years Is Bundled',
          ['Five quiet years means five T2 returns, five T183CORP signatures '
           'and the fee five times over, because each year is assessed on its '
           'own and none of them absorbs another.',
           'What doing them together saves is the repetition around them. The '
           'year ends are confirmed once, the facts are established once, and '
           'the whole run is prepared from that one set of them rather than '
           'from five separate conversations.'])],
  excerpt='Several unfiled nil years for a Northwest Territories corporation, '
          'filed oldest first. ' + FEE + ' for each year.'),

 dict(
  slug='dormant-corporation-filing-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='dormant-corporation-filing',
  title='Dormant Corporation Filing in ' + PLACE_IN,
  keyword='dormant corporation filing northwest territories',
  lead_h2='Dormant and Counted, or Silent and Not',
  lead=['A dormant Northwest Territories corporation keeps reporting from the '
        'territory for as long as it exists. Stopping trading does not suspend '
        'the obligation or move it anywhere; it only changes the figures on '
        'the return. Each dormant year is reported separately at ' + FEE + '.',
        ONE_RETURN],
  extra=[('Nothing Registers Dormancy in Advance',
          ['There is no form that places a corporation into a dormant state '
           'and suspends its returns until it trades again. Dormancy is only '
           'ever established in hindsight, by a return that reports a year '
           'with nothing in it.']),
         ('Which Dormant Companies Are in the 1,590',
          ['The figure above counts returns the Canada Revenue Agency '
           'assessed, and its notes say inactive corporations are counted '
           'alongside the trading ones. A dormant company that files is in '
           'that number; a dormant company that files nothing is not.',
           'The difference between those two is not whether the corporation '
           'was busy. It is whether the return went in, and only one of them '
           'leaves a record that the year was quiet rather than unaccounted '
           'for.'])],
  excerpt='Dormant corporation T2 filing in the Northwest Territories, for a '
          'company that existed and did nothing. ' + FEE + '.'),

 dict(
  slug='final-t2-before-dissolution-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='final-t2-before-dissolution',
  title='Final T2 Before Dissolution in ' + PLACE_IN,
  keyword='final t2 before dissolution northwest territories',
  lead_h2='The Orderly Way Off the Register',
  lead=['Closing a Northwest Territories corporation means reporting the final '
        'tax year, reporting every year still open behind it, and requesting a '
        'clearance certificate before anything is distributed. That sequence is '
        'how a corporation leaves the rolls deliberately rather than by '
        'default. Each nil year, the final one included, is ' + FEE + '.',
        ONE_RETURN],
  extra=[('What the Clearance Certificate Protects Against',
          ['A clearance certificate is the Canada Revenue Agency confirming it '
           'has no further claim on the corporation. Hand out the '
           'company&rsquo;s property without one and whoever handed it out can '
           'be pursued personally for tax the corporation is later found to '
           'owe. Where every year was empty that figure is usually zero, which '
           'is rather the point: the protection costs nothing beyond the '
           'returns that were owed in any case.']),
         ('Two Bodies, and Only One of Them Is Addressed Here',
          ['Ending the corporation on the territorial register and settling '
           'its tax account are separate acts performed by separate bodies, '
           'and neither of them triggers the other. These pages cover the tax '
           'side alone.',
           'In practice that means counting backwards from the closure. A '
           'company carrying three open years is four returns away from being '
           'able to ask for the certificate at all, and the registry step '
           'still comes after that rather than before it.'])],
  excerpt='The final T2 for a Northwest Territories corporation being wound '
          'up, plus any nil years open behind it. ' + FEE + '.'),

 dict(
  slug='t2-short-filing-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='t2-short-filing',
  title='T2 Short Return Filing in ' + PLACE_IN,
  keyword='t2 short filing northwest territories',
  lead_h2='A Shorter Form, Assessed the Same Way',
  lead=['The T2 Short is a two-page version of the return that some '
        'corporations qualify to use, and a Northwest Territories corporation '
        'with a genuinely empty year is often one of them. It is assessed like '
        'any other T2 and counted like any other T2; what is shorter is the '
        'form, not the obligation. Filing one is ' + FEE + '.',
        ONE_RETURN],
  extra=[('Who Can Use It',
          ['The T2 Short is for a Canadian-controlled private corporation with '
           'a nil or loss year, or a non-profit, that meets every one of the '
           'conditions on the form. A corporation that fails any single '
           'condition files the full T2 instead, which is the same price here.',
           'The conditions are tested before anything is prepared. Where one '
           'fails, the full return is prepared and nothing about the fee '
           'changes.']),
         ('It Does Not Shorten the Record',
          ['A T2 Short goes into the corporation&rsquo;s filing history '
           'exactly as a full return does. The year is accounted for, the '
           'clearance certificate is not held up by it, and the corporation '
           'appears in the Canada Revenue Agency&rsquo;s count for that year.'])],
  excerpt='T2 Short return filing for a Northwest Territories corporation that '
          'meets every condition on the form. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-cost-in-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-cost',
  title='Nil T2 Filing Cost in ' + PLACE_IN,
  keyword='nil t2 filing cost northwest territories',
  cost_h2='What Is Inside the Fee and What Sits Outside It',
  lead_h2='One Price for a Quiet Year, Whatever the Count Does',
  lead=['A nil year for a Northwest Territories corporation is ' + FEE + '. '
        'The price does not move with the size of the territory&rsquo;s '
        'corporate population, with how many years are being caught up, or '
        'with how long a year has been outstanding. Each tax year is a '
        'separate return at the same figure.',
        ONE_RETURN],
  extra=[('What the Fee Covers',
          ['Preparation of the T2 and the schedules the year requires, review '
           'by a CPA Ontario member, the T183CORP package with electronic '
           'signing, transmission by a registered EFILE electronic filer, one '
           'corrected transmission where the first is rejected, and the Canada '
           'Revenue Agency confirmation emailed within 3 business days.']),
         ('What Takes a Year Out of This Price',
          ['Any income at all in the year, including interest on an account, a '
           'dividend received, rent, or a disposition, makes the year a '
           'reporting year rather than a nil one. Those are handled by '
           'Gondaliya CPA Professional Corporation at gondaliyacpa.ca for '
           + OVERFLOW + '.',
           'The year is tested against that list before anything is charged, '
           'so a year that turns out not to be nil is moved rather than '
           'billed here.'])],
  excerpt='What a nil T2 year costs for a Northwest Territories corporation, '
          'and what the fee covers. ' + FEE + '.'),

 dict(
  slug='unfiled-corporate-tax-returns-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='unfiled-corporate-tax-returns',
  title='Unfiled Corporate Tax Returns in ' + PLACE_IN,
  keyword='unfiled corporate tax returns northwest territories',
  lead_h2='An Unfiled Year Is an Open Year',
  lead=['An unfiled tax year does not close by itself and does not expire. A '
        'Northwest Territories corporation with years outstanding has each of '
        'them still open, in the order they arose, until a return goes in for '
        'it. Where the year was genuinely empty, that return is ' + FEE + '.',
        QUAL, ONE_RETURN],
  extra=[('What an Open Year Actually Does',
          ['The Canada Revenue Agency can issue a demand to file and then '
           'assess the corporation on figures of its own, which a corporation '
           'with no records of its own is poorly placed to answer. An open '
           'year also blocks the clearance certificate the corporation needs '
           'before it can be dissolved.']),
         ('Missing From the Count Is Not Settled',
          ['A corporation that has filed nothing for several years is not in '
           'the Canada Revenue Agency&rsquo;s figure for those years, because '
           'that figure is of returns assessed. Nothing follows from the '
           'absence. The record simply shows nothing where a year should be, '
           'and the way to close it is to file it.'])],
  excerpt='Unfiled corporate tax returns for a Northwest Territories '
          'corporation, filed oldest first. ' + FEE + '.'),

 dict(
  slug='no-activity-corporation-tax-return-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='no-activity-corporation-tax-return',
  title='No Activity Corporation Tax Return in ' + PLACE_IN,
  keyword='no activity corporation tax return northwest territories',
  lead_h2='No Activity Is Something to Report, Not a Reason Not To',
  lead=['A Northwest Territories corporation that did nothing in a tax year '
        'still owes a return for it. No activity is the content of the return '
        'rather than an exemption from filing one, and the return that reports '
        'it is ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Counts as No Activity',
          ['No sales, no services billed, no interest credited on any account, '
           'no dividend received, no rent, and nothing sold or otherwise '
           'disposed of. Costs on their own do not make a year active: a year '
           'with a registry fee and a bank charge in it and nothing coming in '
           'is still a year with no revenue.']),
         ('The Year Is Tested Before It Is Filed',
          ['Each year is checked against that list first. Where something '
           'turns up in it, the year is a reporting year and goes to '
           'gondaliyacpa.ca at ' + OVERFLOW + ' instead of being filed here.',
           'That check is the reason a nil return can be offered at one price. '
           'It establishes the year was empty rather than assuming it.'])],
  excerpt='The T2 for a Northwest Territories corporation with no activity in '
          'the tax year. ' + FEE + '.'),

 dict(
  slug='numbered-corporation-nil-filing-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='numbered-corporation-nil-filing',
  title='Numbered Corporation Nil Filing in ' + PLACE_IN,
  keyword='numbered corporation nil filing northwest territories',
  lead_h2='A Number Is a Name on the Return',
  lead=['A numbered Northwest Territories corporation files exactly as a named '
        'one does. The number is the corporation&rsquo;s legal name, it goes '
        'on the return as the registry holds it, and nothing about the return '
        'changes because the company was never given a word for a name. A '
        'quiet year is ' + FEE + '.',
        ONE_RETURN],
  extra=[('Why Numbered Companies Go Unfiled More Often',
          ['A numbered company is frequently the one set up for a purpose that '
           'did not happen, or held for a transaction still to come. Nothing '
           'arrives in the post with its name on it and nobody thinks of it as '
           'trading, so the year end passes unnoticed.',
           'The obligation does not notice any of that. The return falls due '
           'six months after the year end whether or not anyone remembered the '
           'company was there.']),
         ('What Is Needed to File One',
          ['The corporation name as registered, which for a numbered company '
           'is the number followed by the legislation it was incorporated '
           'under, the Business Number, and the fiscal year end the Canada '
           'Revenue Agency holds. A return filed against the wrong year end is '
           'rejected at transmission, so that date is confirmed first.'])],
  excerpt='Nil T2 filing for a numbered Northwest Territories corporation with '
          'a quiet tax year. ' + FEE + '.'),

 dict(
  slug='inactive-holding-corporation-t2-filing-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='inactive-holding-corporation-t2-filing',
  title='Inactive Holding Corporation T2 Filing in ' + PLACE_IN,
  keyword='inactive holding corporation t2 filing northwest territories',
  lead_h2='A Holding Corporation With Income Is Not Nil',
  lead=['A holding, rental or investment corporation is not a nil corporation '
        'in any year it receives a dividend, earns interest, collects rent or '
        'disposes of anything. A Northwest Territories holding company is nil '
        'only in a year where none of that happened, and such a year is '
        + FEE + '. Any year with income in it goes to gondaliyacpa.ca at '
        + OVERFLOW + '.',
        ONE_RETURN],
  extra=[('When a Holding Year Really Is Empty',
          ['Where the shares it holds paid nothing, no account credited any '
           'interest, no property produced rent and nothing was sold, the year '
           'has no income in it. Holding an asset is not income by itself. The '
           'year stops being nil the moment any of those changes.']),
         ('The Balance Sheet Is Rarely Empty',
          ['A holding corporation has something on its balance sheet by '
           'definition, so Schedules 100, 125 and 141 are almost always '
           'required even on a nil year. Share capital, a shareholder loan or '
           'the shares held all put figures on Schedule 100.',
           'That is a question of which schedules the return carries, not of '
           'whether the year was nil. The two are often confused.'])],
  excerpt='T2 filing for an inactive Northwest Territories holding '
          'corporation. A year with income is not nil. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-deadline-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-deadline',
  title='Nil T2 Filing Deadline in ' + PLACE_IN,
  keyword='nil t2 filing deadline northwest territories',
  lead_h2='Six Months After the Year End, Everywhere',
  lead=['A Northwest Territories corporation&rsquo;s T2 is due within six '
        'months of its fiscal year end, which is the same rule that applies in '
        'every province and both other territories. The deadline comes from '
        'the Income Tax Act rather than from anything local, so nothing about '
        'the jurisdiction moves it. A nil return filed to that date is '
        + FEE + '.',
        ONE_RETURN],
  extra=[('There Is No Single Date for Everyone',
          ['Corporations choose their own fiscal year ends when they '
           'incorporate or change them later, so there is no one national due '
           'date. A December 31 year end makes the return due June 30. A '
           'March 31 year end makes it due September 30.',
           'The date the Canada Revenue Agency holds is the one that governs, '
           'and it is confirmed before a return is prepared rather than '
           'assumed from the incorporation date.']),
         ('The Deadline Does Not Wait for Activity',
          ['A year with nothing in it has the same due date as a year with a '
           'million dollars in it. Nothing about an empty year extends the six '
           'months or makes the return optional until the corporation trades '
           'again.'])],
  excerpt='When a Northwest Territories corporation&rsquo;s nil T2 is due: '
          'within six months of the fiscal year end. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-for-non-resident-owned-corporations-northwest-territories',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-for-non-resident-owned-corporations',
  title='Nil T2 Filing for Non-Resident Owned Corporations in ' + PLACE_IN,
  keyword='non-resident owned corporation nil t2 northwest territories',
  lead_h2='The One Penalty a Nil Year Can Still Carry',
  lead=['A Northwest Territories corporation owned from outside Canada files '
        'the T2 like any other, and a quiet year is still ' + FEE + '. What is '
        'different is the exposure on a late one: a non-resident-owned '
        'corporation can be charged $25.00 per day, up to $2,500.00, for a '
        'return filed late, and that charge does not depend on any tax being '
        'owed.',
        QUAL, ONE_RETURN],
  extra=[('Why This Penalty Is the Exception',
          ['The ordinary late-filing penalty is a percentage of tax owing, so '
           'on a nil year it works out at nothing. The $25.00 per day charge '
           'is a flat daily amount instead, which means it is the one penalty '
           'an empty year can genuinely run up.',
           'It is also the reason a non-resident-owned corporation with '
           'several quiet years behind it is worth dealing with sooner rather '
           'than at leisure.']),
         ('Where the Owner Lives Does Not Change the Return',
          ['The corporation reports from the Northwest Territories because '
           'that is where it is registered, whatever passport its shareholders '
           'hold. The form, the schedules and the deadline are the same, and '
           'the whole engagement is completed electronically from wherever the '
           'signing officer happens to be.'])],
  excerpt='Nil T2 filing for a non-resident owned Northwest Territories '
          'corporation, plus the $25.00 per day charge. ' + FEE + '.'),
]

# Every page gets its national target from the derived map, not a typed string.
for s in SERVICES:
    s['national'] = N(s['service'])

assert len(SERVICES) == 12
assert len({s['slug'] for s in SERVICES}) == 12
assert len({s['lead_h2'] for s in SERVICES}) == 12
for s in SERVICES:
    assert s['national'] == NATIONAL[s['service']], s['slug']
# The cost page must carry its own heading or build() derives "Cost Cost".
_cost = [s for s in SERVICES if s['service'] == 'nil-t2-filing-cost'][0]
assert 'cost_h2' in _cost, 'the cost page needs an explicit cost_h2'
# Every title carries the article, so the family's derived cost heading would
# be malformed on all twelve. See the docstring: each page gets cost_h2.
for s in SERVICES:
    assert ' in ' + PLACE_IN in s['title'], s['slug']
    assert ' in ' + PLACE not in s['title'], (
        '%s: the title must read "in the Northwest Territories"' % s['slug'])


def build(s):
    """As the family's build(), with the article threaded through the prose.

    Every position that reads "in <place>" in a sentence takes PLACE_IN, and
    the cost heading is derived against PLACE_IN too. The schema, the data
    table header and the meta fields keep the bare name, which is the
    jurisdiction's name rather than a sentence.
    """
    url = SITE + '/' + s['slug'] + '/'
    b = ['<!-- wp:html -->', CSS + '<div class="cnf-hero"><div class="cnf-hero-in">'
         '<h1>' + s['title'] + '</h1><p class="cnf-hero-sub">' + FEE_TITLE +
         '</p><p class="cnf-hero-lede">We are a registered EFILE electronic '
         'filer. Your return is transmitted to the Canada Revenue Agency '
         'electronically.</p>'
         '<p><a class="cnf-hero-btn" href="' + FORM + '">Start Nil T2 Filing NOW</a>'
         '</p></div></div>']
    b.append('<div class="cnf-w">')
    b.append('<nav class="cnf-crumb" aria-label="Breadcrumb">'
             + a(SITE + '/', 'Nil T2 filing in Canada') + ' &rsaquo; '
             + a(HUB, 'Nil T2 filing in ' + PLACE_IN) + ' &rsaquo; '
             '<span aria-current="page">' + s['title'] + '</span></nav>')
    b.append('<p class="cnf-by">Written and reviewed by '
             + a(SITE + '/sharad-gondaliya-cpa/', 'Sharad Gondaliya, CPA (Ontario)')
             + ', CPA Ontario Membership 61040184.</p>')
    b.append('<p class="cnf-rev">Last reviewed: ' + s.get('reviewed', TODAY) + '</p>')

    b.append('<h2>' + s['lead_h2'] + '</h2>')
    for p in s['lead']:
        b.append('<p>' + p + '</p>')

    # Plan line 1212: the place data row and the place paragraph.
    b.append('<h2>' + PLACE + ' Data</h2>')
    b.append('<table class="cnf-tbl"><thead><tr><th scope="col">Item</th>'
             '<th scope="col">' + PLACE + '</th><th scope="col">Source</th></tr>'
             '</thead><tbody>')
    for item, val, src in JD.place_rows(PLACE_SLUG, PLACE):
        b.append('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (item, val, src))
    b.append('</tbody></table>')
    b.append('<p>' + PLACE_PARA + '</p>')
    b.append('<p class="cnf-cap">The T2 due date comes from the Income Tax Act '
             'and does not vary by province or territory. Corporation counts '
             'are the Canada Revenue Agency&rsquo;s own, rounded to the '
             'nearest ten, taken from the jurisdiction code on the T2 return, '
             'and they include tax-exempt and inactive corporations. They are '
             'refreshed when the Canada Revenue Agency reissues the table.</p>')

    for h2, paras in s['extra']:
        b.append('<h2>' + h2 + '</h2>')
        for p in paras:
            b.append('<p>' + p + '</p>')

    b.append('<h2>Who This Is For</h2>')
    b.append('<p>' + NOT_NIL_1 + '</p>')
    b.append('<p>' + NOT_NIL_2_NT + '</p>')

    b.append('<h2>How ' + s['title'] + ' Works</h2>')
    b.append('<ol><li>Type your corporation name. We fill the Business Number '
             'and incorporation date.</li><li>Pick the tax years to file and '
             'confirm the corporation had no activity in each of them.</li>'
             '<li>Complete the attestation and identity check, then pay '
             + FEE + '.</li><li>Sign '
             'Form T183CORP. We transmit your return electronically.</li></ol>')
    b.append('<p>Your CRA confirmation is emailed within 3 business days. '
             'Business days are Monday to Friday and exclude statutory '
             'holidays in ' + PLACE_IN + '.</p>')

    # Derived against PLACE_IN, not PLACE: every title here carries the
    # article, so replacing ' in ' + PLACE would match nothing and leave the
    # whole title in front of a second "Cost in Northwest Territories".
    b.append('<h2>' + s.get('cost_h2', s['title'].replace(' in ' + PLACE_IN, '')
                            + ' Cost in ' + PLACE_IN) + '</h2>')
    b.append('<p>' + FEE + '. Each tax year is a separate return and carries '
             'the same fee. See the full '
             + a(SITE + '/pricing/nil-t2-filing-cost/', 'nil T2 filing cost')
             + '.</p>')

    b.append('<h2>Filings This Does Not Cover</h2>')
    b.append('<div class="cnf-box"><ul>')
    # Existence only. No due date, no fee, no statute, no filing route and no
    # striking threshold: see the docstring for why each is withheld.
    b.append('<li>Your ' + PLACE + ' annual return with the territorial '
             'registry. It is a registry filing rather than a tax return, it '
             'carries no tax, and it is not covered by the $300.00 fee.</li>')
    b.append('<li>A federal Corporations Canada annual return, at $12.00, if '
             'your corporation is federally incorporated.</li>')
    b.append('<li>A nil GST/HST return or a nil payroll return.</li>')
    b.append('<li>RC145 closure of a GST/HST or payroll account.</li></ul>')
    b.append('<p>We tell you which of these you still owe.</p></div>')

    nh, nl = s['national']
    b.append('<p>Read the national page on ' + a(SITE + nh, nl) + ', or see '
             'every ' + PLACE + ' page on the '
             + a(HUB, 'nil T2 filing in ' + PLACE_IN + ' hub') + '.</p>')
    b.append('<p><a class="cnf-btn" href="' + FORM + '">Start Nil T2 Filing NOW</a></p>')
    b.append('<p class="cnf-foot">Your return is prepared and transmitted in '
             'Canada. Our credentials are never shared and no part of your '
             'file is sent offshore. ' + a(SITE + '/', 'Nil T2 filing in Canada')
             + '</p>')
    b.append('</div>')

    schema = {"@context": "https://schema.org", "@graph": [
      {"@type": "Service", "@id": url + "#service", "name": s['title'],
       "serviceType": "Nil T2 corporate income tax return filing", "url": url,
       "description": NOT_NIL_1,
       "areaServed": {"@type": AREA_TYPE, "name": PLACE},
       "provider": {"@id": SITE + "/#accountingservice"},
       "offers": {"@type": "Offer", "name": s['title'], "price": "300.00",
                  "priceCurrency": "CAD",
                  "description": FEE, "url": FORM,
                  "areaServed": {"@type": AREA_TYPE, "name": PLACE}}},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Nil T2 filing in Canada",
         "item": SITE + "/"},
        {"@type": "ListItem", "position": 2,
         "name": "Nil T2 filing in " + PLACE_IN, "item": HUB},
        {"@type": "ListItem", "position": 3, "name": s['title'], "item": url}]}]}
    b.append('<script type="application/ld+json">' + json.dumps(schema) + '</script>')
    b.append('<!-- /wp:html -->')
    return '\n'.join(b)


def meta(s):
    return {
     'site-sidebar-layout': 'no-sidebar', 'site-content-layout': 'page-builder',
     'ast-site-content-layout': 'full-width-container',
     'site-post-title': 'disabled', 'ast-breadcrumbs-content': 'disabled',
     'ast-featured-img': 'disabled',
     'cnf_service_slug': s['service'], 'cnf_place_slug': PLACE_SLUG,
     'cnf_place_name': PLACE, 'cnf_place_type': J['ptype'],
     'cnf_jurisdiction_return': 'T2',
     # The field name is cnf_provincial_return_name family-wide; the VALUE
     # reads for a territory. Renaming the key would orphan the 132 pages
     # already live, so the key stays and the wording moves.
     'cnf_provincial_return_name':
        'None. Northwest Territories territorial corporate income tax is '
        'assessed on the federal T2 return.',
     # Not an HST jurisdiction. No rate was sourced in this pass, so no
     # tax-inclusive total is computed and these two fields stay empty rather
     # than carrying an arithmetic nobody checked. Same open item as the eleven
     # jurisdictions before it.
     'cnf_price_incl_hst': '', 'cnf_overflow_price_incl_hst': '',
     'cnf_deadline_rule':
        "The T2 is due within six months of the corporation's fiscal year-end, "
        "every year until the corporation is formally dissolved.",
     'cnf_unique_data_block_json': json.dumps(
        JD.unique_block(PLACE_SLUG, PLACE, J['ptype'])),
     'cnf_last_verified_et': s.get('reviewed_iso', ISO),
     'cnf_primary_keyword': s['keyword'],
    }


def _recheck_place_claims():
    """Re-assert this territory's claims against the CRA table before building.

    Four stored paragraphs in four jurisdictions have now needed correcting or
    completing before use, so this runs first rather than last.
    """
    J_ALL = JD._CRA['jurisdictions']
    nt = J_ALL[PLACE_SLUG]
    c = nt['counts']
    assert c == [1770, 1730, 1710, 1690, 1670, 1590], c

    # "1,590 ... for the 2023 tax year, down from 1,770 in 2018."
    assert c[0] == 1770 and c[-1] == 1590, c
    assert c[-1] < c[0], c
    assert nt['change_2018_2023'] == -180, nt['change_2018_2023']

    # "the steepest proportional fall of any jurisdiction in the country over
    # the six years". Computed across every jurisdiction in the table, not
    # asserted against a remembered figure.
    pcts = sorted((v['pct_change'], k) for k, v in J_ALL.items())
    assert pcts[0][1] == PLACE_SLUG, pcts[:3]
    assert pcts[0][0] == -10.2, pcts[0]
    # Only one other jurisdiction fell at all, which is why "steepest" is a
    # claim about a field of two rather than of thirteen. Stated here so a
    # later rewrite cannot quietly upgrade it to something stronger.
    fell = {k for k, v in J_ALL.items() if v['counts'][-1] < v['counts'][0]}
    assert fell == {PLACE_SLUG, 'newfoundland-and-labrador'}, sorted(fell)
    assert J_ALL['newfoundland-and-labrador']['pct_change'] == -9.0

    # "the count fell in every year of it." Strictly decreasing, every step.
    steps = [c[i] - c[i - 1] for i in range(1, len(c))]
    assert all(d < 0 for d in steps), steps
    assert steps == [-40, -20, -20, -20, -80], steps
    # Newfoundland and Labrador falls in every year too. A first draft of
    # these pages said falling every year was unique to this territory and
    # this assertion caught it; what is unique is the proportion, checked
    # above. Both members are pinned so the claim cannot be restored.
    monotone = {k for k, v in J_ALL.items()
                if all(v['counts'][i] < v['counts'][i - 1]
                       for i in range(1, len(v['counts'])))}
    assert monotone == {PLACE_SLUG, 'newfoundland-and-labrador'}, \
        sorted(monotone)

    # The sentence added to the stored paragraph: "80 of those 180 came off in
    # 2023 alone ... somewhere between 171 and 189."
    assert c[-2] - c[-1] == 80, c
    assert 80 * 2 < 180, 'the "very nearly half" reading must stay honest'
    notes = ' '.join(JD._CRA['notes']).lower()
    assert 'rounded to the nearest ten' in notes, JD._CRA['notes']
    lo = (c[0] - 5) - (c[-1] + 4)
    hi = (c[0] + 4) - (c[-1] - 5)
    assert (lo, hi) == (171, 189), (lo, hi)
    assert '171' in PLACE_PARA and '189' in PLACE_PARA
    assert '80 of those 180' in PLACE_PARA

    # The angle's load-bearing facts are the Canada Revenue Agency's own notes
    # on the table, not an inference about the North. Both are asserted because
    # COUNT_NOTE quotes them.
    assert 'assessed or reassessed' in notes, JD._CRA['notes']
    assert 'tax-exempt and inactive corporations' in notes, JD._CRA['notes']
    assert 'assessed or reassessed' in COUNT_NOTE
    assert 'inactive and tax-exempt corporations' in COUNT_NOTE
    assert '1,590' in COUNT_NOTE

    # The territory set, from ptype rather than guessed from the slug.
    EARLIER = {'ontario', 'british-columbia', 'alberta'}
    assert set(J_ALL) - set(JD.BY_SLUG) == EARLIER, \
        sorted(set(J_ALL) - set(JD.BY_SLUG))
    terr = {k for k in J_ALL
            if k not in EARLIER and JD.BY_SLUG[k]['ptype'] == 'territory'}
    assert terr == {'yukon', 'northwest-territories', 'nunavut'}, sorted(terr)
    assert PLACE_SLUG in terr
    assert J['ptype'] == 'territory', J['ptype']

    # Selection rule: next by corporate population after Yukon, with only
    # Nunavut below it.
    assert J_ALL['yukon']['counts'][-1] == 2430
    assert J_ALL['yukon']['counts'][-1] > c[-1]
    below = {k for k, v in J_ALL.items() if v['counts'][-1] < c[-1]}
    assert below == {'nunavut'}, sorted(below)

    # No separate territorial corporate income tax return, and the two that do
    # run their own are both provinces.
    assert PROV_RETURN is None, PROV_RETURN
    assert sorted(JD.OWN_CORPORATE_TAX) == ['alberta', 'quebec'], \
        sorted(JD.OWN_CORPORATE_TAX)
    for k in JD.OWN_CORPORATE_TAX:
        ptype = 'province' if k in EARLIER else JD.BY_SLUG[k]['ptype']
        assert ptype == 'province', (k, ptype)

    # NOT an HST jurisdiction.
    assert PLACE_SLUG not in JD.HST, PLACE_SLUG
    assert 'HST' not in FEE and 'HST' not in OVERFLOW, (FEE, OVERFLOW)

    # The place-data row label has to read "territorial" here.
    rows = JD.place_rows(PLACE_SLUG, PLACE)
    assert any('territorial corporate income tax return' in r[0] for r in rows), rows
    assert not any('provincial' in r[0] for r in rows), rows

    for n in ('1,590', '1,770', '180'):
        assert n in PLACE_PARA, n


if __name__ == '__main__':
    # Built complete: all twelve of line 304's services in one pass, making the
    # Northwest Territories the twelfth jurisdiction at 12 of 12.
    N_ = 12
    _recheck_place_claims()
    assert len(SERVICES) == N_, 'complete at twelve of twelve'
    assert len({s['slug'] for s in SERVICES}) == N_
    assert len({s['service'] for s in SERVICES}) == N_, 'one page per cnf_service'
    assert len({s['keyword'] for s in SERVICES}) == N_, 'line 1717: distinct keywords'
    assert len({s['title'] for s in SERVICES}) == N_, 'line 1717: distinct H1s'
    assert len({s['lead'][0][:120] for s in SERVICES}) == N_, \
        'line 1717: the first 120 words must differ'
    assert len({s['lead_h2'] for s in SERVICES}) == N_, \
        'the lead H2 must differ page to page'
    assert set(s['service'] for s in SERVICES) <= set(SERVICE_SLUGS)
    for s in SERVICES:
        c = build(s)
        assert 'T183' not in c or 'T183CORP' in c, '%s: bare T183' % s['slug']
        assert '$300.00 plus applicable sales tax' in c, (
            '%s: price string missing' % s['slug'])
        assert 'including HST' not in c, '%s: rule 9 including HST' % s['slug']
        assert 'plus HST' not in c, (
            '%s: names HST in a non-HST territory' % s['slug'])
        # Hard rule 8's converse, in this territory's own wording.
        assert 'no second corporate income tax return to file anywhere' in c, (
            '%s: must state that there is no separate territorial corporate '
            'income tax return' % s['slug'])
        # Territory wording, not province wording.
        assert 'territorial registry' in c, '%s: provincial registry' % s['slug']
        assert 'by province or territory' in c, '%s: caption' % s['slug']
        assert '"@type": "State"' not in c, (
            '%s: schema calls a territory a State' % s['slug'])
        # The Newfoundland defect: a derived cost heading that doubles a word.
        assert ' Cost Cost ' not in c.replace('>', ' ').replace('<', ' '), (
            '%s: doubled Cost in the derived cost heading' % s['slug'])
        # THIS jurisdiction's defect: the article. A bare "in Northwest
        # Territories" anywhere in the prose means a position was missed, and
        # the derived cost heading must not leave the whole title standing in
        # front of a second "Cost in".
        assert 'in Northwest Territories' not in c, (
            '%s: prose reads "in Northwest Territories" without the article'
            % s['slug'])
        assert 'Territories Cost in' not in c, (
            '%s: the derived cost heading kept the whole title' % s['slug'])
        io.open(os.path.join(HERE, s['slug'] + '.html'), 'w',
                encoding='utf-8').write(c)
        print('%-72s %6d bytes   excerpt %d' % (s['slug'], len(c.encode()),
                                                len(s['excerpt'])))

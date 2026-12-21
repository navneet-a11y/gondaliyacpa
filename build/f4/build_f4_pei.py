# -*- coding: utf-8 -*-
"""Family 4 service x place pages for Prince Edward Island: all twelve.

Tenth jurisdiction in the family, selected by its own rule: next by corporate
population after Newfoundland and Labrador's 17,800, at 9,220 assessed returns
for 2023. Only the three territories sit below it.

Design, CSS, section order, schema shape and the not-nil wording are imported
from build_f4_bc and build_f4_qc rather than copied, so the provinces cannot
drift apart.

THE NATIONAL LINK TARGETS ARE IMPORTED, NOT RETYPED. Newfoundland and Labrador
shipped with seven of its twelve national links written by pattern from the
service slug; five of those URLs did not exist and check_links.py caught them
only after all twelve pages were live. Retyping them more carefully is not a
fix, so this file derives NATIONAL from build_f4_nb's own SERVICES at import
time and asserts it covers all twelve services. A target can now only be wrong
here if it is wrong across the whole family.

THE STORED PARAGRAPH WAS CHECKED FIRST, AND ONE SENTENCE WAS CORRECTED.
Every figure in jur_data's Prince Edward Island paragraph verified against
docs/seo/cra-t2-jurisdiction-counts.json: 9,220 for 2023, 8,140 for 2018,
9,240 for 2022, the 20 between the last two, smallest of the ten provinces, and
"one of the fastest growing in the country" (second of thirteen at +13.27 per
cent, behind Ontario's +15.36). Two things were left deliberately unsharpened:
PEI leads Quebec by 0.005 of a percentage point, which is not a robust ranking
on data rounded to the nearest ten, so the paragraph does not claim second
place; and "roughly one for every eight" understates one-per-7.54, which is the
safe direction to round.

What did need fixing was the closing sentence, which read that "the
20-corporation fall from the 2022 figure of 9,240 is a handful of
dissolutions". Two overreaches in one clause: it treated a figure the table
rounds to the nearest ten as exact, and it named a cause the table does not
support. The counts move by amalgamation and by continuance out of the province
as well as by dissolution. It now gives the range the rounding actually allows,
eleven to twenty-nine, and says "leaving the rolls" rather than naming how.
That is the second stored paragraph in two jurisdictions to need correcting
before use.

THE ANGLE: SCALE IS NOT A CATEGORY THE RETURN RECOGNISES.

British Columbia is the opening end of corporate life, Saskatchewan the closing
end, Manitoba the flattened middle, Nova Scotia the register itself, New
Brunswick reading a record year by year, and Newfoundland and Labrador the
record following the corporation rather than the address. None of those is
available, and "lots of young corporations reaching a first year end" is
British Columbia's.

What is specific to the smallest corporate population in the country is that
the smallness changes nothing. The 9,220 corporations here file the identical
federal return, on the identical six-month deadline, as the 1,108,730 in
Ontario. There is no small-jurisdiction variant of the T2, no threshold below
which a corporation stops being a filer, and no lighter regime for a company
whose whole balance sheet is one share and a bank account. What is small about
a small corporation shows up as the figures on the return, not as fewer
returns or easier rules. These twelve are written about that, which is also
the question the owner of a tiny company actually arrives with: surely there is
a simpler path for something this small, and there is not.

PRINCE EDWARD ISLAND HAS NO SEPARATE PROVINCIAL RETURN. Only Quebec and Alberta
administer their own corporate income tax. Plan line 1212 requires this to be
stated rather than left out, and ONE_RETURN below is worded differently from
Saskatchewan's, Manitoba's, Nova Scotia's, New Brunswick's and Newfoundland's
on purpose: the fact is shared and mandatory, the sentence does not have to be,
and 6(k) measures sentences.

PRICE. The fourth HST jurisdiction in the family. The pages read "$300.00 plus
HST per tax year" and the build asserts that string while refusing both
"including HST" and "applicable sales tax". No rate and no tax-inclusive total:
cnf_price_incl_hst stays empty as on the nine before it.

NO INVENTED FIGURES. Nothing about the provincial registry's annual return fee,
its due date, its statutory authority, or how long non-filing runs before a
registrar may dissolve a corporation appears anywhere; none of it was
sourceable in this pass.
"""
import io, json, os

from build_f4_bc import NOT_NIL_1, NOT_NIL_2, a, SITE, FORM
from build_f4_qc import CSS           # the 2026-11-12 container fix
import build_f4_nb as _NB             # for its live-verified national targets

import jur_data as JD

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE_SLUG = 'prince-edward-island'
J = JD.BY_SLUG[PLACE_SLUG]
PLACE = J['name']
HUB = SITE + J['hub']
TODAY, ISO = 'December 21, 2026', '2026-12-21'
FEE = JD.fee(PLACE_SLUG)
FEE_TITLE = JD.fee_title(PLACE_SLUG)
OVERFLOW = JD.overflow(PLACE_SLUG)
PROV_RETURN = JD.prov_return(PLACE_SLUG)        # None: no separate return
PLACE_PARA = JD.trajectory(PLACE_SLUG, PLACE)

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

# British Columbia's not-nil paragraph names the sales-tax overflow price, which
# is the wrong tax here. Rewritten from the shared string, not retyped.
NOT_NIL_2_PEI = NOT_NIL_2.replace(
    '$350.00 plus applicable sales tax per year', OVERFLOW)
assert NOT_NIL_2_PEI != NOT_NIL_2, 'overflow price substitution did not apply'
assert 'applicable sales tax' not in NOT_NIL_2_PEI
assert '$350.00 plus HST per year' in NOT_NIL_2_PEI

QUAL = ('A true nil return carries no percentage late-filing penalty, because '
        'that penalty is a percentage of tax owing and the corporation owes '
        '$0.00. The unfiled year still stays open forever, invites a demand to '
        'file and an arbitrary assessment, blocks a clearance certificate and '
        'dissolution, and costs a non-resident-owned corporation $25.00 per '
        'day up to $2,500.00.')

ONE_RETURN = (
 'The provincial share of a Prince Edward Island corporation&rsquo;s tax is '
 'worked out on the federal T2 and collected with it, so there is one return '
 'and one deadline rather than a federal set and a provincial set. Only Quebec '
 'and Alberta run their own corporate income tax returns, the CO-17 and the '
 'AT1.')

# The subject these twelve share, stated once and referenced rather than
# re-typed: the obligation is not scaled to the size of anything.
SCALE_NOTE = (
 'Nothing in the return is scaled to the size of the province or the size of '
 'the company. The corporation here files what a corporation in Ontario files, '
 'on the same six-month deadline, and there is no threshold below which a '
 'company becomes too small to be a filer. What a small company&rsquo;s '
 'smallness changes is the figures on the return, not how many of them are '
 'owed or when.')

def N(service):
    """The national link target for a service, from the derived map."""
    return NATIONAL[service]


SERVICES = [

 dict(
  slug='nil-t2-filing-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing',
  title='Nil T2 Filing in Prince Edward Island',
  keyword='nil t2 filing prince edward island',
  national=N('nil-t2-filing'),
  lead_h2='The Same Return the Largest Province Files',
  lead=['A Prince Edward Island corporation files the federal T2 for every tax '
        'year it was in existence, and it is the same T2, with the same '
        'schedules and the same six-month deadline, that a corporation in '
        'Ontario files. The province being the smallest corporate population '
        'in the country changes none of that. A year with nothing in it is '
        'reported as a nil year, and that return is ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Makes a Return Nil',
          ['A nil return reports no income and no expenses for the tax year. '
           'The corporation still exists, still holds a Business Number and '
           'still has a year end, so the return is still expected. Filing it '
           'is what keeps the corporation&rsquo;s record with the Canada '
           'Revenue Agency current.']),
         ('There Is No Size Below Which Filing Stops',
          ['No threshold of revenue, assets or employees releases a '
           'corporation from the return. A company whose entire balance sheet '
           'is one share and a bank account is as much a filer as one with a '
           'payroll, and the reason is simply that it exists.',
           'That is usually the surprise. People expect something this small '
           'to have a simpler path, and the simplicity is in what the return '
           'says rather than in whether it is owed.'])],
  excerpt='Nil T2 filing for a Prince Edward Island corporation that existed '
          'through the tax year and did nothing in it. ' + FEE + '.'),

 dict(
  slug='catch-up-nil-t2-filing-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='catch-up-nil-t2-filing',
  title='Catch-Up Nil T2 Filing in Prince Edward Island',
  keyword='catch-up nil t2 filing prince edward island',
  national=N('catch-up-nil-t2-filing'),
  lead_h2='A Short Company History Is Still a Sequence',
  lead=['Where a Prince Edward Island corporation has several quiet years '
        'behind it, those years are prepared from the earliest forward. A '
        'small company does not get to file them as one document or in any '
        'order it likes: each return opens on the closing position of the one '
        'before it, so the sequence has to be built rather than assembled. '
        'Each year is its own return at ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Carries Forward Even on a Tiny Balance Sheet',
          ['Share capital as issued, retained earnings or accumulated deficit, '
           'and any shareholder loan running either way all pass into the next '
           'return as its opening figures. On a dormant company those numbers '
           'are small and they are also the only numbers there are, which '
           'makes an out-of-order sequence more visible rather than less.']),
         ('Two Quiet Years Are Two Returns',
          ['There is no combined return for a run of empty years and no '
           'discount for filing them together. Four years is four T2s, four '
           'T183CORP signatures and four times the fee.',
           'What catching up several at once does save is the back and forth: '
           'the year ends are confirmed once and the whole run is prepared '
           'from the same set of facts.'])],
  excerpt='Several unfiled nil years for a Prince Edward Island corporation, '
          'filed oldest first. ' + FEE + ' for each year.'),

 dict(
  slug='dormant-corporation-filing-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='dormant-corporation-filing',
  title='Dormant Corporation Filing in Prince Edward Island',
  keyword='dormant corporation filing prince edward island',
  national=N('dormant-corporation-filing'),
  lead_h2='Dormant Is Not a Smaller Kind of Corporation',
  lead=['A dormant Prince Edward Island corporation is not a reduced version '
        'of a trading one. It has the same filing obligation, the same year '
        'end and the same return, and the only difference is that the figures '
        'on that return are nil. Each dormant year is reported separately at '
        + FEE + '.',
        SCALE_NOTE, ONE_RETURN],
  extra=[('Nothing Registers Dormancy in Advance',
          ['There is no form that places a corporation into a dormant state '
           'and suspends its returns until it trades again. Dormancy is only '
           'ever established in hindsight, by a return that reports a year '
           'with nothing in it.']),
         ('A Dormant Company Is Still in the Provincial Count',
          ['The 9,220 figure above counts corporations the Canada Revenue '
           'Agency records as inactive alongside the trading ones, so being '
           'dormant does not take a company out of it.',
           'What takes a company out is dissolution, amalgamation or a '
           'continuance into another jurisdiction, and each of those needs the '
           'dormant years filed first.'])],
  excerpt='Dormant corporation T2 filing in Prince Edward Island, for a '
          'company that existed and did nothing. ' + FEE + '.'),

 dict(
  slug='final-t2-before-dissolution-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='final-t2-before-dissolution',
  title='Final T2 Before Dissolution in Prince Edward Island',
  keyword='final t2 before dissolution prince edward island',
  national=N('final-t2-before-dissolution'),
  lead_h2='Winding Up a Small Company Is Not a Smaller Job',
  lead=['Closing a Prince Edward Island corporation that never traded takes '
        'the same steps as closing one that did: the final tax year is '
        'reported, every year still open behind it is reported, and a '
        'clearance certificate is requested before anything is distributed. '
        'Having nothing to distribute shortens none of it. Each nil year, the '
        'final one included, is ' + FEE + '.',
        ONE_RETURN],
  extra=[('Why the Certificate Matters Even at Nil',
          ['Distributing a corporation&rsquo;s property before a clearance '
           'certificate has issued can leave whoever distributed it personally '
           'answerable for tax the corporation turns out to owe. On a company '
           'that earned nothing the amount at risk is usually nothing, and the '
           'protection costs only the filing it already owed.']),
         ('The Order Is Fixed and the Last Return Is Last',
          ['The certificate will not issue over an outstanding year, so the '
           'run is filed oldest first and the final return goes in at the end '
           'of it rather than on its own.',
           'A company with four open years and a dissolution in mind is '
           'therefore five returns away from the request, not one.'])],
  excerpt='The final T2 for a Prince Edward Island corporation being wound up, '
          'plus any nil years still open behind it. ' + FEE + '.'),

 dict(
  slug='t2-short-filing-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='t2-short-filing',
  title='T2 Short Return Filing in Prince Edward Island',
  keyword='t2 short return prince edward island',
  national=N('t2-short-filing'),
  lead_h2='The One Place Where Being Small Does Shorten Something',
  lead=['The T2 Short is the exception to everything else on these pages. It '
        'is two pages where the full return is eight, and a Prince Edward '
        'Island corporation with a quiet year and simple affairs will often '
        'qualify for it. What it shortens is the form, not the obligation: the '
        'year is still filed, on the same deadline, at ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Decides Whether It Fits',
          ['The corporation&rsquo;s circumstances for that tax year, not a '
           'preference. Whether it was resident in Canada throughout, whether '
           'it had a permanent establishment in more than one jurisdiction, '
           'and whether any amount was claimed that the short form has no line '
           'for are each tested year by year.']),
         ('Qualifying Is Not Permanent',
          ['A corporation can use the short return for one year and not the '
           'next, because the test is applied to the year rather than to the '
           'company. A single event in an otherwise quiet year is enough to '
           'move it onto the full form.',
           'The fee does not move with the form. A short year and a full year '
           'are both ' + FEE + '.'])],
  excerpt='T2 Short return filing for a Prince Edward Island corporation whose '
          'quiet year qualifies for the two-page form. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-cost-in-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-cost',
  title='Nil T2 Filing Cost in Prince Edward Island',
  keyword='nil t2 filing cost prince edward island',
  national=N('nil-t2-filing-cost'),
  cost_h2='What the Fee Buys, and What It Leaves',
  lead_h2='One Price, and It Is Not Set by the Size of Anything',
  lead=['Nil T2 filing for a Prince Edward Island corporation is ' + FEE + '. '
        'The figure does not move with the size of the company, the size of '
        'the province, the age of the year or how many years are being caught '
        'up at once. A year in which the corporation earned anything at all is '
        'not nil and goes to gondaliyacpa.ca at ' + OVERFLOW + '.',
        ONE_RETURN],
  extra=[('What the Fee Covers',
          ['Preparation of the T2 with its GIFI schedules, Schedule 50 where '
           'it applies and Schedule 24 where the year is a first return, CPA '
           'review before anything is sent, the T183CORP for electronic '
           'signature, and transmission as a registered EFILE electronic '
           'filer.']),
         ('What Sits Outside It',
          ['The provincial registry&rsquo;s annual return is a registry filing '
           'rather than a tax return. It carries no tax, it is not part of the '
           'T2, and it is not covered by this fee.',
           'Nor is a year that was not nil, a clearance certificate request, '
           'or any reporting a corporation may owe for property held outside '
           'Canada.'])],
  excerpt='What nil T2 filing costs for a Prince Edward Island corporation: '
          + FEE + ', whatever the size of the company.'),

 dict(
  slug='unfiled-corporate-tax-returns-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='unfiled-corporate-tax-returns',
  title='Unfiled Corporate Tax Returns in Prince Edward Island',
  keyword='unfiled corporate tax returns prince edward island',
  national=N('unfiled-corporate-tax-returns'),
  lead_h2='A Small Company Does Not Go Unnoticed',
  lead=['It is tempting to assume that a corporation this small, in a province '
        'this small, is beneath anybody&rsquo;s attention. The Canada Revenue '
        'Agency&rsquo;s records are not sorted that way: a Business Number '
        'with a year end and no return against it reads the same whatever the '
        'company behind it is worth. Each unfiled nil year is ' + FEE + '.',
        ONE_RETURN],
  extra=[('What an Open Year Can Do While It Sits',
          [QUAL]),
         ('The Gap Usually Surfaces Through Somebody Else',
          ['A bank reviewing an account, a buyer for the one asset the company '
           'holds, a lawyer acting on an estate, or a registrar asking for an '
           'overdue annual return: in practice it is almost always a third '
           'party that brings the years to light rather than a letter.',
           'By then the request usually has a date attached to it, which is '
           'why the years are cheaper to deal with before one arrives than '
           'after.'])],
  excerpt='Unfiled T2 returns for a Prince Edward Island corporation, however '
          'small the company. ' + FEE + ' per nil year.'),

 dict(
  slug='no-activity-corporation-tax-return-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='no-activity-corporation-tax-return',
  title='No Activity Corporation Tax Return in Prince Edward Island',
  keyword='no activity corporation tax return prince edward island',
  national=N('no-activity-corporation-tax-return'),
  lead_h2='An Empty Year Still Has a Shape',
  lead=['A Prince Edward Island corporation that did nothing at all in a tax '
        'year still files a return for it, and that return is not blank. It '
        'reports no income, no expenses, and the balance sheet as it stood at '
        'the year end, which is usually a bank balance and the shares. That is '
        'a complete answer to the year rather than an absent one, and it is '
        + FEE + '.',
        ONE_RETURN],
  extra=[('No Revenue and No Expenses Are Separate Questions',
          ['A year with no revenue but a bank charge, a registry fee or an '
           'accounting fee in it is not quite a year with nothing in it. Both '
           'sides are still reported and the fee is unchanged; what differs is '
           'the figures. A corporation that paid its own accountant during an '
           'otherwise empty year has an expense to show and no income against '
           'it, which is a loss rather than a blank.']),
         ('What a Loss on an Empty Year Is Worth',
          ['A non-capital loss from a year with costs and no revenue does not '
           'vanish at the year end. It is reported on the return it arose in '
           'and is available against income in other years under the rules '
           'that govern carry-backs and carry-forwards, which is a reason to '
           'file a quiet year properly rather than approximately.',
           'Whether any particular loss is usable depends on facts beyond a '
           'nil return, and nothing here decides that. What the return does is '
           'put the figure on the record in the year it belongs to, which is '
           'the step that cannot be taken later.']),
         ('The Closing Figures Are the Next Year&rsquo;s Opening Ones',
          ['Whatever the corporation held at the year end becomes the opening '
           'position of the following return, so even a year of total '
           'inactivity leaves a figure the next year depends on.',
           'That is why a run of empty years is prepared in sequence rather '
           'than as a stack of identical blanks.'])],
  excerpt='The T2 for a Prince Edward Island corporation with no activity at '
          'all in the tax year. ' + FEE + '.'),

 dict(
  slug='numbered-corporation-nil-filing-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='numbered-corporation-nil-filing',
  title='Numbered Corporation Nil Filing in Prince Edward Island',
  keyword='numbered corporation nil filing prince edward island',
  national=N('numbered-corporation-nil-filing'),
  lead_h2='No Name, No Trade, Same Return',
  lead=['A numbered Prince Edward Island corporation files exactly as a named '
        'one does. The number is its legal name, it goes on the return as the '
        'registry holds it, and a nil year is ' + FEE + '. Nothing about '
        'having no trading name, no customers and no revenue puts a company '
        'into a different category of filer.',
        ONE_RETURN],
  extra=[('What the Return Is Filed Against',
          ['The Business Number rather than the name. The registered name goes '
           'on the return and has to match character for character, but the '
           'Agency holds the year against the Business Number, which is why a '
           'company that later takes a name keeps one continuous filing '
           'history.']),
         ('Small and Numbered Is the Commonest Shape Here',
          ['A corporation formed for a purpose that did not happen rarely '
           'acquires a name, and on a corporate population this size those '
           'companies are a visible share of it rather than a rounding.',
           'They are also the ones most likely to reach several year ends '
           'before anyone looks, because nothing about them generates post.'])],
  excerpt='Nil T2 filing for a numbered Prince Edward Island corporation. '
          + FEE + '.'),

 dict(
  slug='inactive-holding-corporation-t2-filing-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='inactive-holding-corporation-t2-filing',
  title='Inactive Holding Corporation T2 Filing in Prince Edward Island',
  keyword='inactive holding corporation t2 filing prince edward island',
  national=N('inactive-holding-corporation-t2-filing'),
  lead_h2='What It Holds Does Not Decide the Year. What It Received Does',
  lead=['A holding corporation is not nil in any year it received something. A '
        'dividend from the company beneath it, interest on a balance, rent '
        'from property it owns or proceeds from anything sold all make the '
        'year an ordinary T2, and that return belongs at gondaliyacpa.ca at '
        + OVERFLOW + '. Where nothing was paid out to it and nothing was '
        'disposed of, the year is nil at ' + FEE + '.',
        ONE_RETURN],
  extra=[('The Size of the Holding Is Not the Test',
          ['A holdco sitting on a single small parcel and one sitting on a '
           'portfolio are tested the same way, because the question is '
           'whether anything came in rather than how much is held. A large '
           'quiet holding is nil and a small one that collected a month of '
           'rent is not.']),
         ('Why These Companies Outlive Their Reason',
          ['A holding company is usually built around something: a property, '
           'an operating business, a shareholding. When that thing is sold or '
           'closed the holdco frequently stays, because dissolving it is work '
           'nobody is being paid to do.',
           'Each of those years is a nil return, and they accumulate quietly '
           'until something forces the question.'])],
  excerpt='T2 filing for an inactive Prince Edward Island holding corporation '
          'whose holdings paid nothing. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-deadline-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-deadline',
  title='Nil T2 Filing Deadline in Prince Edward Island',
  keyword='nil t2 filing deadline prince edward island',
  national=N('nil-t2-filing-deadline'),
  lead_h2='Six Months, and It Is a Federal Six Months',
  lead=['The T2 is due six months after the end of the corporation&rsquo;s '
        'fiscal year. That comes from the Income Tax Act and is the same in '
        'every province and territory, so there is no shorter or longer '
        'Prince Edward Island version of it. The date that matters is the year '
        'end the Canada Revenue Agency holds, and a return transmitted against '
        'any other date is rejected rather than accepted late. Each nil year '
        'is ' + FEE + '.',
        ONE_RETURN],
  extra=[('Where the Year End Came From',
          ['The first return set it, and that return could close on any date '
           'within fifty-three weeks of incorporation. Every year end '
           'afterwards falls on that anniversary, which is why an unexpected '
           'date almost always traces back to a first year nobody chose '
           'deliberately.']),
         ('A Second Date That Is Not This One',
          ['The provincial registry&rsquo;s annual return has its own schedule '
           'and no connection to the six months. It is a registry filing, it '
           'carries no tax, and filing the T2 does not answer it.',
           'Both can be overdue at the same time, and clearing one does not '
           'clear the other.'])],
  excerpt='When a nil T2 is due for a Prince Edward Island corporation: six '
          'months after the fiscal year-end. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-for-non-resident-owned-corporations-prince-edward-island',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-for-non-resident-owned-corporations',
  title='Nil T2 Filing for Non-Resident Owned Corporations in Prince Edward Island',
  keyword='non-resident owned corporation nil t2 prince edward island',
  national=N('nil-t2-filing-for-non-resident-owned-corporations'),
  lead_h2='The One Penalty a Nil Year Cannot Shrug Off',
  lead=['Where the corporation is owned from outside Canada, a late nil return '
        'carries $25.00 per day to a maximum of $2,500.00 per year, and it '
        'applies whether or not any tax was owing. It is the one penalty on '
        'these pages that does not scale down to nothing when the year does, '
        'which makes these the years worth dealing with first. Each nil year '
        'is ' + FEE + '.',
        ONE_RETURN],
  extra=[('Why It Behaves Differently',
          ['The ordinary late-filing penalty is a percentage of tax owing, so '
           'on a nil year it works out at a percentage of nothing. This one is '
           'a flat daily amount in its own right, so a quiet year left alone '
           'accrues real money for as long as it is left.']),
         ('A Small Island Company With Owners Abroad',
          ['The corporation is a Prince Edward Island corporation whoever holds '
           'its shares, and it files the same return on the same deadline. '
           'Where the owners live changes the penalty exposure, not the '
           'return.',
           'A corporation with owners abroad may also have reporting to do for '
           'property held outside Canada, which is separate from the T2 and is '
           'not covered by this fee.'])],
  excerpt='Nil T2 filing for a non-resident owned Prince Edward Island '
          'corporation, where $25.00 per day applies. ' + FEE + '.'),

]
assert len(SERVICES) == 12
assert [s['service'] for s in SERVICES] == list(SERVICE_SLUGS), 'plan line 304 order'
assert len({s['slug'] for s in SERVICES}) == 12
assert len({s['lead_h2'] for s in SERVICES}) == 12
# Every national target came from the derived map, not from a hand-typed string.
for s in SERVICES:
    assert s['national'] == NATIONAL[s['service']], s['slug']
# The cost page must carry its own heading or build() derives "Cost Cost".
_cost = [s for s in SERVICES if s['service'] == 'nil-t2-filing-cost'][0]
assert 'cost_h2' in _cost, 'the cost page needs an explicit cost_h2'


def build(s):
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
             + a(HUB, 'Nil T2 filing in ' + PLACE) + ' &rsaquo; '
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
             'and does not vary by province. Corporation counts are the Canada '
             'Revenue Agency&rsquo;s own, rounded to the nearest ten, taken '
             'from the jurisdiction code on the T2 return, and they include '
             'tax-exempt and inactive corporations. They are refreshed when '
             'the Canada Revenue Agency reissues the table.</p>')

    for h2, paras in s['extra']:
        b.append('<h2>' + h2 + '</h2>')
        for p in paras:
            b.append('<p>' + p + '</p>')

    b.append('<h2>Who This Is For</h2>')
    b.append('<p>' + NOT_NIL_1 + '</p>')
    b.append('<p>' + NOT_NIL_2_PEI + '</p>')

    b.append('<h2>How ' + s['title'] + ' Works</h2>')
    b.append('<ol><li>Type your corporation name. We fill the Business Number '
             'and incorporation date.</li><li>Pick the tax years to file and '
             'confirm the corporation had no activity in each of them.</li>'
             '<li>Complete the attestation and identity check, then pay '
             + FEE + '.</li><li>Sign '
             'Form T183CORP. We transmit your return electronically.</li></ol>')
    b.append('<p>Your CRA confirmation is emailed within 3 business days. '
             'Business days are Monday to Friday and exclude ' + PLACE
             + ' statutory holidays.</p>')

    b.append('<h2>' + s.get('cost_h2', s['title'].replace(' in ' + PLACE, '')
                            + ' Cost in ' + PLACE) + '</h2>')
    b.append('<p>' + FEE + '. Each tax year is a separate return and carries '
             'the same fee. See the full '
             + a(SITE + '/pricing/nil-t2-filing-cost/', 'nil T2 filing cost')
             + '.</p>')

    b.append('<h2>Filings This Does Not Cover</h2>')
    b.append('<div class="cnf-box"><ul>')
    # Existence only. No due date, no fee, no statute, no filing route and no
    # dissolution threshold: see the docstring for why each is withheld.
    b.append('<li>Your ' + PLACE + ' annual return with the provincial '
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
             + a(HUB, 'nil T2 filing in ' + PLACE + ' hub') + '.</p>')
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
       "areaServed": {"@type": "State", "name": PLACE},
       "provider": {"@id": SITE + "/#accountingservice"},
       "offers": {"@type": "Offer", "name": s['title'], "price": "300.00",
                  "priceCurrency": "CAD",
                  "description": FEE, "url": FORM,
                  "areaServed": {"@type": "State", "name": PLACE}}},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Nil T2 filing in Canada",
         "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Nil T2 filing in " + PLACE,
         "item": HUB},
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
     'cnf_provincial_return_name':
        'None. Prince Edward Island corporate income tax is assessed on the '
        'federal T2 return.',
     # The fourth HST jurisdiction in the family. The RATE was not sourced in
     # this pass, so no tax-inclusive total is computed and these two fields
     # stay empty rather than carrying an arithmetic nobody checked. Same open
     # item as the nine jurisdictions before it.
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
    """Re-assert Prince Edward Island's claims against the CRA table.

    Two stored paragraphs in two jurisdictions have now needed correcting
    before use, so this runs before anything is written rather than after.
    """
    J_ALL = JD._CRA['jurisdictions']
    pe = J_ALL[PLACE_SLUG]
    c = pe['counts']
    assert c == [8140, 8450, 8700, 9050, 9240, 9220], c

    # "9,220 ... for the 2023 tax year, up from 8,140 in 2018."
    assert c[0] == 8140 and c[-1] == 9220, c
    assert c[-1] > c[0], c

    # "the smallest corporate population of any province". Territories are
    # taken from jur_data's ptype rather than guessed from the slug. BY_SLUG
    # covers only the ten jurisdictions built from jur_data; Ontario, British
    # Columbia and Alberta predate it and have their own builders, so they are
    # named here and asserted to be exactly the difference.
    EARLIER = {'ontario', 'british-columbia', 'alberta'}
    assert set(J_ALL) - set(JD.BY_SLUG) == EARLIER, \
        sorted(set(J_ALL) - set(JD.BY_SLUG))
    terr = {k for k in J_ALL
            if k not in EARLIER and JD.BY_SLUG[k]['ptype'] == 'territory'}
    assert terr == {'yukon', 'northwest-territories', 'nunavut'}, sorted(terr)
    provs = {k: v['counts'][-1] for k, v in J_ALL.items() if k not in terr}
    assert len(provs) == 10, sorted(provs)
    assert min(provs, key=provs.get) == PLACE_SLUG, provs
    assert provs[PLACE_SLUG] == 9220

    # "proportionally one of the fastest growing in the country over the six
    # years". Second of thirteen, behind Ontario. Deliberately NOT written as
    # "second", because the margin over Quebec is 0.005 of a percentage point
    # and the counts are rounded to the nearest ten, so that ranking would not
    # survive the rounding. The assertion below pins the weaker claim that the
    # paragraph actually makes.
    growth = {k: v['counts'][-1] / v['counts'][0] - 1 for k, v in J_ALL.items()}
    rank = sorted(growth, key=growth.get, reverse=True)
    assert rank.index(PLACE_SLUG) <= 2, (rank[:4], growth[PLACE_SLUG])
    assert rank[0] == 'ontario', rank[:3]
    assert abs(growth[PLACE_SLUG] - growth['quebec']) < 0.0001, (
        'the PEI/Quebec margin is inside the rounding; do not claim second')

    # "roughly one corporation for every eight that existed in 2018."
    # One per 7.54 in fact, so "eight" understates, which is the safe rounding.
    per = 1.0 / growth[PLACE_SLUG]
    assert 7.0 < per < 8.0, per

    # "The count edged down from 9,240 in 2022 ... somewhere between eleven and
    # twenty-nine corporations." Both figures are rounded to the nearest ten,
    # so the true fall is (9240-5)-(9220+4) .. (9240+4)-(9220-5) = 11 .. 29.
    assert pe['peak_year'] == 2022, pe['peak_year']
    assert c[-2] == 9240 and max(c) == c[-2], c
    assert c[-2] - c[-1] == 20, c
    notes = ' '.join(JD._CRA['notes']).lower()
    assert 'rounded to the nearest ten' in notes, JD._CRA['notes']
    lo = (c[-2] - 5) - (c[-1] + 4)
    hi = (c[-2] + 4) - (c[-1] - 5)
    assert (lo, hi) == (11, 29), (lo, hi)
    # and the sentence that replaced the "handful of dissolutions" claim must
    # not have reintroduced a cause the table does not support.
    assert 'dissolutions' not in PLACE_PARA, PLACE_PARA
    assert 'leaving the rolls' in PLACE_PARA

    # Selection rule: next by corporate population after Newfoundland and
    # Labrador, with only the three territories below it.
    assert J_ALL['newfoundland-and-labrador']['counts'][-1] == 17800
    assert J_ALL['newfoundland-and-labrador']['counts'][-1] > c[-1]
    below = {k for k, v in J_ALL.items() if v['counts'][-1] < c[-1]}
    assert below == terr, sorted(below)

    # No separate provincial corporate income tax return.
    assert PROV_RETURN is None, PROV_RETURN
    assert sorted(JD.OWN_CORPORATE_TAX) == ['alberta', 'quebec'], \
        sorted(JD.OWN_CORPORATE_TAX)

    # An HST jurisdiction, which is why these pages name HST.
    assert PLACE_SLUG in JD.HST, PLACE_SLUG

    for n in ('9,220', '8,140', '9,240'):
        assert n in PLACE_PARA, n


if __name__ == '__main__':
    # Built complete: all twelve of line 304's services in one pass, making
    # Prince Edward Island the tenth jurisdiction at 12 of 12.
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
        assert '$300.00 plus HST' in c, '%s: price string missing' % s['slug']
        assert 'including HST' not in c, '%s: rule 9 including HST' % s['slug']
        assert 'applicable sales tax' not in c, (
            '%s: names the wrong tax for an HST province' % s['slug'])
        # Hard rule 8's converse, in this province's own wording.
        assert 'one return and one deadline' in c, (
            '%s: must state that there is no separate provincial corporate '
            'income tax return' % s['slug'])
        # The Newfoundland defect: a derived cost heading that doubles a word.
        assert ' Cost Cost ' not in c.replace('>', ' ').replace('<', ' '), (
            '%s: doubled Cost in the derived cost heading' % s['slug'])
        io.open(os.path.join(HERE, s['slug'] + '.html'), 'w',
                encoding='utf-8').write(c)
        print('%-72s %6d bytes   excerpt %d' % (s['slug'], len(c.encode()),
                                                len(s['excerpt'])))

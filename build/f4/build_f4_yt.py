# -*- coding: utf-8 -*-
"""Family 4 service x place pages for Yukon: all twelve.

Eleventh jurisdiction in the family and the FIRST TERRITORY. Selected by the
same rule as the ten before it: next by corporate population after Prince
Edward Island's 9,220, at 2,430 assessed returns for 2023. Only the Northwest
Territories and Nunavut sit below it.

Design, CSS, section order, schema shape and the not-nil wording are imported
from build_f4_bc and build_f4_qc rather than copied, so the jurisdictions
cannot drift apart. The national link targets are imported from build_f4_nb,
not retyped, for the reason Prince Edward Island's docstring gives: Newfoundland
shipped five national links to URLs that did not exist because they were
written by pattern from the service slug.

WHAT A TERRITORY CHANGES IN THE BUILD. Everything in the family so far assumed
a province, in three places that would each have shipped wrong here:

  1. jur_data.place_rows labelled its second row "Separate provincial corporate
     income tax return" for every jurisdiction. That is now derived from ptype
     in jur_data itself, so the Northwest Territories and Nunavut get it too.
  2. The schema named areaServed as {"@type": "State"}. Schema.org defines
     State as a state or province of a country, which a Canadian territory is
     not, so AREA_TYPE below derives AdministrativeArea from ptype.
  3. The place-data caption read "does not vary by province", and the excluded
     filings list named a "provincial registry". Both now read for a territory.

THE STORED PARAGRAPH WAS CHECKED FIRST, AND ONE SENTENCE WAS ADDED.
Every claim in jur_data's Yukon paragraph verified against
docs/seo/cra-t2-jurisdiction-counts.json before a word was written, which is
the third jurisdiction running that this check has been worth doing:

  2,430 for 2023 and 2,270 for 2018        both exact
  largest of the three territories         2,430 against 1,590 and 630
  more than the other two combined         2,430 against 2,220
  the only one of the three with more
    corporations than six years earlier    Yukon +160, NWT -180, Nunavut 0

The last of those survives only because it says "more". Nunavut is flat at 630
rather than lower, so a paragraph claiming Yukon was the only territory that
did not shrink would have been wrong. The wording was already right and was
left alone.

What the paragraph did not say was that 2023's 2,430 is down from 2,460 in
2022, which on a series this short reads as unbroken growth if it is left out.
A sentence was added giving the fall and the range the rounding allows, twenty-
one to thirty-nine, the same treatment Prince Edward Island's closing sentence
got. Both figures are rounded to the nearest ten, so the flat thirty the
subtraction suggests is not a figure the table supports.

THE ANGLE: "TERRITORY" IS A CODE ON THE RETURN, NOT A DIFFERENT RETURN.

British Columbia is the opening end of corporate life, Saskatchewan the closing
end, Manitoba the flattened middle, Nova Scotia the register itself, New
Brunswick reading a record year by year, Newfoundland and Labrador the record
following the corporation rather than the address, and Prince Edward Island the
smallness that changes nothing. None of those is available and the last of them
is the one closest to hand here, so these twelve are deliberately not about
being small.

What is specific to the first territory in the family is the assumption the
owner of a Yukon corporation actually arrives with: that being in a territory
puts the company under some separate northern arrangement, a different
authority, a different form, or an exemption that a province would not get.
It does not. The jurisdiction is a code on the T2 and the territorial share of
the tax is worked out on that same return, which is exactly the arrangement
eight of the ten provinces have. The line that does divide the country runs
between Quebec and Alberta, which administer their own corporate income tax,
and everywhere else, which does not; it has nothing to do with province against
territory, and both jurisdictions on the far side of it are provinces.

YUKON HAS NO SEPARATE TERRITORIAL RETURN. Plan line 1212 requires this stated
rather than left out. ONE_RETURN below is worded differently from Saskatchewan's,
Manitoba's, Nova Scotia's, New Brunswick's, Newfoundland's and Prince Edward
Island's on purpose: the fact is shared and mandatory, the sentence does not
have to be, and 6(k) measures sentences.

PRICE. Yukon is NOT in jur_data's HST set, so the pages read "$300.00 plus
applicable sales tax per tax year" and the build asserts that string while
refusing both "including HST" and any bare "plus HST". The shared not-nil
paragraph already names the sales-tax overflow price, so unlike the four HST
jurisdictions nothing is substituted into it; the build asserts that rather
than assuming it. cnf_price_incl_hst stays empty, as on the ten before it.

NO INVENTED FIGURES. Nothing about the territorial registry's annual return
fee, its due date, its statutory authority, or how long non-filing runs before
a registrar may strike a corporation appears anywhere; none of it was
sourceable in this pass. Nothing is claimed about northern tax treatment,
remote-area deductions or any territorial credit, none of which was sourced
either and none of which is a nil-return matter.
"""
import io, json, os

from build_f4_bc import NOT_NIL_1, NOT_NIL_2, a, SITE, FORM
from build_f4_qc import CSS           # the 2026-11-12 container fix
import build_f4_nb as _NB             # for its live-verified national targets

import jur_data as JD

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE_SLUG = 'yukon'
J = JD.BY_SLUG[PLACE_SLUG]
PLACE = J['name']
HUB = SITE + J['hub']
TODAY, ISO = 'December 23, 2026', '2026-12-23'
FEE = JD.fee(PLACE_SLUG)
FEE_TITLE = JD.fee_title(PLACE_SLUG)
OVERFLOW = JD.overflow(PLACE_SLUG)
PROV_RETURN = JD.prov_return(PLACE_SLUG)        # None: no separate return
PLACE_PARA = JD.trajectory(PLACE_SLUG, PLACE)

# Schema.org State is "a state or province of a country". A Canadian territory
# is neither, so the family's hardcoded State is derived from ptype here. The
# remaining two territories get it without a further edit.
AREA_TYPE = 'AdministrativeArea' if J['ptype'] == 'territory' else 'State'
assert AREA_TYPE == 'AdministrativeArea', J['ptype']
# The adjective for a territory, used in prose and in the meta field.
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

# Yukon is not an HST jurisdiction, so British Columbia's not-nil paragraph
# already names the right overflow price and nothing is substituted. Asserted
# rather than assumed, because the four HST jurisdictions do substitute here.
assert PLACE_SLUG not in JD.HST, PLACE_SLUG
assert OVERFLOW == '$350.00 plus applicable sales tax per year', OVERFLOW
assert OVERFLOW in NOT_NIL_2, 'the shared not-nil price is not Yukon\'s'
NOT_NIL_2_YT = NOT_NIL_2

QUAL = ('A true nil return carries no percentage late-filing penalty, because '
        'that penalty is a percentage of tax owing and the corporation owes '
        '$0.00. The unfiled year still stays open forever, invites a demand to '
        'file and an arbitrary assessment, blocks a clearance certificate and '
        'dissolution, and costs a non-resident-owned corporation $25.00 per '
        'day up to $2,500.00.')

ONE_RETURN = (
 'Yukon&rsquo;s share of a corporation&rsquo;s income tax is calculated on the '
 'federal T2 and collected with it, so a Yukon corporation has one return to '
 'file and one date to file it by. The two jurisdictions that do demand a '
 'second corporate income tax return are Quebec, with the CO-17, and Alberta, '
 'with the AT1. Both are provinces, and neither arrangement reaches here.')

# The subject these twelve share, stated once and referenced rather than
# re-typed: the territory is a code on the return, not a separate regime. It
# goes on ONE page only. Prince Edward Island's first build hit 0.84 because
# its shared note sat on two pages that also shared a second paragraph, and
# ONE_RETURN is already on all twelve here.
TERR_NOTE = (
 'Being in a territory rather than a province does not place the corporation '
 'under a different tax authority or a different form. The jurisdiction is '
 'recorded as a code on the T2 and the territorial tax is worked out on that '
 'same return, which is the arrangement eight of the ten provinces have as '
 'well. The line that divides the country runs between the two jurisdictions '
 'that administer their own corporate income tax and everywhere else that does '
 'not, and it does not follow the border between provinces and territories.')


def N(service):
    """The national link target for a service, from the derived map."""
    return NATIONAL[service]


SERVICES = [

 dict(
  slug='nil-t2-filing-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing',
  title='Nil T2 Filing in Yukon',
  keyword='nil t2 filing yukon',
  lead_h2='A Territory Is a Code on the Return',
  lead=['A Yukon corporation files the federal T2 for every tax year it was in '
        'existence, and being in a territory rather than a province changes '
        'nothing about which return that is. Yukon appears on the T2 as the '
        'jurisdiction the corporation reports from, and the territorial tax is '
        'then worked out on the same form the return already is. A year with '
        'nothing in it is reported as a nil year, and that return is '
        + FEE + '.',
        ONE_RETURN],
  extra=[('What Makes a Return Nil',
          ['A nil return reports no income and no expenses for the tax year. '
           'The corporation still exists, still holds a Business Number and '
           'still has a year end, so the return is still expected. Filing it '
           'is what keeps the corporation&rsquo;s record with the Canada '
           'Revenue Agency current.']),
         ('There Is No Northern Version of the T2',
          ['There is no separate form for a corporation reporting from north '
           'of sixty, no territorial counterpart to the T2 running alongside '
           'it, and no office other than the Canada Revenue Agency that the '
           'return is owed to. The schedules are the schedules, the deadline '
           'is the deadline, and the jurisdiction is one field among them.',
           'That is usually the thing worth saying first, because the question '
           'a Yukon owner arrives with is almost always whether something '
           'different applies up here, and on the corporate return nothing '
           'does.'])],
  excerpt='Nil T2 filing for a Yukon corporation that existed through the tax '
          'year and did nothing in it. ' + FEE + '.'),

 dict(
  slug='catch-up-nil-t2-filing-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='catch-up-nil-t2-filing',
  title='Catch-Up Nil T2 Filing in Yukon',
  keyword='catch-up nil t2 filing yukon',
  lead_h2='Back Years Do Not Sit in a Separate Queue',
  lead=['Where a Yukon corporation has several quiet years behind it, those '
        'years are prepared from the earliest forward and go in through the '
        'same channel a current year would. There is no territorial backlog '
        'desk and no separate route for late returns from the North: each one '
        'opens on the closing position of the year before it, so the sequence '
        'has to be built in order. Each year is its own return at ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Carries Forward Through the Run',
          ['Share capital as issued, retained earnings or accumulated deficit, '
           'and any shareholder loan running either way all pass into the next '
           'return as its opening figures. On a corporation that did nothing '
           'those figures are few, which makes a gap or an out-of-order filing '
           'easier to spot rather than harder.']),
         ('Three Quiet Years Are Three Returns',
          ['There is no combined return for a run of empty years and no '
           'discount for filing them together. Four years is four T2s, four '
           'T183CORP signatures and four times the fee.',
           'What filing them in one go does save is the back and forth. The '
           'year ends are confirmed once and the whole run is prepared from '
           'the same set of facts.'])],
  excerpt='Several unfiled nil years for a Yukon corporation, filed oldest '
          'first. ' + FEE + ' for each year.'),

 dict(
  slug='dormant-corporation-filing-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='dormant-corporation-filing',
  title='Dormant Corporation Filing in Yukon',
  keyword='dormant corporation filing yukon',
  lead_h2='A Quiet Corporation Still Has a Jurisdiction',
  lead=['A dormant Yukon corporation keeps reporting from Yukon for as long as '
        'it exists. Stopping trading does not suspend the obligation, move it '
        'anywhere, or take the jurisdiction code off the return; it only '
        'changes the figures that code sits beside. Each dormant year is '
        'reported separately at ' + FEE + '.',
        TERR_NOTE, ONE_RETURN],
  extra=[('Nothing Registers Dormancy in Advance',
          ['There is no form that places a corporation into a dormant state '
           'and suspends its returns until it trades again. Dormancy is only '
           'ever established in hindsight, by a return that reports a year '
           'with nothing in it.']),
         ('A Dormant Company Is Still in the Territorial Count',
          ['The 2,430 figure above counts corporations the Canada Revenue '
           'Agency records as inactive alongside the trading ones, so being '
           'dormant does not take a company out of it.',
           'What takes a company out is dissolution, amalgamation or a '
           'continuance into another jurisdiction, and each of those needs the '
           'dormant years filed first.'])],
  excerpt='Dormant corporation T2 filing in Yukon, for a company that existed '
          'and did nothing. ' + FEE + '.'),

 dict(
  slug='final-t2-before-dissolution-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='final-t2-before-dissolution',
  title='Final T2 Before Dissolution in Yukon',
  keyword='final t2 before dissolution yukon',
  lead_h2='The Last Return Goes to the Same Place as the First',
  lead=['Closing a Yukon corporation means reporting the final tax year, '
        'reporting every year still open behind it, and requesting a clearance '
        'certificate before anything is distributed. All of that runs through '
        'the Canada Revenue Agency on the federal return, the same as the '
        'first year the corporation ever filed. Each nil year, the final one '
        'included, is ' + FEE + '.',
        ONE_RETURN],
  extra=[('Why the Certificate Matters Even at Nil',
          ['Distributing a corporation&rsquo;s property before a clearance '
           'certificate has issued can leave whoever distributed it personally '
           'answerable for tax the corporation turns out to owe. On a company '
           'that earned nothing the amount at risk is usually nothing, and the '
           'protection costs only the filing it already owed.']),
         ('Dissolving With the Registry Is a Separate Step',
          ['Ending the corporation with the territorial registry and settling '
           'its tax account are two different things done with two different '
           'bodies. Neither one performs the other, and the tax side is what '
           'these pages cover.',
           'A corporation with three open years and a dissolution in mind is '
           'therefore four returns away from the clearance request, with the '
           'registry step still to come after it.'])],
  excerpt='The final T2 for a Yukon corporation being wound up, plus any nil '
          'years still open behind it. ' + FEE + '.'),

 dict(
  slug='t2-short-filing-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='t2-short-filing',
  title='T2 Short Return Filing in Yukon',
  keyword='t2 short return yukon',
  lead_h2='A Shorter Form, the Same Jurisdiction Field',
  lead=['The T2 Short is two pages where the full return is eight, and a Yukon '
        'corporation with a quiet year and simple affairs will often qualify '
        'for it. It is a shorter version of the same federal return, with the '
        'same jurisdiction field and the same six-month deadline. What it '
        'shortens is the form, not the obligation, and the year is still '
        'filed at ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Decides Whether It Fits',
          ['The corporation&rsquo;s circumstances for that tax year, not a '
           'preference. Whether it was resident in Canada throughout, whether '
           'it had a permanent establishment in more than one jurisdiction, '
           'and whether any amount was claimed that the short form has no line '
           'for are each tested year by year.']),
         ('A Second Jurisdiction Is the Common Disqualifier Here',
          ['A permanent establishment in more than one jurisdiction takes a '
           'corporation off the short form, and that is worth checking '
           'carefully for a company run from Yukon with work or premises in '
           'British Columbia or Alberta. Where it applies, income is allocated '
           'between jurisdictions on the full return.',
           'The fee does not move with the form. A short year and a full year '
           'are both ' + FEE + '.'])],
  excerpt='T2 Short return filing for a Yukon corporation whose quiet year '
          'qualifies for the two-page form. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-cost-in-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-cost',
  title='Nil T2 Filing Cost in Yukon',
  keyword='nil t2 filing cost yukon',
  cost_h2='What Is Inside the Fee and What Sits Outside It',
  lead_h2='The Fee Is the Same North of Sixty',
  lead=['Nil T2 filing for a Yukon corporation is ' + FEE + '. The figure does '
        'not move with where the corporation reports from, how old the year '
        'is, or how many years are being caught up at once. There is no remote '
        'or northern loading on it and no territorial variant of it. A year in '
        'which the corporation earned anything at all is not nil and goes to '
        'gondaliyacpa.ca at ' + OVERFLOW + '.',
        ONE_RETURN],
  extra=[('What the Fee Covers',
          ['Preparation of the T2 with its GIFI schedules, Schedule 50 where '
           'it applies and Schedule 24 where the year is a first return, CPA '
           'review before anything is sent, the T183CORP for electronic '
           'signature, and transmission as a registered EFILE electronic '
           'filer. One tax year, one fee.']),
         ('Sales Tax on the Fee Is Not the Corporation&rsquo;s Tax',
          ['The applicable sales tax added to this fee is tax on our work, and '
           'it has nothing to do with what the corporation does or does not '
           'owe on its own return. A nil year still owes $0.00 of corporate '
           'income tax whatever the fee for preparing it comes to.',
           'A nil corporate income tax year is also not the same as a nil '
           'GST/HST or payroll year. Those are separate accounts with their '
           'own returns, and they are listed below as filings this does not '
           'cover.'])],
  excerpt='What nil T2 filing costs for a Yukon corporation: ' + FEE
          + ', one fee per tax year.'),

 dict(
  slug='unfiled-corporate-tax-returns-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='unfiled-corporate-tax-returns',
  title='Unfiled Corporate Tax Returns in Yukon',
  keyword='unfiled corporate tax returns yukon',
  lead_h2='An Open Year Does Not Age Out of Reach',
  lead=['An unfiled year for a Yukon corporation stays open indefinitely. '
        'Distance from a tax services office does not shorten it, and neither '
        'does the corporation having gone quiet in the years since. The year '
        'is closed by filing it, which for a nil year is ' + FEE + '.',
        ONE_RETURN, QUAL],
  extra=[('What an Open Year Actually Blocks',
          ['A clearance certificate will not issue over it, so the corporation '
           'cannot be wound up cleanly. It also leaves the Canada Revenue '
           'Agency free to demand the return and to assess the corporation on '
           'its own figures, which are not obliged to be the nil the '
           'corporation would have reported.']),
         ('Filing Late Is Still Filing',
          ['A return filed years after its due date is still the return, and '
           'filing it is what ends the exposure above. There is no point at '
           'which an unfiled nil year becomes not worth filing.',
           'The run is prepared oldest first for the same reason any sequence '
           'is, because each year opens on the one before it.'])],
  excerpt='Unfiled nil corporate tax returns for a Yukon corporation, however '
          'many years back they run. ' + FEE + ' per year.'),

 dict(
  slug='no-activity-corporation-tax-return-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='no-activity-corporation-tax-return',
  title='No Activity Corporation Tax Return in Yukon',
  keyword='no activity corporation tax return yukon',
  lead_h2='Where No Activity Stops Being Accurate',
  lead=['A no-activity return for a Yukon corporation reports a tax year in '
        'which nothing came in and nothing went out. The description has to be '
        'true of the whole year, and it is worth testing before the return is '
        'prepared, because a single receipt somewhere in twelve months is '
        'enough to make it false. A year that really was empty is ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Quietly Counts as Activity',
          ['Interest credited on the corporation&rsquo;s bank account, a '
           'refund of a fee, one invoice raised late in the year, or a '
           'disposition of an asset are each activity, however small the '
           'amount. So is a sale with no profit on it: the test is whether '
           'anything happened, not whether anything was made.']),
         ('A Loss Year Is Not a Nil Year',
          ['A corporation that spent money and earned none had activity and '
           'reports a loss, not a nil. That matters beyond the label, because '
           'a non-capital loss can be carried forward against later income, '
           'and it is only available if the year it arose in was filed as the '
           'loss year it was.',
           'Filing such a year as nil gives the figure up. That is the usual '
           'cost of calling a year empty when it was merely unprofitable.'])],
  excerpt='The no-activity corporation tax return for a Yukon corporation with '
          'an empty tax year. ' + FEE + '.'),

 dict(
  slug='numbered-corporation-nil-filing-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='numbered-corporation-nil-filing',
  title='Numbered Corporation Nil Filing in Yukon',
  keyword='numbered corporation nil filing yukon',
  lead_h2='A Number Is Not a Lighter Kind of Registration',
  lead=['A numbered Yukon corporation files exactly what a named one files. '
        'Never having chosen a trading name is a decision about the register, '
        'not about the tax return, and the Business Number the Canada Revenue '
        'Agency knows the corporation by is unaffected either way. A quiet '
        'year is ' + FEE + '.',
        ONE_RETURN],
  extra=[('Why So Many Quiet Corporations Are Numbered',
          ['A corporation set up to hold something, to be ready for work that '
           'did not arrive, or to sit between a shareholder and an asset often '
           'never needed a name. That is why numbered companies turn up so '
           'often among the ones with nothing to report, and it says nothing '
           'about what they owe.']),
         ('Naming It Later Changes Nothing Behind It',
          ['Adopting a name afterwards does not restart the corporation, reset '
           'its year ends or close the years before it. The filing history '
           'stays attached to the same corporation under its new name.',
           'Any quiet years from the numbered period are therefore still owed, '
           'and they are filed as they stood.'])],
  excerpt='Nil T2 filing for a numbered Yukon corporation with a quiet tax '
          'year. ' + FEE + '.'),

 dict(
  slug='inactive-holding-corporation-t2-filing-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='inactive-holding-corporation-t2-filing',
  title='Inactive Holding Corporation T2 Filing in Yukon',
  keyword='inactive holding corporation t2 filing yukon',
  lead_h2='Holding Something Is Not Doing Nothing',
  lead=['A Yukon holding corporation is almost never a nil filer. Holding '
        'shares, real property, a mortgage or an investment portfolio produces '
        'dividends, interest, rent or a gain on disposition, and each of those '
        'is income the return has to report. A corporation with any of them is '
        'not nil, and its return goes to our sister office at gondaliyacpa.ca '
        'at ' + OVERFLOW + '.',
        'There is a narrow case that is genuinely nil: a holding corporation '
        'incorporated for a purchase that never completed, holding nothing at '
        'all through the whole tax year. That year is ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Makes a Holding Year Not Nil',
          ['A dividend received, interest credited, rent collected, or an '
           'asset sold at any gain all put figures on the return. So does a '
           'capital loss on a disposition, which is still something to report. '
           'Holding an asset that paid nothing and was not sold is the only '
           'quiet version.']),
         ('Rental and Investment Corporations Are the Same Answer',
          ['A corporation holding a rental property has rental income even in '
           'a year when the property sat empty for part of it, and a '
           'corporation holding a portfolio has investment income. Neither is '
           'a nil filer, and both are priced at ' + OVERFLOW + '.',
           'We tell you which side of that line a year falls on before you '
           'pay, and refund in full if we find it afterwards.'])],
  excerpt='T2 filing for an inactive Yukon holding corporation. One with any '
          'income is not nil and is priced at ' + OVERFLOW + '.'),

 dict(
  slug='nil-t2-filing-deadline-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-deadline',
  title='Nil T2 Filing Deadline in Yukon',
  keyword='nil t2 filing deadline yukon',
  lead_h2='Six Months, Set Federally, Everywhere Alike',
  lead=['A Yukon corporation&rsquo;s T2 is due within six months of its fiscal '
        'year end, and that date comes from the Income Tax Act rather than '
        'from anything territorial. It is the same six months a corporation in '
        'Ontario gets and the same six months a corporation in Nunavut gets. '
        'A nil year is filed on that date at ' + FEE + '.',
        ONE_RETURN],
  extra=[('The Deadline Belongs to the Year End, Not the Calendar',
          ['Each corporation has its own fiscal year end, set when it was '
           'incorporated or changed since, so there is no single national due '
           'date for the T2. A corporation with a June 30 year end is due by '
           'December 31, and one with a December 31 year end is due by June '
           '30.']),
         ('A Missed Date Does Not Move the Next One',
          ['Filing one year late does not shift the following year&rsquo;s '
           'deadline. The years keep coming on their own schedule whether or '
           'not the one before was filed, which is how a single missed year '
           'quietly becomes a run of them.',
           'Each of those years is a separate return at ' + FEE + '.'])],
  excerpt='When a Yukon corporation&rsquo;s nil T2 is due: within six months '
          'of its fiscal year end. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-for-non-resident-owned-corporations-yukon',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-for-non-resident-owned-corporations',
  title='Nil T2 Filing for Non-Resident Owned Corporations in Yukon',
  keyword='nil t2 filing non-resident owned corporation yukon',
  lead_h2='Ownership From Outside, Reporting From Inside',
  lead=['A Yukon corporation owned from outside Canada is a Yukon filer. Where '
        'the shareholders live changes who has to be identified on the return, '
        'not which return is owed or where it goes. A quiet year is '
        + FEE + '.',
        ONE_RETURN],
  extra=[('What Non-Resident Ownership Adds',
          ['Schedule 50 identifies shareholders holding ten per cent or more, '
           'and a corporation with a non-resident shareholder may also owe '
           'information returns the nil T2 does not include. We tell you which '
           'of those apply before the return is sent.']),
         ('The Penalty Is Not Nil Here',
          [QUAL,
           'That $25.00 per day is the reason a quiet year matters more for a '
           'non-resident-owned corporation than for any other kind. The return '
           'reports nothing and the failure to file it still costs.'])],
  excerpt='Nil T2 filing for a Yukon corporation owned by non-residents of '
          'Canada. ' + FEE + '.'),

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
# Hard rule 8's converse goes on every one of the twelve, the holding page
# included: plan line 1212 requires it stated rather than left out, and the
# holding page's own point is about income, not about which return is owed.
# Checked here as well as on the built HTML.
for s in SERVICES:
    assert any(ONE_RETURN in p for p in s['lead']), s['slug']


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
    b.append('<p>' + NOT_NIL_2_YT + '</p>')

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
       "areaServed": {"@type": AREA_TYPE, "name": PLACE},
       "provider": {"@id": SITE + "/#accountingservice"},
       "offers": {"@type": "Offer", "name": s['title'], "price": "300.00",
                  "priceCurrency": "CAD",
                  "description": FEE, "url": FORM,
                  "areaServed": {"@type": AREA_TYPE, "name": PLACE}}},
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
     # The field name is cnf_provincial_return_name family-wide; the VALUE
     # reads for a territory. Renaming the key would orphan the 120 pages
     # already live, so the key stays and the wording moves.
     'cnf_provincial_return_name':
        'None. Yukon territorial corporate income tax is assessed on the '
        'federal T2 return.',
     # Yukon is not an HST jurisdiction. No rate was sourced in this pass, so
     # no tax-inclusive total is computed and these two fields stay empty
     # rather than carrying an arithmetic nobody checked. Same open item as the
     # ten jurisdictions before it.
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
    """Re-assert Yukon's claims against the CRA table before anything is built.

    Three stored paragraphs in three jurisdictions have now needed correcting
    or completing before use, so this runs first rather than last.
    """
    J_ALL = JD._CRA['jurisdictions']
    yt = J_ALL[PLACE_SLUG]
    c = yt['counts']
    assert c == [2270, 2330, 2390, 2430, 2460, 2430], c

    # "2,430 ... for the 2023 tax year, up from 2,270 in 2018."
    assert c[0] == 2270 and c[-1] == 2430, c
    assert c[-1] > c[0], c

    # The three territories, taken from jur_data's ptype rather than guessed
    # from the slug. BY_SLUG covers only the jurisdictions built from it;
    # Ontario, British Columbia and Alberta predate it and have their own
    # builders, so they are named here and asserted to be exactly the
    # difference.
    EARLIER = {'ontario', 'british-columbia', 'alberta'}
    assert set(J_ALL) - set(JD.BY_SLUG) == EARLIER, \
        sorted(set(J_ALL) - set(JD.BY_SLUG))
    terr = {k for k in J_ALL
            if k not in EARLIER and JD.BY_SLUG[k]['ptype'] == 'territory'}
    assert terr == {'yukon', 'northwest-territories', 'nunavut'}, sorted(terr)
    assert PLACE_SLUG in terr, 'Yukon must be in the territory set'
    assert J['ptype'] == 'territory', J['ptype']

    nt = J_ALL['northwest-territories']['counts']
    nu = J_ALL['nunavut']['counts']

    # "the largest corporate population of the three territories".
    assert c[-1] > nt[-1] and c[-1] > nu[-1], (c[-1], nt[-1], nu[-1])
    assert max((J_ALL[k]['counts'][-1], k) for k in terr)[1] == PLACE_SLUG

    # "more than the Northwest Territories and Nunavut combined."
    assert c[-1] > nt[-1] + nu[-1], (c[-1], nt[-1] + nu[-1])
    assert (nt[-1], nu[-1], nt[-1] + nu[-1]) == (1590, 630, 2220)

    # "the only one of the three that has MORE corporations than it had six
    # years earlier." This survives only because it says "more". Nunavut is
    # FLAT at 630, not lower, so "the only one that did not shrink" would have
    # been false. Both halves are pinned so a later rewrite cannot quietly
    # strengthen it.
    assert c[-1] > c[0], c
    assert not (nt[-1] > nt[0]), nt
    assert not (nu[-1] > nu[0]), nu
    assert nu[-1] == nu[0], ('Nunavut is flat, not falling; do not write '
                             '"the only one that did not shrink"', nu)
    assert nt[-1] < nt[0], nt

    # The sentence added to the stored paragraph: "edged down from 2,460 in
    # 2022 ... somewhere between twenty-one and thirty-nine corporations."
    # Both figures are rounded to the nearest ten, so the true fall is
    # (2460-5)-(2430+4) .. (2460+4)-(2430-5) = 21 .. 39, not the flat 30.
    assert yt['peak_year'] == 2022, yt['peak_year']
    assert c[-2] == 2460 and max(c) == c[-2], c
    assert c[-2] - c[-1] == 30, c
    notes = ' '.join(JD._CRA['notes']).lower()
    assert 'rounded to the nearest ten' in notes, JD._CRA['notes']
    lo = (c[-2] - 5) - (c[-1] + 4)
    hi = (c[-2] + 4) - (c[-1] - 5)
    assert (lo, hi) == (21, 39), (lo, hi)
    assert '2,460' in PLACE_PARA and 'twenty-one' in PLACE_PARA
    assert 'thirty-nine' in PLACE_PARA

    # Selection rule: next by corporate population after Prince Edward Island,
    # with only the other two territories below it.
    assert J_ALL['prince-edward-island']['counts'][-1] == 9220
    assert J_ALL['prince-edward-island']['counts'][-1] > c[-1]
    below = {k for k, v in J_ALL.items() if v['counts'][-1] < c[-1]}
    assert below == {'northwest-territories', 'nunavut'}, sorted(below)

    # No separate territorial corporate income tax return, and the two that do
    # run their own are both PROVINCES, which is the angle's load-bearing fact.
    assert PROV_RETURN is None, PROV_RETURN
    assert sorted(JD.OWN_CORPORATE_TAX) == ['alberta', 'quebec'], \
        sorted(JD.OWN_CORPORATE_TAX)
    for k in JD.OWN_CORPORATE_TAX:
        ptype = 'province' if k in EARLIER else JD.BY_SLUG[k]['ptype']
        assert ptype == 'province', (k, ptype)

    # NOT an HST jurisdiction, which is why these pages name applicable sales
    # tax and never HST.
    assert PLACE_SLUG not in JD.HST, PLACE_SLUG
    assert 'HST' not in FEE and 'HST' not in OVERFLOW, (FEE, OVERFLOW)

    # The place-data row label has to read "territorial" here.
    rows = JD.place_rows(PLACE_SLUG, PLACE)
    assert any('territorial corporate income tax return' in r[0] for r in rows), rows
    assert not any('provincial' in r[0] for r in rows), rows

    for n in ('2,430', '2,270', '2,460'):
        assert n in PLACE_PARA, n


if __name__ == '__main__':
    # Built complete: all twelve of line 304's services in one pass, making
    # Yukon the eleventh jurisdiction at 12 of 12.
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
        assert 'one return to file and one date to file it by' in c, (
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
        io.open(os.path.join(HERE, s['slug'] + '.html'), 'w',
                encoding='utf-8').write(c)
        print('%-72s %6d bytes   excerpt %d' % (s['slug'], len(c.encode()),
                                                len(s['excerpt'])))

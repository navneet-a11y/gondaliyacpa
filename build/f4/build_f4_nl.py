# -*- coding: utf-8 -*-
"""Family 4 service x place pages for Newfoundland and Labrador: all twelve.

Ninth jurisdiction in the family, selected by its own rule: next by corporate
population after New Brunswick's 34,960, at 17,800 assessed returns for 2023.
Prince Edward Island's 9,220 is next after it.

Design, CSS, section order, schema shape and the not-nil wording are imported
from build_f4_bc and build_f4_qc rather than copied, so the provinces cannot
drift apart.

TWO CLAIMS IN THE STORED PARAGRAPH WERE FALSE AND WERE CORRECTED BEFORE A WORD
OF THIS WAS WRITTEN.

jur_data.PLACE_PARA has carried a hand-written paragraph for this province
since the trajectory paragraphs were drafted. It read:

    "This is the only province in the country whose corporate population fell
     in every year of the series, and the only one whose high point is 2018
     rather than 2022 or 2023."

Checked against docs/seo/cra-t2-jurisdiction-counts.json, the first clause
survives only on the province/territory distinction and the second is simply
wrong: the Northwest Territories, [1770, 1730, 1710, 1690, 1670, 1590], also
falls in every year and also peaks in 2018. "The only one" is false. Leaning on
"province" to carry a claim a reader would check against the territory pages is
not a defence either, so the paragraph was rewritten to name the Northwest
Territories outright. A first draft of the replacement then said "a fifteenth
of the size"; 17,800 over 1,590 is 11.19, so it reads "an eleventh". Both fixes
are in jur_data.py, not local to this file, because the paragraph is shared.

That is the second time a pre-written comparative claim has failed this check
(build_f4_sk's docstring records the first), which is the argument for
_recheck_place_claims() rather than against it.

THE ANGLE: THE RECORD FOLLOWS THE CORPORATION, NOT THE ADDRESS.

British Columbia was written about the opening end of corporate life,
Saskatchewan about the closing end, Manitoba about the flattened middle, Nova
Scotia about the register itself and New Brunswick about reading a record year
by year. None of those is available here, and "dissolutions completing" is
Saskatchewan's.

What is specific to this province is the methodology note under the table it is
counted in: jurisdiction is determined by the code entered on line 750 of the
return, and the counts include corporations the Agency records as inactive. So
the only provincial count in Canada that fell in every year of the series is a
count of RETURNS BY CODE, not of companies alive. A corporation that stopped
trading is still in the 17,800. One that continued into another province is not,
and it did not close. The fall therefore mixes dissolutions with departures, and
these pages are written about what that means for a filer: moving does not end
the obligation, and the years behind the move are still owed under whichever
code applied when each of them ended.

That gives the twelve a subject nothing live holds, and it is the honest reading
of the number rather than the dramatic one.

NEWFOUNDLAND AND LABRADOR HAS NO SEPARATE PROVINCIAL RETURN. Only Quebec and
Alberta administer their own corporate income tax. Plan line 1212 requires this
to be stated rather than left out, and ONE_RETURN below is worded differently
from Saskatchewan's, Manitoba's, Nova Scotia's and New Brunswick's on purpose:
the fact is shared and mandatory, the sentence does not have to be, and 6(k)
measures sentences.

PRICE. This is an HST province, the third in the family after Nova Scotia and
New Brunswick, so the pages read "$300.00 plus HST per tax year" and the build
asserts that string while refusing both "including HST" and "applicable sales
tax". No rate and no tax-inclusive total appears: the rate was not sourced, so
cnf_price_incl_hst stays empty as on the eight jurisdictions before it, and that
schema gap stays open with Sharad Gondaliya.

NO INVENTED FIGURES. Nothing about the provincial registry's annual return fee,
its due date, its statutory authority, the cost or mechanics of a continuance,
or how long non-filing runs before a registrar may dissolve a corporation
appears anywhere. None of it was sourceable in this pass. The pages say the
annual return exists, is a registry filing rather than a tax return, carries no
tax and is not covered by the fee, each of which is true by the nature of a
registry filing and none of which is a figure.
"""
import io, json, os

from build_f4_bc import NOT_NIL_1, NOT_NIL_2, a, SITE, FORM
from build_f4_qc import CSS           # the 2026-11-12 container fix

import jur_data as JD

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE_SLUG = 'newfoundland-and-labrador'
J = JD.BY_SLUG[PLACE_SLUG]
PLACE = J['name']
HUB = SITE + J['hub']
TODAY, ISO = 'December 21, 2026', '2026-12-21'
FEE = JD.fee(PLACE_SLUG)
FEE_TITLE = JD.fee_title(PLACE_SLUG)
OVERFLOW = JD.overflow(PLACE_SLUG)
PROV_RETURN = JD.prov_return(PLACE_SLUG)        # None: no separate return
PLACE_PARA = JD.trajectory(PLACE_SLUG, PLACE)

# British Columbia's not-nil paragraph names the sales-tax overflow price, which
# is the wrong tax here. Rewritten from the shared string, not retyped.
NOT_NIL_2_NL = NOT_NIL_2.replace(
    '$350.00 plus applicable sales tax per year', OVERFLOW)
assert NOT_NIL_2_NL != NOT_NIL_2, 'overflow price substitution did not apply'
assert 'applicable sales tax' not in NOT_NIL_2_NL
assert '$350.00 plus HST per year' in NOT_NIL_2_NL

QUAL = ('A true nil return carries no percentage late-filing penalty, because '
        'that penalty is a percentage of tax owing and the corporation owes '
        '$0.00. The unfiled year still stays open forever, invites a demand to '
        'file and an arbitrary assessment, blocks a clearance certificate and '
        'dissolution, and costs a non-resident-owned corporation $25.00 per '
        'day up to $2,500.00.')

ONE_RETURN = (
 'Provincial corporate income tax here is assessed on the federal T2 itself, '
 'not on a return of its own, so the one filing answers both levels and there '
 'is no provincial tax return to go looking for. The exceptions in Canada are '
 'Quebec, with the CO-17, and Alberta, with the AT1.')

# The subject these twelve share, stated once and referenced rather than
# re-typed: the code on the return is what the count follows.
CODE_NOTE = (
 'The jurisdiction a corporation is counted under is the code entered on its '
 'return, which is why a corporation that moved can leave one province&rsquo;s '
 'figures without having closed anything. The obligation does not move with '
 'it: every tax year that ended before the move is still owed, and is still '
 'filed under the code that applied when that year ended.')

# The twelve cnf_service terms, verbatim from plan line 304.
SERVICE_SLUGS = (
 'nil-t2-filing', 'catch-up-nil-t2-filing', 'dormant-corporation-filing',
 'final-t2-before-dissolution', 't2-short-filing', 'nil-t2-filing-cost',
 'unfiled-corporate-tax-returns', 'no-activity-corporation-tax-return',
 'numbered-corporation-nil-filing', 'inactive-holding-corporation-t2-filing',
 'nil-t2-filing-deadline', 'nil-t2-filing-for-non-resident-owned-corporations')

# NATIONAL LINK TARGETS ARE THE FAMILY'S, NOT GUESSED FROM THE SERVICE SLUG.
# Seven of these were first written by pattern (/unfiled-corporate-tax-returns/
# for the unfiled page, and so on). Five of those URLs do not exist and
# check_links.py caught them AFTER the pages were already live; the other two
# resolved but used wording the other eight jurisdictions do not. They are now
# copied from build_f4_nb's live-verified set. The lesson is that a target that
# merely looks like the obvious one is not a target that was checked.
SERVICES = [

 dict(
  slug='nil-t2-filing-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing',
  title='Nil T2 Filing in Newfoundland and Labrador',
  keyword='nil t2 filing newfoundland and labrador',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='Counted While Quiet, and Filing While Counted',
  lead=['The 17,800 figure above includes corporations the Canada Revenue '
        'Agency records as inactive, which is the useful thing about it: a '
        'company that stopped trading is still in the count, because stopping '
        'is not leaving. For as long as it is there it has a fiscal year end '
        'every twelve months and a T2 due six months after each one. A year '
        'with nothing in it is reported as a nil year, not skipped. We prepare '
        'it, a CPA reviews it, and we transmit it electronically for '
        + FEE + '.',
        ONE_RETURN],
  extra=[('What Makes a Return Nil',
          ['A nil return reports no income and no expenses for the tax year. '
           'The corporation still exists, still holds a Business Number and '
           'still has a year end, so the return is still expected. Filing it '
           'is what keeps the corporation&rsquo;s record with the Canada '
           'Revenue Agency current.']),
         ('Being Inactive Is Not a Status You File For',
          ['There is no form that puts a corporation into a dormant state and '
           'suspends its returns until it wakes up. Inactivity is simply what '
           'the figures on a return show for a given year, which is why the '
           'return still has to be filed to show them.',
           'That is the whole of the difference between a quiet corporation '
           'that is current and a quiet corporation that is in trouble: both '
           'did nothing, and one of them filed.'])],
  excerpt='Nil T2 filing for a Newfoundland and Labrador corporation that '
          'existed through the tax year and did nothing in it. ' + FEE + '.'),

 dict(
  slug='catch-up-nil-t2-filing-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='catch-up-nil-t2-filing',
  title='Catch-Up Nil T2 Filing in Newfoundland and Labrador',
  keyword='catch-up nil t2 filing newfoundland and labrador',
  national=('/catch-up-nil-t2-filing/', 'catch-up nil T2 filing'),
  lead_h2='Each Year Filed Under the Facts That Applied to It',
  lead=['A run of unfiled years is prepared from the earliest forward, and '
        'each one is filed on the facts as they stood when that year ended '
        'rather than as they stand now. The year end in force then, the '
        'jurisdiction code in force then, the share register as it was then: '
        'all of it belongs to that return. Each year is its own return at '
        + FEE + '.',
        ONE_RETURN],
  extra=[('Why the Earliest Year Goes First',
          ['Each corporate return opens on the closing position of the one '
           'before it. Share capital as issued, retained earnings brought '
           'forward and any shareholder loan balance all pass into the '
           'following return as its opening figures, so a sequence prepared '
           'out of order produces a set that does not tie together.']),
         ('A Move Part-Way Through the Run',
          ['Where the corporation continued into another province somewhere in '
           'the middle of the unfiled years, the run does not split into two '
           'problems. The earlier years are still filed, under the code that '
           'applied when each of them ended, and the Agency holds them on the '
           'same Business Number as the later ones.',
           'What changes is which province&rsquo;s tax those earlier returns '
           'settle, not whether they are owed.'])],
  excerpt='Several unfiled nil years for a Newfoundland and Labrador '
          'corporation, filed oldest first. ' + FEE + ' for each year.'),

 dict(
  slug='dormant-corporation-filing-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='dormant-corporation-filing',
  title='Dormant Corporation Filing in Newfoundland and Labrador',
  keyword='dormant corporation filing newfoundland and labrador',
  national=('/dormant-corporation-filing/', 'dormant corporation filing'),
  lead_h2='Dormant Describes the Year, Not the Company',
  lead=['Dormancy is not a condition a corporation enters and then holds. It '
        'is a description of what one particular tax year contained, which is '
        'why it is established again for each year rather than once. A '
        'corporation dormant for six years has six dormant years to report, '
        'each at ' + FEE + ', and the sixth is no more automatic than the '
        'first.',
        ONE_RETURN],
  extra=[('What the Agency Sees of a Dormant Year',
          ['A filed nil year tells the Agency the corporation existed, had a '
           'year end on a particular date, and had no income and no expenses '
           'inside it. An unfiled dormant year tells it nothing at all, and an '
           'absence of information is what a demand to file is a response to.']),
         ('Dormant and Still in the Count',
          ['A dormant corporation stays in the provincial figure quoted above, '
           'because that figure counts returns from corporations the Agency '
           'records as inactive alongside the rest. Nothing about being quiet '
           'removes a company from it.',
           'Coming out of the figure takes dissolution, amalgamation or a '
           'continuance elsewhere, and each of those starts with the dormant '
           'years being filed.'])],
  excerpt='Dormant corporation T2 filing in Newfoundland and Labrador, for a '
          'company that existed and did nothing. ' + FEE + '.'),

 dict(
  slug='final-t2-before-dissolution-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='final-t2-before-dissolution',
  title='Final T2 Before Dissolution in Newfoundland and Labrador',
  keyword='final t2 before dissolution newfoundland and labrador',
  national=('/final-t2-before-dissolution/', 'final T2 before dissolution'),
  lead_h2='Three Ways Out, and All of Them Run Through the Returns',
  lead=['A corporation leaves the provincial count in one of three ways. It is '
        'dissolved, it is amalgamated into another corporation, or it is '
        'continued into another jurisdiction. The first two end its tax years '
        'and the third does not, but none of them is available over a run of '
        'unfiled returns, because each needs the corporation&rsquo;s record to '
        'be answerable first. The final return is ' + FEE + ' where the year '
        'it covers was nil.',
        ONE_RETURN],
  extra=[('Which of the Three Ends the Filing',
          ['Dissolution ends it: there is a final tax year, a final return, '
           'and nothing after. Amalgamation ends the predecessor&rsquo;s tax '
           'years at the amalgamation date, with the continuing corporation '
           'carrying on from there. A continuance ends neither &mdash; the '
           'same corporation goes on filing, under a different code.']),
         ('The Clearance Certificate Is the Reason to Be Early',
          ['Distributing what is left of a corporation before a clearance '
           'certificate has issued can leave whoever distributed it personally '
           'answerable for tax the corporation turns out to owe. The '
           'certificate will not issue while a year is outstanding.',
           'On a nil company the amount at stake is usually nothing, and the '
           'delay is the cost: the years have to go in, oldest first, before '
           'the request can be made at all.'])],
  excerpt='The final T2 for a Newfoundland and Labrador corporation being '
          'wound up, plus any nil years still open behind it. ' + FEE + '.'),

 dict(
  slug='t2-short-filing-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='t2-short-filing',
  title='T2 Short Return Filing in Newfoundland and Labrador',
  keyword='t2 short return newfoundland and labrador',
  national=('/t2-short-filing/', 'T2 Short filing'),
  lead_h2='A Shorter Form, and Exactly the Same Count of Them',
  lead=['The T2 Short is two pages where the full return is eight, and a '
        'Newfoundland and Labrador corporation with a quiet year and simple '
        'affairs will often qualify for it. What it shortens is the form. It '
        'does not shorten the run: a corporation with five open years files '
        'five returns on it, one for each, at ' + FEE + ' each.',
        ONE_RETURN],
  extra=[('What Decides Whether the Short Return Fits',
          ['It is the corporation&rsquo;s circumstances for that tax year, not '
           'a preference. Whether it was resident in Canada throughout, '
           'whether it had a permanent establishment in more than one '
           'jurisdiction, whether any amount was claimed that the short form '
           'has no line for: each of those is tested year by year.']),
         ('A Move Can Decide It For You',
          ['A corporation with a permanent establishment in more than one '
           'jurisdiction during a tax year does not use the short return for '
           'that year, which is a thing that happens to a corporation in the '
           'middle of moving.',
           'So in a run that straddles a continuance, some years can sit on the '
           'short form and the year of the move often cannot. The fee is the '
           'same either way.'])],
  excerpt='T2 Short return filing for a Newfoundland and Labrador corporation '
          'whose quiet year qualifies for the two-page form. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-cost-in-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-cost',
  title='Nil T2 Filing Cost in Newfoundland and Labrador',
  keyword='nil t2 filing cost newfoundland and labrador',
  national=('/pricing/nil-t2-filing-cost/', 'nil T2 filing cost'),
  # Without this, build() derives "Nil T2 Filing Cost Cost in ...". Every other
  # jurisdiction sets it on this page; this file did not until the built HTML
  # was read. Worded away from the "What You Pay in X" the other six use.
  cost_h2='What a Year Costs, Wherever It Was Filed From',
  lead_h2='One Price Per Year, Whatever the Year Looked Like',
  lead=['Nil T2 filing for a Newfoundland and Labrador corporation is ' + FEE +
        '. The figure does not move with the age of the year, with how many '
        'years are being caught up at once, or with which province the '
        'corporation was filing from when the year ended. A year in which the '
        'corporation earned anything at all is not nil, and goes to '
        'gondaliyacpa.ca at ' + OVERFLOW + '.',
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
           'Nor is a year that was not nil, a clearance certificate request, or '
           'any reporting a corporation may owe for property held outside '
           'Canada.'])],
  excerpt='What nil T2 filing costs for a Newfoundland and Labrador '
          'corporation: ' + FEE + ', with no surcharge for older years.'),

 dict(
  slug='unfiled-corporate-tax-returns-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='unfiled-corporate-tax-returns',
  title='Unfiled Corporate Tax Returns in Newfoundland and Labrador',
  keyword='unfiled corporate tax returns newfoundland and labrador',
  national=('/catch-up-nil-t2-filing/', 'catch-up nil T2 filing'),
  lead_h2='Leaving the Province Does Not Close the Years',
  lead=['The most common version of this on the Rock is an owner who left. The '
        'company was wound down in practice but never formally, the owner '
        'moved away, and the years kept arriving behind them. Distance changes '
        'nothing about them: the corporation exists until a registrar says '
        'otherwise, each year it existed has a return, and each nil one is '
        + FEE + '.',
        CODE_NOTE, ONE_RETURN],
  extra=[('What an Open Year Can Do While It Sits',
          [QUAL]),
         ('The Years Are Reachable From Anywhere',
          ['Nothing about catching up requires being in the province, or in '
           'the country. The filing form takes the corporation&rsquo;s '
           'details, the T183CORP for each year is signed electronically, and '
           'the returns are transmitted from here.',
           'What is needed is the year ends the Agency holds and whatever is '
           'known about each year, not an address nearby.'])],
  excerpt='Unfiled T2 returns for a Newfoundland and Labrador corporation, '
          'including where the owner has since left. ' + FEE + ' per nil year.'),

 dict(
  slug='no-activity-corporation-tax-return-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='no-activity-corporation-tax-return',
  title='No Activity Corporation Tax Return in Newfoundland and Labrador',
  keyword='no activity corporation tax return newfoundland and labrador',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='Nothing to Report Is a Thing That Gets Reported',
  lead=['A Newfoundland and Labrador corporation that did nothing whatsoever '
        'in a tax year still files for it. The return reports no income, no '
        'expenses and the balance sheet as it stood at the year end, which on '
        'a company like this is often a bank account and a share. That is a '
        'complete answer to the year rather than an empty one, and it is '
        + FEE + '.',
        ONE_RETURN],
  extra=[('No Income and No Expenses Are Different Lines',
          ['A year with no revenue but a bank charge, a registry fee or an '
           'accounting fee in it is not strictly a year with nothing in it. '
           'The return still reports both sides, and the year is still filed '
           'at the same fee; what changes is the figures, not the obligation.']),
         ('Why the Balance Sheet Still Matters',
          ['Whatever the corporation held at the year end carries into the '
           'next return as its opening position, so even a year of pure '
           'inactivity leaves a figure the following year needs.',
           'That is why a run of empty years is still prepared in order rather '
           'than filed as a batch of identical blanks.'])],
  excerpt='The T2 for a Newfoundland and Labrador corporation with no activity '
          'at all in the tax year. ' + FEE + '.'),

 dict(
  slug='numbered-corporation-nil-filing-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='numbered-corporation-nil-filing',
  title='Numbered Corporation Nil Filing in Newfoundland and Labrador',
  keyword='numbered corporation nil filing newfoundland and labrador',
  national=('/nil-t2-filing-for-numbered-corporations/',
            'nil T2 filing for numbered corporations'),
  lead_h2='The Number Is the Name, and It Travels',
  lead=['A numbered Newfoundland and Labrador corporation files exactly as a '
        'named one does. The number is its legal name, it goes on the return '
        'as the registry holds it, and a nil year for it is ' + FEE + '. There '
        'is no lighter treatment for a company nobody bothered to name, and no '
        'heavier one.',
        ONE_RETURN],
  extra=[('What Identifies the Corporation on the Return',
          ['The Business Number, not the name. The name as registered goes on '
           'the return and has to match character for character, but it is the '
           'Business Number the Agency files the year against, which is why a '
           'corporation that later takes a name keeps the same filing history.',
           'That distinction decides what happens when a numbered company is '
           'given a trading name part-way through a run of unfiled years. The '
           'earlier returns carry the number as it then stood and the later '
           'ones carry the name, and all of them land on the same account. '
           'Nothing is reset and nothing has to be refiled under the new '
           'name.']),
         ('Numbered Companies Are Over-Represented in the Quiet Years',
          ['A numbered corporation is often one formed for a single purpose '
           'that did not happen: a property that was not bought, a contract '
           'that did not come, a partner who changed their mind. Incorporating '
           'is the step people take early, and a name is the step they take '
           'once there is something to put it on, so a company that never '
           'started trading frequently never acquired one.',
           'That is exactly the company that reaches several year ends having '
           'done nothing at all, and it is why numbered companies turn up '
           'disproportionately in a run of nil years. The absence of a trading '
           'name is not evidence of anything, for or against. The years are '
           'the same years, assessed the same way, and so is the fee.']),
         ('Being Numbered Does Not Simplify the Return',
          ['A corporation with no name is not a corporation with no balance '
           'sheet. It has issued shares, it has whatever was paid for them, it '
           'usually has a bank account and it often has a shareholder loan '
           'running one way or the other, and all of that is reported on '
           'Schedule 100 whether the year was active or not.',
           'What makes a return short is the year being empty, not the company '
           'being anonymous.'])],
  excerpt='Nil T2 filing for a numbered Newfoundland and Labrador '
          'corporation. ' + FEE + '.'),

 dict(
  slug='inactive-holding-corporation-t2-filing-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='inactive-holding-corporation-t2-filing',
  title='Inactive Holding Corporation T2 Filing in Newfoundland and Labrador',
  keyword='inactive holding corporation t2 filing newfoundland and labrador',
  national=('/nil-t2-filing-for-holding-corporations/',
            'nil T2 filing for holding corporations'),
  lead_h2='A Holdco That Was Paid Had a Year, Not a Gap',
  lead=['A holding corporation is not nil in any year it received something. '
        'A dividend from the company below it, interest on a balance, rent '
        'from a property it owns, or proceeds from anything it sold all make '
        'the year an ordinary T2, and that return belongs at gondaliyacpa.ca '
        'at ' + OVERFLOW + '. Where the holdings paid out nothing and nothing '
        'was disposed of, the year is nil at ' + FEE + '.',
        ONE_RETURN],
  extra=[('Holding Is Not Earning, and Receiving Is',
          ['Owning shares, land or a portfolio produces no income by itself. '
           'What produces income is something being paid out of them or '
           'something being sold, and either of those is what takes the year '
           'out of nil rather than the size of what is held.']),
         ('The Quiet Holdco in a Shrinking Register',
          ['A holding company that outlived the business it was built around '
           'is a common survivor in a count like this one: nothing underneath '
           'it declares anything, so nothing reaches it, and the years pass.',
           'Each of those years is a nil return. The company is still there, '
           'still in the figure, and still filing.'])],
  excerpt='T2 filing for an inactive Newfoundland and Labrador holding '
          'corporation whose holdings paid nothing. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-deadline-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-deadline',
  title='Nil T2 Filing Deadline in Newfoundland and Labrador',
  keyword='nil t2 filing deadline newfoundland and labrador',
  national=('/deadlines/', 'nil T2 filing deadlines'),
  lead_h2='Six Months From the Year End the Agency Has on File',
  lead=['The T2 is due six months after the end of the corporation&rsquo;s '
        'fiscal year. The date that matters is the one the Canada Revenue '
        'Agency holds, not the one anyone remembers choosing, and a return '
        'transmitted against a different date is rejected rather than '
        'accepted late. Checking it is the first step on every nil year we '
        'file at ' + FEE + '.',
        ONE_RETURN],
  extra=[('Where the Year End Came From',
          ['It was set by the first return, which could close on any date '
           'within fifty-three weeks of incorporation. Every year end after '
           'that falls on the anniversary of whatever that first return chose, '
           'so a corporation with an awkward date usually has an awkward first '
           'year behind it.']),
         ('A Deadline the Tax Return Does Not Carry',
          ['The provincial registry&rsquo;s annual return runs on its own '
           'schedule and has nothing to do with the six months. It is a '
           'registry filing, it carries no tax, and filing the T2 does not '
           'answer it.',
           'Both can be outstanding at once, and each is cleared on its own '
           'terms.'])],
  excerpt='When a nil T2 is due for a Newfoundland and Labrador corporation: '
          'six months after the fiscal year-end. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-for-non-resident-owned-corporations-newfoundland-and-labrador',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-for-non-resident-owned-corporations',
  title='Nil T2 Filing for Non-Resident Owned Corporations in Newfoundland and Labrador',
  keyword='non-resident owned corporation nil t2 newfoundland and labrador',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='The Penalty That Does Not Care That the Year Was Nil',
  lead=['Where the corporation is owned from outside Canada, a late nil return '
        'carries a penalty of $25.00 per day, to a maximum of $2,500.00 per '
        'year, and it applies whether or not any tax was owing. That is the '
        'one place where a nil year has a price for being late, and it is why '
        'these are the years worth dealing with first. Each nil year is '
        + FEE + '.',
        ONE_RETURN],
  extra=[('Why This Penalty Is the Exception',
          ['The ordinary late-filing penalty is a percentage of tax owing, so '
           'on a nil year it is a percentage of nothing. This one is a daily '
           'amount in its own right, which is what makes a quiet year with '
           'non-resident owners cost real money to leave alone.']),
         ('Where the Owners Live, and Where the Corporation Is',
          ['The corporation is a Newfoundland and Labrador corporation whoever '
           'holds its shares, and it files the same T2 on the same six-month '
           'deadline. Residency of the owners changes the penalty exposure, '
           'not the return.',
           'A corporation with owners abroad may also have reporting to do for '
           'property held outside Canada, which is separate from the T2 and is '
           'not covered by this fee.'])],
  excerpt='Nil T2 filing for a non-resident owned Newfoundland and Labrador '
          'corporation, where $25.00 per day applies. ' + FEE + '.'),

]
assert len(SERVICES) == 12
assert [s['service'] for s in SERVICES] == list(SERVICE_SLUGS), 'plan line 304 order'
assert len({s['slug'] for s in SERVICES}) == 12
assert len({s['lead_h2'] for s in SERVICES}) == 12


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
    b.append('<p>' + NOT_NIL_2_NL + '</p>')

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
        'None. Newfoundland and Labrador corporate income tax is assessed on '
        'the federal T2 return.',
     # The third HST province in the family. The RATE was not sourced in this
     # pass, so no tax-inclusive total is computed and these two fields stay
     # empty rather than carrying an arithmetic nobody checked. Same open item
     # as the eight jurisdictions before it.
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
    """Re-assert Newfoundland and Labrador's claims against the CRA table.

    This is the check that caught the two false claims the stored paragraph had
    been carrying, so it runs before anything is written rather than after.
    """
    J_ALL = JD._CRA['jurisdictions']
    nl = J_ALL[PLACE_SLUG]
    c = nl['counts']
    assert c == [19560, 19380, 19180, 19000, 18610, 17800], c

    # "17,800 ... for the 2023 tax year, down from 19,560 in 2018."
    assert c[0] == 19560 and c[-1] == 17800, c
    assert c[-1] - c[0] == -1760, c

    # "fell in every single year of the series" and the peak is the first year.
    assert all(c[i + 1] < c[i] for i in range(len(c) - 1)), c
    assert nl['peak_year'] == 2018, nl['peak_year']
    assert max(c) == c[0], c

    # "the ONLY PROVINCE whose count fell in every single year; the Northwest
    # Territories is the ONE OTHER JURISDICTION that did." Both halves, because
    # the paragraph this replaced got both of them wrong.
    falling = sorted(k for k, v in J_ALL.items()
                     if all(v['counts'][i + 1] < v['counts'][i]
                            for i in range(len(v['counts']) - 1)))
    assert falling == ['newfoundland-and-labrador', 'northwest-territories'], falling
    assert JD.BY_SLUG[PLACE_SLUG]['ptype'] == 'province'
    assert JD.BY_SLUG['northwest-territories']['ptype'] == 'territory', (
        'the "only province" half of the claim rests on this')

    # Same for the 2018 peak, which is the clause that was outright false.
    peaked_2018 = sorted(k for k, v in J_ALL.items() if v['peak_year'] == 2018)
    assert peaked_2018 == ['newfoundland-and-labrador',
                           'northwest-territories'], peaked_2018

    # "at an eleventh of the size". A first draft said a fifteenth.
    nt = J_ALL['northwest-territories']['counts'][-1]
    assert nt == 1590, nt
    assert round(c[-1] / nt) == 11, c[-1] / nt

    # The two methodology facts the whole angle rests on, quoted from the
    # table's own notes rather than assumed.
    notes = ' '.join(JD._CRA['notes']).lower()
    assert 'jurisdiction code' in notes, JD._CRA['notes']
    assert 'inactive corporations' in notes, JD._CRA['notes']

    # Selection rule: next by corporate population after New Brunswick, ahead of
    # Prince Edward Island. Both figures appear in the docstring.
    assert J_ALL['new-brunswick']['counts'][-1] == 34960
    assert J_ALL['prince-edward-island']['counts'][-1] == 9220
    assert J_ALL['new-brunswick']['counts'][-1] > c[-1] > \
        J_ALL['prince-edward-island']['counts'][-1]

    # No separate provincial corporate income tax return. Only Quebec and
    # Alberta have one, and that pair is the claim ONE_RETURN makes.
    assert PROV_RETURN is None, PROV_RETURN
    assert sorted(JD.OWN_CORPORATE_TAX) == ['alberta', 'quebec'], \
        sorted(JD.OWN_CORPORATE_TAX)

    # An HST province, which is why these pages name HST.
    assert PLACE_SLUG in JD.HST, PLACE_SLUG

    for n in ('17,800', '19,560'):
        assert n in PLACE_PARA, n
    assert 'Northwest Territories' in PLACE_PARA
    assert 'eleventh' in PLACE_PARA
    # The replaced paragraph's two false claims must not have survived.
    assert 'only one whose high point' not in PLACE_PARA
    assert 'only province in the country' not in PLACE_PARA


if __name__ == '__main__':
    # Built complete: all twelve of line 304's services in one pass, making
    # Newfoundland and Labrador the ninth jurisdiction at 12 of 12.
    N = 12
    _recheck_place_claims()
    assert len(SERVICES) == N, 'complete at twelve of twelve'
    assert len({s['slug'] for s in SERVICES}) == N
    assert len({s['service'] for s in SERVICES}) == N, 'one page per cnf_service'
    assert len({s['keyword'] for s in SERVICES}) == N, 'line 1717: distinct keywords'
    assert len({s['title'] for s in SERVICES}) == N, 'line 1717: distinct H1s'
    firsts = {s['lead'][0][:120] for s in SERVICES}
    assert len(firsts) == N, 'line 1717: the first 120 words must differ'
    heads = {s['lead_h2'] for s in SERVICES}
    assert len(heads) == N, 'the lead H2 must differ page to page'
    assert set(s['service'] for s in SERVICES) <= set(SERVICE_SLUGS), (
        'service slugs do not match line 304: %s'
        % sorted({s['service'] for s in SERVICES} - set(SERVICE_SLUGS)))
    for s in SERVICES:
        c = build(s)
        assert 'T183' not in c or 'T183CORP' in c, '%s: bare T183' % s['slug']
        # An HST province, so rule 9's place-correct string is the HST one and
        # the tax-inclusive form stays banned.
        assert '$300.00 plus HST' in c, '%s: price string missing' % s['slug']
        assert 'including HST' not in c, '%s: rule 9 including HST' % s['slug']
        assert 'applicable sales tax' not in c, (
            '%s: names the wrong tax for an HST province' % s['slug'])
        # Hard rule 8's converse, in this province's own wording.
        assert 'no provincial tax return to go looking for' in c, (
            '%s: must state that there is no separate provincial corporate '
            'income tax return' % s['slug'])
        io.open(os.path.join(HERE, s['slug'] + '.html'), 'w',
                encoding='utf-8').write(c)
        print('%-78s %6d bytes   excerpt %d' % (s['slug'], len(c.encode()),
                                                len(s['excerpt'])))

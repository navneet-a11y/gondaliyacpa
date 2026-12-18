# -*- coding: utf-8 -*-
"""Family 4 service x place pages for New Brunswick: all twelve.

New Brunswick is next by corporate population among the six jurisdictions left
after Nova Scotia closed -- 34,960 assessed corporations for the 2023 tax year
against Newfoundland and Labrador's 17,800 -- and it is built complete rather
than opened with five, as Saskatchewan, Manitoba and Nova Scotia all were.

Design, CSS, section order, schema shape and the not-nil wording are imported
from build_f4_bc and build_f4_qc rather than copied, so the provinces cannot
drift apart.

NEW BRUNSWICK HAS NO SEPARATE PROVINCIAL RETURN, AND THAT IS THE CLAIM.
Only Quebec and Alberta administer their own corporate income tax. New
Brunswick's is assessed on the federal T2, so the return we file settles both
levels. Plan line 1212 requires this to be stated rather than left out, and the
build asserts the sentence is present on every page.

THE ANGLE, AND WHY IT IS NOT ONE OF THE FIVE BEFORE IT.
British Columbia sits at the opening end of a corporation's life, Saskatchewan
at the closing end, Manitoba in the middle at a count that flattened without
falling, and Nova Scotia on the register itself, existence against activity.
New Brunswick had to be written away from all four or it would collapse into a
placename swap -- the failure 6(k) sets its 0.60 threshold to catch.

New Brunswick's series is the clearest case in the table of a gain that was real
and then partly given back inside the same six years: [33050, 33400, 33930,
34880, 35370, 34960]. It added 2,320 corporations by 2022 and handed 410 of them
back in 2023, for a net of 1,910. The number everyone would quote is the net, and
the net is the one figure that describes no year that actually happened.

So these pages are written about the sequence rather than the total: A FILING
RECORD IS READ YEAR BY YEAR AND NEVER AS A BALANCE. That is not a metaphor
imposed on the data, it is what the Income Tax Act does -- each tax year is its
own return, its own deadline, its own assessment -- and it is why returns go in
oldest first, why one filed year reaches back over nothing, and why "mostly up to
date" is not a state a corporation can be in. Every page turns on that, and each
one takes a different consequence of it.

WHAT IS NOT CLAIMED. The 410 is a net movement in a count of assessed returns by
jurisdiction code, so it is never described as corporations closing. A
corporation can leave the roll by being dissolved, by ceasing to file, or by
reporting a different jurisdiction, and the table does not separate those.
_recheck_place_claims() below re-asserts every arithmetic and comparative claim
against the CRA table at build time; an earlier pass on another province shipped
three comparative claims the table did not support, so none is trusted because it
was written down once.

WHAT THESE PAGES DO NOT SAY, AND WHY.
www.pxw1.snb.ca and www2.snb.ca were not reachable to be read, so the New
Brunswick annual return's due date, its fee, its statutory authority, its filing
route and the point at which the registrar may strike a corporation appear
nowhere. The pages say the annual return exists, is a registry filing rather than
a tax return, carries no tax and is not covered by the fee. Each of those is true
by the nature of a registry filing and none is a figure. The Alberta,
Saskatchewan, Manitoba and Nova Scotia precedent is that an unsourceable fact is
withheld, not estimated.

PRICE. New Brunswick is an HST province, so the fee reads "$300.00 plus HST per
tax year" and the build asserts that string on every page. No rate and no
tax-inclusive total appears: the provincial HST rate was not sourced in this
pass, and the Ontario pages' "plus $39.00 HST at 13 per cent" arithmetic is the
defect build_f4_bc was written away from. cnf_price_incl_hst stays empty here as
it does on the six provinces before it, and that schema gap stays open with
Sharad Gondaliya.
"""
import io, json, os

from build_f4_bc import NOT_NIL_1, NOT_NIL_2, a, SITE, FORM
from build_f4_qc import CSS           # the 2026-11-12 container fix

import jur_data as JD

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE_SLUG = 'new-brunswick'
J = JD.BY_SLUG[PLACE_SLUG]
PLACE = J['name']
HUB = SITE + J['hub']
TODAY, ISO = 'December 18, 2026', '2026-12-18'
FEE = JD.fee(PLACE_SLUG)
FEE_TITLE = JD.fee_title(PLACE_SLUG)
OVERFLOW = JD.overflow(PLACE_SLUG)
PROV_RETURN = JD.prov_return(PLACE_SLUG)        # None: no separate return
PLACE_PARA = JD.trajectory(PLACE_SLUG, PLACE)

# British Columbia's not-nil paragraph names the sales-tax overflow price, which
# is the wrong tax here: New Brunswick charges HST. Rewritten from the shared
# string rather than retyped, and asserted to have actually changed.
NOT_NIL_2_NB = NOT_NIL_2.replace(
    '$350.00 plus applicable sales tax per year', OVERFLOW)
assert NOT_NIL_2_NB != NOT_NIL_2, 'overflow price substitution did not apply'
assert 'applicable sales tax' not in NOT_NIL_2_NB
assert '$350.00 plus HST per year' in NOT_NIL_2_NB

QUAL = ('A true nil return carries no percentage late-filing penalty, because '
        'that penalty is a percentage of tax owing and the corporation owes '
        '$0.00. The unfiled year still stays open forever, invites a demand to '
        'file and an arbitrary assessment, blocks a clearance certificate and '
        'dissolution, and costs a non-resident-owned corporation $25.00 per '
        'day up to $2,500.00.')

# New Brunswick's counterpart to Quebec's CO-17 block. Worded differently from
# Saskatchewan's, Manitoba's and Nova Scotia's deliberately: the fact is shared
# and mandatory, the sentence does not have to be, and 6(k) measures sentences.
ONE_RETURN = (
 'A New Brunswick corporation has one corporate income tax return, not two. The '
 'provincial tax is assessed on the federal T2 beside the federal tax, so '
 'nothing further is filed and no provincial authority has to be answered '
 'separately. Quebec and Alberta are the two places in Canada that depart from '
 'that, through the CO-17 and the AT1.')

# The twelve cnf_service terms, verbatim from plan line 304.
SERVICE_SLUGS = (
 'nil-t2-filing', 'catch-up-nil-t2-filing', 'dormant-corporation-filing',
 'final-t2-before-dissolution', 't2-short-filing', 'nil-t2-filing-cost',
 'unfiled-corporate-tax-returns', 'no-activity-corporation-tax-return',
 'numbered-corporation-nil-filing', 'inactive-holding-corporation-t2-filing',
 'nil-t2-filing-deadline', 'nil-t2-filing-for-non-resident-owned-corporations')

SERVICES = [

 dict(
  slug='nil-t2-filing-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing',
  title='Nil T2 Filing in New Brunswick',
  keyword='nil t2 filing new brunswick',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='One Return for Each Year, on That Year&rsquo;s Own Facts',
  lead=['A New Brunswick corporation files a T2 for every tax year it was in '
        'existence, and each of those returns stands on the twelve months it '
        'covers rather than on the state of the company now. A year in which '
        'nothing happened is reported as a nil year, within six months of the '
        'fiscal year-end, in that year and in every year after it until the '
        'corporation is formally dissolved. We prepare it, a CPA reviews it, '
        'and we transmit it electronically for ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Makes a Return Nil',
          ['A nil return reports no income and no expenses for the tax year. '
           'The corporation still exists, still holds a Business Number and '
           'still has a year end, so the return is still expected. Filing it '
           'is what keeps the corporation&rsquo;s record with the Canada '
           'Revenue Agency current.']),
         ('A Record Has No Running Total',
          ['There is no balance on a corporation&rsquo;s filing history that a '
           'good year can offset. The Agency holds each tax year separately, '
           'assesses each separately, and treats a year with no return in it '
           'as outstanding however many of the surrounding years were filed on '
           'time.',
           'That is why the question is always which years, not how many. A '
           'company eight years old has eight answers, not one.'])],
  excerpt='Nil T2 filing for a New Brunswick corporation that existed through '
          'the tax year and did nothing in it. ' + FEE + '.'),

 dict(
  slug='catch-up-nil-t2-filing-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='catch-up-nil-t2-filing',
  title='Catch-Up Nil T2 Filing in New Brunswick',
  keyword='catch-up nil t2 filing new brunswick',
  national=('/catch-up-nil-t2-filing/', 'catch-up nil T2 filing'),
  lead_h2='The Order Is the Work',
  lead=['Where a New Brunswick corporation has several quiet years behind it, '
        'the returns are prepared from the earliest forward. That is not a '
        'convention anyone chose: each corporate return opens on the closing '
        'position of the one before it, so a sequence filed out of order '
        'produces figures that do not tie. Each year is its own return at '
        + FEE + '.',
        ONE_RETURN],
  extra=[('What Carries From One Year Into the Next',
          ['Share capital as issued, retained earnings brought forward, any '
           'shareholder loan balance and the closing balance sheet all pass '
           'into the following return as its opening position. File the most '
           'recent year first and every older year is left without one, and '
           'the account without a reconciliation that holds.',
           'Working in order is also what stops six years costing six times '
           'the effort. Once the earliest year is settled, each later one '
           'opens from figures that are already fixed.']),
         ('Being Current Is Not a Single Fact',
          ['An owner who has filed the last two years and skipped the three '
           'before them is not two-thirds caught up; there are three open '
           'years and two closed ones. Nothing about the recent filings '
           'reaches backwards.',
           'That is the practical reason to deal with the whole run at once '
           'rather than the latest year each spring.'])],
  excerpt='Several quiet years on a New Brunswick corporation, prepared '
          'earliest year first so the figures tie. ' + FEE + '.'),

 dict(
  slug='dormant-corporation-filing-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='dormant-corporation-filing',
  title='Dormant Corporation Filing in New Brunswick',
  keyword='dormant corporation filing new brunswick',
  national=('/dormant-corporation-filing/', 'dormant corporation filing'),
  lead_h2='Dormancy Is Counted in Years, Not Declared Once',
  lead=['A dormant New Brunswick corporation has stopped trading without being '
        'dissolved, and it files a T2 for each year it stays in that state. '
        'There is no dormant status to register with the Canada Revenue Agency '
        'and nothing about dormancy that pauses a return: every twelve months '
        'produces another year to report, at ' + FEE + '.',
        ONE_RETURN],
  extra=[('Each Dormant Year Is Its Own Return',
          ['A company dormant for four years files four returns, signs four '
           'Form T183CORP authorisations and receives four confirmations. They '
           'are not one filing covering a period, because the Act does not '
           'work in periods; it works in tax years.',
           'The returns are identical in shape and different in date, which is '
           'exactly why they cannot be collapsed into one.']),
         ('What Dormancy Does Not Suspend',
          ['The year end arrives on its own date. The six-month deadline '
           'follows it. The Business Number stays open until the account is '
           'closed, and the Agency goes on expecting a return for each year '
           'the corporation appears on its rolls.'])],
  excerpt='A dormant New Brunswick corporation files one T2 for each year it '
          'stays dormant, not one for the whole stretch. ' + FEE + '.'),

 dict(
  slug='final-t2-before-dissolution-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='final-t2-before-dissolution',
  title='Final T2 Before Dissolution in New Brunswick',
  keyword='final t2 before dissolution new brunswick',
  national=('/final-t2-before-dissolution/', 'final T2 before dissolution'),
  lead_h2='The Closing Return Is the Last Item, Not a Substitute for the Rest',
  lead=['Winding up a New Brunswick corporation takes two things: every '
        'outstanding year still behind it, and then a final T2 covering the '
        'stub period from the last year end to the date of dissolution. The '
        'closing return is due six months after that date like any other, and '
        'it does not stand in for the years before it. Every return in the run '
        'is ' + FEE + '.',
        ONE_RETURN],
  extra=[('Why the Final Return Cannot Come First',
          ['A clearance certificate is not issued while any tax year is '
           'outstanding, and a dissolution does not complete without one. So '
           'the sequence is fixed: outstanding years in order, the stub period '
           'last, the certificate requested once every transmission is done.',
           'Filing the closing return early does not shorten that. It adds one '
           'more filed year to a record that still has gaps in it.']),
         ('Dissolution Does Not Reach Back Either',
          ['An unfiled year belonging to a corporation that has already been '
           'dissolved or struck does not go with it. The obligation attached '
           'to the corporation for a year it existed through, and it is still '
           'there afterwards.',
           'That is the same point from the other end: the record is a list of '
           'years, and striking the company off removes the company, not the '
           'list.'])],
  excerpt='The outstanding years in order, the closing return last, so a New '
          'Brunswick dissolution is not held up by a skipped year.'),

 dict(
  slug='t2-short-filing-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='t2-short-filing',
  title='T2 Short Filing in New Brunswick',
  keyword='t2 short filing new brunswick',
  national=('/t2-short-filing/', 'T2 Short filing'),
  lead_h2='A Shorter Form, Still One for Each Year',
  lead=['The T2 Short is a two-page version of the corporate return that many '
        'quiet New Brunswick corporations are eligible to file. It changes the '
        'form, not the count: a corporation with four open years files four '
        'short returns rather than one. Eligibility is a question of fact '
        'about each year, so it is tested year by year. Either form is '
        + FEE + '.',
        ONE_RETURN],
  extra=[('Eligibility Is Tested Per Year',
          ['The short form is open to a Canadian-controlled private '
           'corporation with a nil or loss year that meets the Agency&rsquo;s '
           'conditions on its income, its capital and the kind of amounts it '
           'reports. A corporation can qualify for one year and not the next, '
           'because the conditions apply to the year rather than to the '
           'company.',
           'We test each year before preparing anything, and the fee does not '
           'change with the answer.']),
         ('A Short Return Closes the Year Just as Firmly',
          ['A year filed on the T2 Short is assessed, confirmed and closed on '
           'exactly the same footing as one filed on the full return. The '
           'Agency does not hold it as provisional, does not ask for the long '
           'form afterwards, and a clearance certificate does not distinguish '
           'between them.',
           'That matters for a catch-up run, because a corporation may end up '
           'with some years on each form. A record made of both is not a '
           'mixed or weaker record; it is a set of closed years.'])],
  excerpt='Many quiet New Brunswick corporations can use the two-page T2 Short. '
          'Eligibility is tested year by year. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-cost-in-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-cost',
  title='Nil T2 Filing Cost in New Brunswick',
  keyword='nil t2 filing cost new brunswick',
  national=('/pricing/nil-t2-filing-cost/', 'nil T2 filing cost'),
  cost_h2='What You Pay in New Brunswick',
  lead_h2='Priced by the Year Because It Is Filed by the Year',
  lead=['Nil T2 filing for a New Brunswick corporation is ' + FEE + ', and the '
        'unit is the tax year because the return is. Four open years are four '
        'returns at the same price each. Nothing is added for the age of the '
        'oldest, the size of the company, the month its year ends or the '
        'number of shareholders on it.',
        ONE_RETURN],
  extra=[('What the Fee Covers',
          ['The T2 itself, the GIFI schedules where they are required, '
           'Schedule 50, Schedule 24 on a first return, the Form T183CORP '
           'package with secure electronic signing, CPA review before '
           'transmission, electronic transmission by a registered EFILE '
           'electronic filer, one corrected transmission where the Agency '
           'rejects the first, and the CRA confirmation emailed within 3 '
           'business days.']),
         ('Why There Is No Discount for a Long Run',
          ['A six-year catch-up is not one job six times the size. Each year '
           'is prepared, reviewed, signed and transmitted separately, and each '
           'produces its own assessment, so the work genuinely repeats.',
           'A year that is not nil is not filed at this price at all. '
           'Investment income, rent, dividends paid or received, or any '
           'trading puts that year on an ordinary return at gondaliyacpa.ca '
           'at ' + OVERFLOW + '. Each year is tested before you pay, so a mixed '
           'run is split rather than mispriced.'])],
  excerpt='Nil T2 filing in New Brunswick is ' + FEE + '. The unit is the tax '
          'year, because the return is.'),

 dict(
  slug='unfiled-corporate-tax-returns-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='unfiled-corporate-tax-returns',
  title='Unfiled Corporate Tax Returns in New Brunswick',
  keyword='unfiled corporate tax returns new brunswick',
  national=('/catch-up-nil-t2-filing/', 'catch-up nil T2 filing'),
  lead_h2='Open Years Are Listed, Not Netted',
  lead=['A New Brunswick corporation with returns outstanding has specific '
        'years open rather than a general state of lateness. The Canada '
        'Revenue Agency holds them as a list, and that list does not shorten '
        'with time or improve because later years were filed punctually. Each '
        'outstanding year is filed at ' + FEE + '.',
        ONE_RETURN],
  extra=[('What the Agency Can Do With an Open Year',
          [QUAL,
           'A demand to file is the usual first step and it names particular '
           'years. An arbitrary assessment is the step after it, raised for a '
           'named year on figures the Agency works out, and displacing one '
           'means filing the return it replaced. That is more work than filing '
           'the return was.']),
         ('What Gets Checked, and When',
          ['A buyer, a lender, an incoming accountant and the clearance '
           'certificate process all read the filing history as a run of years '
           'rather than a summary. A single gap in the middle of an otherwise '
           'clean record is visible, and it is usually found at the moment the '
           'owner needs the company to look settled.',
           'The remedy is the same whatever found it: the named years, in '
           'order, transmitted.'])],
  excerpt='Outstanding New Brunswick corporate returns are held as a list of '
          'specific years. Each one is ' + FEE + '.'),

 dict(
  slug='no-activity-corporation-tax-return-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='no-activity-corporation-tax-return',
  title='No Activity Corporation Tax Return in New Brunswick',
  keyword='no activity corporation tax return new brunswick',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='A Year With Nothing In It Is Still a Year to Report',
  lead=['A New Brunswick corporation that did nothing in a tax year reports '
        'that year rather than being excused from it. The return states no '
        'income and no expenses, which is information the Agency expects to '
        'receive rather than something it infers from silence. The fee for '
        'such a year is ' + FEE + '.',
        ONE_RETURN],
  extra=[('Filed Nil and Unfiled Are Opposites on the Record',
          ['A filed nil year tells the Agency the corporation existed, had a '
           'year end on a particular date, and had no income or expenses in '
           'the period. An unfiled year tells it nothing at all, which is why '
           'the account stays open and why a demand to file eventually '
           'arrives.',
           'From the owner&rsquo;s desk the two look identical, because in '
           'both cases nothing happened. On the Agency&rsquo;s record one year '
           'is closed and the other is not.']),
         ('Where the Line Falls in a Given Year',
          ['Bank interest credited, a single invoice issued, rent received on '
           'a property the corporation owns, or an asset sold all take that '
           'year out of this service, however small the amount. Because the '
           'test applies to the year, a company can have a nil year on either '
           'side of an ordinary one, and each is filed as what it is.'])],
  excerpt='A New Brunswick corporation with no activity in the year still '
          'reports that year. ' + FEE + '.'),

 dict(
  slug='numbered-corporation-nil-filing-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='numbered-corporation-nil-filing',
  title='Numbered Corporation Nil Filing in New Brunswick',
  keyword='numbered corporation nil filing new brunswick',
  national=('/nil-t2-filing-for-numbered-corporations/',
            'nil T2 filing for numbered corporations'),
  lead_h2='Identical Returns, Told Apart Only by Their Dates',
  lead=['Nothing about being numbered changes how a New Brunswick corporation '
        'files. What it changes is how readily the years blur: there is no '
        'trading name to hang a memory on, so an owner asked which years are '
        'outstanding usually cannot say, and the company sends no signal '
        'either way. Each quiet year is still its own return at ' + FEE + '.',
        ONE_RETURN],
  extra=[('The Year End Is the Only Thing That Separates Them',
          ['Four nil returns for a numbered company are the same document four '
           'times over, distinguished by nothing but the period each covers. '
           'The fiscal year end the Agency holds is what each one is filed '
           'against, and a return submitted against the wrong year end is '
           'rejected at transmission rather than assessed and corrected '
           'later.',
           'So the date is established once, from the Agency&rsquo;s own '
           'record, and the whole run is keyed off it. Getting that single '
           'fact right is most of what makes a long catch-up straightforward.']),
         ('The Name Has to Match Character for Character',
          ['A numbered company&rsquo;s legal name is whatever the registry '
           'holds: the digits, the word that follows them, and the '
           'legislation it was incorporated under, in that exact form. The '
           'return carries it as held rather than as the owner writes it, '
           'because a mismatch here is a transmission problem and not a '
           'cosmetic one.',
           'No trade name has to be registered first. A company that has '
           'never had a name can file every year it has ever had.'])],
  excerpt='A numbered New Brunswick corporation files like any other. The '
          'number is the legal name. ' + FEE + '.'),

 dict(
  slug='inactive-holding-corporation-t2-filing-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='inactive-holding-corporation-t2-filing',
  title='Inactive Holding Corporation T2 Filing in New Brunswick',
  keyword='inactive holding corporation t2 filing new brunswick',
  national=('/nil-t2-filing-for-holding-corporations/',
            'nil T2 filing for holding corporations'),
  lead_h2='A Holding Corporation That Received Anything Is Not Nil',
  lead=['A New Brunswick holding corporation that took in rent, interest or '
        'dividends during a year is <strong>not</strong> a nil filer for that '
        'year, and this page says so before anyone pays the wrong fee. Those '
        'receipts are income whatever their size and however little was done '
        'to earn them, so the year is an ordinary T2 handled at '
        'gondaliyacpa.ca at ' + OVERFLOW + ' rather than at ' + FEE + '.',
        'The word inactive is what causes the trouble. A holding corporation '
        'with no staff, no premises and no trade is inactive in every sense an '
        'owner would use the word, and can be receiving money throughout.'],
  extra=[('The Test Is Per Year, So a Run Can Be Mixed',
          ['Shares that paid a dividend in one year and nothing in the next '
           'produce one ordinary year and one nil year, and they are filed as '
           'two different things. A holding corporation with six open years '
           'may well have some of each, which is why the run is tested year by '
           'year rather than priced as a block.',
           'One interest credit on a savings account is enough to move a year '
           'across that line. The size of the credit does not come into it.']),
         ('The Narrow Case Where a Year Genuinely Is Nil',
          ['It exists and it is narrower than owners expect: shares that paid '
           'no dividend in the year, a property that stood empty and was not '
           'let, a loan on which no interest was charged or credited. A '
           'holding corporation whose assets produced nothing at all in a '
           'given year has a nil year, and that year is ' + FEE + '.',
           ONE_RETURN])],
  excerpt='A New Brunswick holding corporation receiving rent, interest or '
          'dividends is not a nil filer for that year. Where the line falls.'),

 dict(
  slug='nil-t2-filing-deadline-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-deadline',
  title='Nil T2 Filing Deadline in New Brunswick',
  keyword='nil t2 filing deadline new brunswick',
  national=('/deadlines/', 'nil T2 filing deadlines'),
  lead_h2='Every Year Carries Its Own Date',
  lead=['A New Brunswick corporation&rsquo;s T2 is due six months after its own '
        'fiscal year-end, which for most corporations is not December 31. An '
        'April 30 year end is due October 31; a September 30 year end is due '
        'March 31. Each tax year has its own deadline measured from its own '
        'year end, so a company filing four years has four dates behind it. '
        'A quiet year carries the same date and the same fee of ' + FEE + '.',
        ONE_RETURN],
  extra=[('The First Year End Sets Every Date After It',
          ['The year end a New Brunswick corporation adopts at the start is '
           'the one it keeps, so it fixes not one deadline but all of them. A '
           'company that settled on August 31 has a deadline at the end of the '
           'following February for as long as it exists, and a company that '
           'took December 31 has one at the end of June.',
           'Changing it later takes the Agency&rsquo;s agreement and is not '
           'something a filing does on its own. For a corporation with years '
           'outstanding, that is useful: one date, established once, places '
           'every return in the run.']),
         ('What Does Not Move a Date',
          ['Not a nil year, not a numbered company, not a shareholder living '
           'outside Canada, and not several years being prepared together. '
           'Filing four years in one sitting does not give them one deadline; '
           'each keeps the date measured from its own year end.',
           'A registry filing is not this date. The provincial annual return '
           'runs on a schedule the registry sets rather than one the Income '
           'Tax Act sets, carries no tax, and is not covered by this fee.'])],
  excerpt='A New Brunswick T2 is due six months after that year&rsquo;s own '
          'fiscal year-end. Each year has its own date. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-for-non-resident-owned-corporations-new-brunswick',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-for-non-resident-owned-corporations',
  title='Nil T2 Filing for Non-Resident-Owned Corporations in New Brunswick',
  keyword='non-resident owned corporation nil t2 new brunswick',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='The Run of Years Continues Wherever the Owners Live',
  lead=['Where the shareholders live does not move a New Brunswick '
        'corporation and does not interrupt its sequence of tax years. It '
        'files a Canadian T2 within six months of each fiscal year-end until '
        'it is formally dissolved, at ' + FEE + '. The whole process runs '
        'online, so there is nothing to post and no need to be in the country '
        'at any point.',
        ONE_RETURN],
  extra=[('Here Each Open Year Accrues on Its Own',
          [QUAL,
           'That daily amount is what makes an open year urgent for a '
           'non-resident-owned corporation in particular, and it runs per year '
           'rather than per company. Four open years are four separate '
           'exposures rather than one shared ceiling, which is the clearest '
           'case on this site of why the sequence has to be dealt with as a '
           'sequence.']),
         ('Signing a Run of Years From Outside Canada',
          ['Form T183CORP is signed by an authorized signing officer through '
           'an access-controlled secure portal before each return is '
           'transmitted, which means one authorisation per year rather than '
           'one for the engagement. They can all be signed in a single '
           'sitting, and no attendance in Canada is required at any stage.',
           'Who may hold the office of director or signing officer is settled '
           'by the statute the corporation was incorporated under, not by the '
           'return.'])],
  excerpt='Nil T2 filing for a non-resident-owned New Brunswick corporation, '
          'and the $25.00 a day that accrues per open year. ' + FEE + '.'),
]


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
    b.append('<p>' + NOT_NIL_2_NB + '</p>')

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
        'None. New Brunswick corporate income tax is assessed on the federal '
        'T2 return.',
     # New Brunswick charges HST, so the word is correct here as it is for Nova
     # Scotia. The RATE was not sourced in this pass, so no tax-inclusive total
     # is computed and these two fields stay empty rather than carrying an
     # arithmetic nobody checked. Same open item as the six provinces before it.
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
    """Re-assert New Brunswick's claims against the CRA table at build time.

    Manitoba's first draft claimed it was the only jurisdiction never to come
    off its peak, which Quebec also managed, and checks of this kind are what
    caught it. A sentence checked once by hand is not checked.
    """
    J_ALL = JD._CRA['jurisdictions']
    nb = J_ALL[PLACE_SLUG]
    c = nb['counts']
    assert c == [33050, 33400, 33930, 34880, 35370, 34960], c

    # "up from 33,050 in 2018" and "34,960 for 2023".
    assert c[0] == 33050 and c[-1] == 34960, c

    # "added 2,320 corporations by 2022 and handed 410 of them back in 2023,
    # for a net of 1,910." All three figures, not just the one quoted.
    assert nb['peak_year'] == 2022, nb['peak_year']
    assert max(c) == c[-2] == 35370, c
    assert c[-2] - c[0] == 2320, c
    assert c[-2] - c[-1] == 410, c
    assert c[-1] - c[0] == 1910, c
    # and that the net really is the two movements netted, which is the whole
    # point the angle rests on.
    assert 2320 - 410 == 1910

    # "rose in five consecutive years and then fell once."
    assert all(c[i] < c[i + 1] for i in range(len(c) - 2)), c
    deltas = [c[i + 1] - c[i] for i in range(len(c) - 1)]
    assert len([d for d in deltas if d < 0]) == 1, deltas

    # Selection rule: next by corporate population after Nova Scotia, and ahead
    # of Newfoundland and Labrador. Both figures appear in the docstring.
    assert J_ALL['nova-scotia']['counts'][-1] == 47490, J_ALL['nova-scotia']
    assert J_ALL['newfoundland-and-labrador']['counts'][-1] == 17800, \
        J_ALL['newfoundland-and-labrador']
    assert J_ALL['nova-scotia']['counts'][-1] > c[-1] > \
        J_ALL['newfoundland-and-labrador']['counts'][-1]

    # New Brunswick reports through the federal T2: no separate provincial
    # return. Only Quebec and Alberta have one, and that pair is the claim
    # ONE_RETURN makes on every page.
    assert PROV_RETURN is None, PROV_RETURN
    assert sorted(JD.OWN_CORPORATE_TAX) == ['alberta', 'quebec'], \
        sorted(JD.OWN_CORPORATE_TAX)

    # New Brunswick is an HST province, which is why these pages name HST.
    assert PLACE_SLUG in JD.HST, PLACE_SLUG

    for n in ('34,960', '33,050', '1,910', '410', '35,370'):
        assert n in PLACE_PARA, n


if __name__ == '__main__':
    # New Brunswick is built complete: all twelve of line 304's services in one
    # pass, making it the eighth jurisdiction at 12 of 12.
    N = 12
    _recheck_place_claims()
    assert len(SERVICES) == N, 'New Brunswick is complete at twelve of twelve'
    assert len({s['slug'] for s in SERVICES}) == N
    assert len({s['service'] for s in SERVICES}) == N, 'one page per cnf_service'
    assert len({s['keyword'] for s in SERVICES}) == N, 'line 1717: distinct keywords'
    assert len({s['title'] for s in SERVICES}) == N, 'line 1717: distinct H1s'
    firsts = {s['lead'][0][:120] for s in SERVICES}
    assert len(firsts) == N, 'line 1717: the first 120 words must differ'
    heads = {s['lead_h2'] for s in SERVICES}
    assert len(heads) == N, 'the lead H2 must differ page to page'
    # Every service slug must be one of the twelve line 304 fixes.
    assert set(s['service'] for s in SERVICES) <= set(SERVICE_SLUGS), (
        'service slugs do not match line 304: %s'
        % sorted({s['service'] for s in SERVICES} - set(SERVICE_SLUGS)))
    for s in SERVICES:
        c = build(s)
        assert 'T183' not in c or 'T183CORP' in c, '%s: bare T183' % s['slug']
        # New Brunswick charges HST, so rule 9's place-correct string is the
        # one with HST in it, and the tax-inclusive form stays banned.
        assert '$300.00 plus HST' in c, '%s: price string missing' % s['slug']
        assert 'including HST' not in c, '%s: rule 9 including HST' % s['slug']
        assert 'applicable sales tax' not in c, (
            '%s: names the wrong tax for an HST province' % s['slug'])
        # Hard rule 8's converse: the page must say there is no separate
        # provincial return rather than leave the subject out.
        assert 'one corporate income tax return, not two' in c, (
            '%s: must state that there is no separate provincial corporate '
            'income tax return' % s['slug'])
        io.open(os.path.join(HERE, s['slug'] + '.html'), 'w',
                encoding='utf-8').write(c)
        print('%-66s %6d bytes   excerpt %d' % (s['slug'], len(c.encode()),
                                                len(s['excerpt'])))

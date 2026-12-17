# -*- coding: utf-8 -*-
"""Family 4 service x place pages for Nova Scotia: all twelve.

Nova Scotia is next by corporate population among the seven jurisdictions left
after Manitoba closed -- 47,490 assessed corporations for the 2023 tax year
against New Brunswick's 34,960 -- and it is built complete rather than opened
with five, because Saskatchewan and Manitoba were both finished that way.

Design, CSS, section order, schema shape and the not-nil wording are imported
from build_f4_bc and build_f4_qc rather than copied, so the provinces cannot
drift apart.

NOVA SCOTIA HAS NO SEPARATE PROVINCIAL RETURN, AND THAT IS THE CLAIM.
Only Quebec and Alberta administer their own corporate income tax. Nova Scotia
collects its through the federal T2, so the return we file settles both levels.
Plan line 1212 requires this to be stated rather than left out, and the build
asserts the sentence is present on every page.

THE ANGLE, AND WHY IT IS NOT BRITISH COLUMBIA'S, SASKATCHEWAN'S OR MANITOBA'S.
Those three are the other large provinces with no separate return, so Nova
Scotia had to be written away from all of them or it would collapse into a
placename swap -- the failure 6(k) sets its 0.60 threshold to catch. British
Columbia sits at the opening end of a corporation's life, Saskatchewan at the
closing end, and Manitoba in the middle, at a count that flattened without
falling. Nova Scotia is written about the roll itself: the difference between a
company that exists and a company that is doing anything, which is the only
distinction a register actually records.

That reading comes out of the series rather than being imposed on it. Two facts
about Nova Scotia's are its own:

 1. It is the largest corporate population in Atlantic Canada, and larger than
    Newfoundland and Labrador and Prince Edward Island combined -- 47,490
    against 17,800 and 9,220. More of the region's companies are on this one
    roll than on the other three together bar New Brunswick.
 2. It rose in five consecutive years and then came off its peak by 190 in
    2023, the first net fall in the six the table covers. A net fall is
    arithmetic about the roll: more corporations left it that year than joined
    it. Corporations leave a roll by being dissolved or struck, and both of
    those run through filings.

So the pages are about existence against activity. The CRA's own note on the
table says the counts "include tax-exempt and inactive corporations", which
means most of the quiet-year population these pages are written for is already
inside that 47,490 rather than outside it.

WHAT IS NOT CLAIMED. A net fall of 190 is a net figure and is written as one.
It is not said to be dissolutions outnumbering incorporations, because the
table counts assessed returns by jurisdiction code and a corporation can leave
the roll by ceasing to file or by reporting a different jurisdiction. The claim
stops where the number does. _recheck_place_claims() below re-asserts every
comparative sentence against the CRA table at build time; an earlier pass on
another province shipped three comparative claims the table did not support, so
no claim of that kind is trusted because it was written down once.

WHAT THESE PAGES DO NOT SAY, AND WHY.
beta.novascotia.ca and novascotia.ca were not reachable to be read, so the Nova
Scotia annual return's due date, its fee, its statutory authority, its filing
route and the point at which the registrar may strike a corporation appear
nowhere. The pages say the annual return exists, is a registry filing rather
than a tax return, carries no tax and is not covered by the fee. Each of those
is true by the nature of a registry filing and none is a figure. The Alberta,
Saskatchewan and Manitoba precedent is that an unsourceable fact is withheld,
not estimated.

PRICE. Nova Scotia is an HST province, so the fee reads "$300.00 plus HST per
tax year" and the build asserts that string on every page. No rate and no
tax-inclusive total appears: the provincial HST rate was not sourced in this
pass, and the Ontario pages' "plus $39.00 HST at 13 per cent" arithmetic is the
defect build_f4_bc was written away from, not a pattern to copy. cnf_price_incl_hst
is therefore left empty here as it is on the five provinces before it, and that
schema gap stays open with Sharad Gondaliya.
"""
import io, json, os

from build_f4_bc import NOT_NIL_1, NOT_NIL_2, a, SITE, FORM
from build_f4_qc import CSS           # the 2026-11-12 container fix

import jur_data as JD

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE_SLUG = 'nova-scotia'
J = JD.BY_SLUG[PLACE_SLUG]
PLACE = J['name']
HUB = SITE + J['hub']
TODAY, ISO = 'December 17, 2026', '2026-12-17'
FEE = JD.fee(PLACE_SLUG)
FEE_TITLE = JD.fee_title(PLACE_SLUG)
OVERFLOW = JD.overflow(PLACE_SLUG)
PROV_RETURN = JD.prov_return(PLACE_SLUG)        # None: no separate return
PLACE_PARA = JD.trajectory(PLACE_SLUG, PLACE)

# British Columbia's not-nil paragraph names the sales-tax overflow price,
# which is the wrong tax here: Nova Scotia charges HST. Rewritten from the
# shared string rather than retyped, and asserted to have actually changed.
NOT_NIL_2_NS = NOT_NIL_2.replace(
    '$350.00 plus applicable sales tax per year', OVERFLOW)
assert NOT_NIL_2_NS != NOT_NIL_2, 'overflow price substitution did not apply'
assert 'applicable sales tax' not in NOT_NIL_2_NS
assert '$350.00 plus HST per year' in NOT_NIL_2_NS

QUAL = ('A true nil return carries no percentage late-filing penalty, because '
        'that penalty is a percentage of tax owing and the corporation owes '
        '$0.00. The unfiled year still stays open forever, invites a demand to '
        'file and an arbitrary assessment, blocks a clearance certificate and '
        'dissolution, and costs a non-resident-owned corporation $25.00 per '
        'day up to $2,500.00.')

# Nova Scotia's counterpart to Quebec's CO-17 block. Worded differently from
# Saskatchewan's and Manitoba's deliberately: the fact is shared and mandatory,
# the sentence does not have to be, and 6(k) measures the sentence.
ONE_RETURN = (
 'There is no Nova Scotia corporate income tax return to file alongside the '
 'federal one. The province&rsquo;s corporate income tax is reported on the '
 'T2 itself, so one return answers to both levels and there is no second '
 'authority waiting behind it. Quebec and Alberta are the two places in Canada '
 'where that is not true, through the CO-17 and the AT1 respectively.')

# The twelve cnf_service terms, verbatim from plan line 304.
SERVICE_SLUGS = (
 'nil-t2-filing', 'catch-up-nil-t2-filing', 'dormant-corporation-filing',
 'final-t2-before-dissolution', 't2-short-filing', 'nil-t2-filing-cost',
 'unfiled-corporate-tax-returns', 'no-activity-corporation-tax-return',
 'numbered-corporation-nil-filing', 'inactive-holding-corporation-t2-filing',
 'nil-t2-filing-deadline', 'nil-t2-filing-for-non-resident-owned-corporations')

SERVICES = [

 dict(
  slug='nil-t2-filing-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing',
  title='Nil T2 Filing in Nova Scotia',
  keyword='nil t2 filing nova scotia',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='Being on the Roll Is What Creates the Return',
  lead=['A Nova Scotia corporation owes a T2 for every tax year it was in '
        'existence, and existing is the whole test. A year with no customer, '
        'no invoice and no bank movement is reported rather than skipped, '
        'within six months of the fiscal year-end, in that year and every year '
        'after it until the corporation is formally dissolved. We prepare it, '
        'a CPA reviews it, and we transmit it electronically for ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Makes a Return Nil',
          ['A nil return reports no income and no expenses for the tax year. '
           'The corporation still exists, still holds a Business Number and '
           'still has a year end, so the return is still expected. Filing it '
           'is what keeps the corporation&rsquo;s record with the Canada '
           'Revenue Agency current.']),
         ('The Quiet Ones Are Already Counted',
          ['The 47,490 figure is not a count of trading businesses. The Canada '
           'Revenue Agency states that its jurisdiction counts include '
           'tax-exempt and inactive corporations, so a Nova Scotia company '
           'that did nothing all year is inside that number rather than '
           'outside it. A register records which companies exist; it does not '
           'record which ones are working.',
           'That gap is the whole subject of this page. The return follows '
           'existence, and the corporation exists until a certificate says '
           'otherwise.'])],
  excerpt='Nil T2 filing for a Nova Scotia corporation that existed through '
          'the tax year and did nothing in it. ' + FEE + '.'),

 dict(
  slug='catch-up-nil-t2-filing-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='catch-up-nil-t2-filing',
  title='Catch-Up Nil T2 Filing in Nova Scotia',
  keyword='catch-up nil t2 filing nova scotia',
  national=('/catch-up-nil-t2-filing/', 'catch-up nil T2 filing'),
  lead_h2='Each Year Is Its Own Return, Filed in Sequence',
  lead=['Where a Nova Scotia corporation has several quiet years behind it, '
        'they are prepared from the oldest forward rather than together. A '
        'corporate return opens on the closing position of the one before it, '
        'so the order is what makes the figures carry rather than a '
        'preference about how to work. Each year is a separate return at '
        + FEE + '.',
        ONE_RETURN],
  extra=[('Why the Oldest Year Goes In First',
          ['Share capital as issued, retained earnings brought forward, any '
           'shareholder loan balance and the closing balance sheet all pass '
           'from one return into the next. Filing the most recent year first '
           'leaves every older year without an opening position, and the '
           'account without a reconciliation that ties.',
           'Working in order is also what stops six years being six times the '
           'work. Once the earliest year is established, each later one opens '
           'from the figures already settled.']),
         ('A Gap Does Not Close Itself',
          ['Nothing about an unfiled year expires, and no later filing reaches '
           'back to cover an earlier one. A corporation that files this year '
           'on time with four older years outstanding has four outstanding '
           'years and one filed one.',
           'The roll keeps the corporation on it throughout. Falling quiet is '
           'not a way off a register.'])],
  excerpt='Several quiet years on a Nova Scotia corporation, prepared oldest '
          'year first so the figures carry. ' + FEE + '.'),

 dict(
  slug='dormant-corporation-filing-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='dormant-corporation-filing',
  title='Dormant Corporation Filing in Nova Scotia',
  keyword='dormant corporation filing nova scotia',
  national=('/dormant-corporation-filing/', 'dormant corporation filing'),
  lead_h2='Dormant Is Something the Company Does, Not Something It Registers',
  lead=['A dormant Nova Scotia corporation has stopped trading without being '
        'dissolved, and it files a T2 for every year it stays in that state. '
        'No dormant status is registered with the Canada Revenue Agency and '
        'nothing about dormancy pauses the return. The corporation is on the '
        'roll, so the year is reported, at ' + FEE + '.',
        ONE_RETURN],
  extra=[('There Is No Status to Apply For',
          ['Owners often look for something to file that puts the company to '
           'sleep. There is nothing to file. A corporation is either in '
           'existence or it has been dissolved or struck, and in between there '
           'is no third state that suspends a return.',
           'That is why dormancy shows up as a filing question rather than a '
           'registry one. Nothing happened at the company, and a return is '
           'still due for the year in which nothing happened.']),
         ('What Dormancy Does Not Suspend',
          ['The year end arrives on its own date. The six-month deadline '
           'follows it. The Business Number stays open until the account is '
           'closed, and the Agency goes on expecting a return for every year '
           'the corporation appears on its rolls.'])],
  excerpt='A dormant Nova Scotia corporation files a T2 for every year it '
          'stays dormant. There is no status to register. ' + FEE + '.'),

 dict(
  slug='final-t2-before-dissolution-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='final-t2-before-dissolution',
  title='Final T2 Before Dissolution in Nova Scotia',
  keyword='final t2 before dissolution nova scotia',
  national=('/final-t2-before-dissolution/', 'final T2 before dissolution'),
  lead_h2='Coming Off the Roll Is a Filing, Not a Decision',
  lead=['Winding up a Nova Scotia corporation means two separate things: every '
        'outstanding quiet year, and then a final T2 covering the stub period '
        'from the last year end to the date of dissolution. That closing '
        'return is due six months after the dissolution date like any other '
        'return, and every return in the run is ' + FEE + '.',
        ONE_RETURN],
  extra=[('The Certificate Sets the Order',
          ['A clearance certificate is not issued while any tax year is '
           'outstanding, and a dissolution does not complete without one. The '
           'outstanding years therefore go in first, the final return last, '
           'and the certificate is requested once every transmission is done.',
           'Reversing that order does not speed anything up. It leaves the '
           'dissolution waiting on the years that were skipped.']),
         ('Leaving the Roll Does Not Erase the Years on It',
          ['An unfiled year belonging to a corporation that has already been '
           'dissolved or struck does not go with it. The obligation attached '
           'to the corporation for a year it existed through, and it is still '
           'there afterwards.',
           'Nova Scotia&rsquo;s roll came off its 2022 peak by 190 in the 2023 '
           'tax year, the first net fall in the six years the table covers. A '
           'net fall means more corporations left the roll that year than '
           'joined it, and leaving is the end of a sequence that starts here.'])],
  excerpt='The outstanding years first, the closing return last, so a Nova '
          'Scotia dissolution is not held up by a skipped year.'),

 dict(
  slug='t2-short-filing-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='t2-short-filing',
  title='T2 Short Filing in Nova Scotia',
  keyword='t2 short filing nova scotia',
  national=('/t2-short-filing/', 'T2 Short filing'),
  lead_h2='A Shorter Form for the Same Obligation',
  lead=['The T2 Short is a two-page version of the corporate return that many '
        'quiet Nova Scotia corporations are eligible to file. It is the same '
        'obligation discharged on a shorter form, not a lighter obligation, '
        'and eligibility is a question of fact rather than of preference. '
        'Either form costs ' + FEE + '.',
        ONE_RETURN],
  extra=[('Eligibility Is Checked, Not Assumed',
          ['The short form is open to a Canadian-controlled private '
           'corporation with a nil or loss year that meets the Agency&rsquo;s '
           'conditions on its income, its capital and the kind of amounts it '
           'reports. A corporation outside those conditions files the full T2 '
           'whatever its year looked like.',
           'We test the year against the conditions before preparing '
           'anything. The fee does not change with the answer.']),
         ('Short Does Not Mean Approximate',
          ['The GIFI schedules behind the return are prepared the same way and '
           'the figures have to tie to the same balance sheet. What the short '
           'form removes is the reporting a corporation with nothing to report '
           'would be filling with zeros, not the obligation to get the '
           'position right.'])],
  excerpt='Many quiet Nova Scotia corporations can file the two-page T2 Short. '
          'Eligibility is tested first. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-cost-in-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-cost',
  title='Nil T2 Filing Cost in Nova Scotia',
  keyword='nil t2 filing cost nova scotia',
  national=('/pricing/nil-t2-filing-cost/', 'nil T2 filing cost'),
  cost_h2='What You Pay in Nova Scotia',
  lead_h2='One Price for the Year, Whatever Month It Ends',
  lead=['Nil T2 filing for a Nova Scotia corporation is ' + FEE + '. The '
        'figure does not move with the size of the company, the month of its '
        'year end, the number of shareholders on it or how long the year has '
        'been outstanding. Six quiet years are six returns at the same price '
        'each, with nothing added for the age of the oldest.',
        ONE_RETURN],
  extra=[('What the Fee Covers',
          ['The T2 itself, the GIFI schedules where they are required, '
           'Schedule 50, Schedule 24 on a first return, the Form T183CORP '
           'package with secure electronic signing, CPA review before '
           'transmission, electronic transmission by a registered EFILE '
           'electronic filer, one corrected transmission where the Agency '
           'rejects the first, and the CRA confirmation emailed within 3 '
           'business days.']),
         ('What Sits Outside It',
          ['A year that is not nil is not filed at this price. Investment '
           'income, rent, dividends paid or received, or any trading at all '
           'puts the year on an ordinary return, handled at gondaliyacpa.ca '
           'at ' + OVERFLOW + '. We test the year before you pay and route it '
           'then rather than afterwards.',
           'The Nova Scotia annual return with the provincial registry sits '
           'outside the fee as well. It is a registry filing rather than a tax '
           'return and it carries no tax.'])],
  excerpt='Nil T2 filing in Nova Scotia is ' + FEE + '. One price per year, '
          'whatever month the year ends and however old it is.'),

 dict(
  slug='unfiled-corporate-tax-returns-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='unfiled-corporate-tax-returns',
  title='Unfiled Corporate Tax Returns in Nova Scotia',
  keyword='unfiled corporate tax returns nova scotia',
  national=('/catch-up-nil-t2-filing/', 'catch-up nil T2 filing'),
  lead_h2='An Open Year Stays Open Until Something Closes It',
  lead=['A Nova Scotia corporation with returns outstanding has years that are '
        'open rather than years that are late in a way that eventually lapses. '
        'There is no point at which an unfiled corporate year drops off, and '
        'the corporation stays on the roll throughout. Each outstanding year '
        'is filed at ' + FEE + '.',
        ONE_RETURN],
  extra=[('What the Agency Can Do With an Open Year',
          [QUAL,
           'A demand to file is the usual first step and it can name several '
           'years at once. An arbitrary assessment is the step after it, and '
           'displacing one means filing the return the assessment replaced, '
           'which is more work than filing it in the first place.']),
         ('Who Asks to See Them',
          ['A buyer, a lender, an incoming accountant and the clearance '
           'certificate process all read the filing history before anything '
           'else about the company. An open year is the first thing each of '
           'them finds, and it is usually found at the moment the owner needs '
           'the company to look settled.'])],
  excerpt='Outstanding Nova Scotia corporate returns stay open until they are '
          'filed. Each year is ' + FEE + '.'),

 dict(
  slug='no-activity-corporation-tax-return-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='no-activity-corporation-tax-return',
  title='No Activity Corporation Tax Return in Nova Scotia',
  keyword='no activity corporation tax return nova scotia',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='No Activity Is a Description of the Year, Not an Exemption',
  lead=['A Nova Scotia corporation that did nothing in a tax year reports that '
        'year rather than being excused from it. The return states no income '
        'and no expenses, which is information the Agency expects to receive '
        'and not information it infers from silence. The fee for such a year '
        'is ' + FEE + '.',
        ONE_RETURN],
  extra=[('Nothing Happened Is Still an Answer',
          ['A filed nil year tells the Agency the corporation existed, had a '
           'year end on a particular date and had no income or expenses in the '
           'period. An unfiled year tells it nothing, which is why the account '
           'stays open and why a demand to file is what eventually arrives.',
           'The two outcomes look identical from the owner&rsquo;s desk and '
           'are opposites on the Agency&rsquo;s record.']),
         ('Where the Line Falls',
          ['Bank interest credited, a single invoice issued, rent received on '
           'a property the corporation owns, or an asset sold all take the '
           'year out of this service, however small the amount and however '
           'little anyone did to bring it in. What settles the question is '
           'receipts rather than effort.'])],
  excerpt='A Nova Scotia corporation with no activity in the year still '
          'reports it. ' + FEE + '.'),

 dict(
  slug='numbered-corporation-nil-filing-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='numbered-corporation-nil-filing',
  title='Numbered Corporation Nil Filing in Nova Scotia',
  keyword='numbered corporation nil filing nova scotia',
  national=('/nil-t2-filing-for-numbered-corporations/',
            'nil T2 filing for numbered corporations'),
  lead_h2='A Number Is a Name for Filing Purposes',
  lead=['A numbered Nova Scotia corporation files exactly as a named one does. '
        'The number is its legal name, the return carries it as the registry '
        'holds it, and no name has to be registered before a return can be '
        'prepared or transmitted. A quiet year on a numbered company is '
        + FEE + '.',
        ONE_RETURN],
  extra=[('Why Numbered Companies Go Quiet More Often',
          ['A numbered company is frequently incorporated for one purpose: to '
           'hold a property, to take a single contract, to sit ready for a '
           'transaction that may not happen. When the purpose passes, nobody '
           'renames it and nobody closes it, because it was never meant to be '
           'the thing anybody looked at.',
           'It still appears on the roll, and it still reaches a year end '
           'every twelve months.']),
         ('What the Return Needs',
          ['The corporation name exactly as registered, the Business Number, '
           'the incorporation date and the fiscal year end the Agency holds. '
           'A return filed against the wrong year end is rejected at '
           'transmission, so that date is confirmed before anything is '
           'prepared.'])],
  excerpt='A numbered Nova Scotia corporation files like any other. The number '
          'is the legal name. ' + FEE + '.'),

 dict(
  slug='inactive-holding-corporation-t2-filing-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='inactive-holding-corporation-t2-filing',
  title='Inactive Holding Corporation T2 Filing in Nova Scotia',
  keyword='inactive holding corporation t2 filing nova scotia',
  national=('/nil-t2-filing-for-holding-corporations/',
            'nil T2 filing for holding corporations'),
  lead_h2='A Holding Corporation That Received Anything Is Not Nil',
  lead=['A Nova Scotia holding corporation that took in rent, interest or '
        'dividends during the year is <strong>not</strong> a nil filer, and '
        'this page says so before anyone pays the wrong fee. Those receipts '
        'are income whatever their size and however little was done to earn '
        'them, so the year is an ordinary T2 handled at gondaliyacpa.ca at '
        + OVERFLOW + ', not at ' + FEE + '.',
        'The word inactive is what causes the confusion. A holding corporation '
        'with no staff, no premises and no trade is inactive in every sense an '
        'owner would use the word, and can be receiving money the entire time.'],
  extra=[('The Narrow Case Where It Genuinely Is Nil',
          ['It exists and it is narrower than owners expect: shares that paid '
           'no dividend in the year, a property that stood empty and was not '
           'let, a loan on which no interest was charged or credited. A '
           'holding corporation whose assets produced nothing at all has a '
           'year with no income in it, and that year is ' + FEE + '.',
           'One interest credit on a savings account ends it. The size of the '
           'credit does not come into the test.']),
         ('Checked Before Any Work Starts',
          ['Every year is tested against that line before preparation begins, '
           'which keeps a holding corporation out of the wrong fee instead of '
           'discovering it afterwards. An owner who has been told that a quiet '
           'holding year is nil has been told something that is true only part '
           'of the time.',
           ONE_RETURN])],
  excerpt='A Nova Scotia holding corporation receiving rent, interest or '
          'dividends is not a nil filer. The narrow case where it is.'),

 dict(
  slug='nil-t2-filing-deadline-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-deadline',
  title='Nil T2 Filing Deadline in Nova Scotia',
  keyword='nil t2 filing deadline nova scotia',
  national=('/deadlines/', 'nil T2 filing deadlines'),
  lead_h2='Six Months After Your Own Year End',
  lead=['A Nova Scotia corporation&rsquo;s T2 is due six months after its own '
        'fiscal year-end, which for most corporations is not December 31. A '
        'March 31 year end is due September 30; a July 31 year end is due '
        'January 31. A quiet year carries the same date as a trading one, and '
        'the same fee of ' + FEE + '.',
        ONE_RETURN],
  extra=[('The First Year Is Shorter Than Twelve Months',
          ['A corporation&rsquo;s first tax year runs from the date of '
           'incorporation to its first year end, so it is short, and its '
           'deadline is still measured six months from that year end. A short '
           'first year is one whole tax year for filing purposes: one return '
           'and one fee, not a part charge.']),
         ('What Does Not Move the Date',
          ['Not a nil year, not a numbered company, not a shareholder living '
           'outside Canada, and not several years being prepared in one run. '
           'Each year keeps the date measured from its own year end.',
           'The Nova Scotia annual return is not this date either. It is a '
           'registry filing on its own schedule, it carries no tax, and it is '
           'not covered by this fee.'])],
  excerpt='A Nova Scotia T2 is due six months after the corporation&rsquo;s '
          'own fiscal year-end, whatever month that is. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-for-non-resident-owned-corporations-nova-scotia',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-for-non-resident-owned-corporations',
  title='Nil T2 Filing for Non-Resident-Owned Corporations in Nova Scotia',
  keyword='non-resident owned corporation nil t2 nova scotia',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='The Company Stays on the Nova Scotia Roll Wherever Its Owners Live',
  lead=['Where the shareholders live does not move a Nova Scotia corporation. '
        'It remains on the roll as a Nova Scotia corporation, files a Canadian '
        'T2 within six months of its fiscal year-end every year until it is '
        'formally dissolved, and pays ' + FEE + '. The whole process runs '
        'online, so there is nothing to post and no need to be in the country '
        'at any point.',
        ONE_RETURN],
  extra=[('Here the Exposure Is Counted in Days',
          [QUAL,
           'That daily figure is what makes a quiet year urgent for a '
           'non-resident-owned corporation in particular. It runs against days '
           'rather than against tax owing, so a year with no income in it '
           'accrues at the same rate as a trading year, and it is the single '
           'largest exposure this kind of dormant company carries.']),
         ('Signing It From Outside Canada',
          ['Form T183CORP is signed by an authorized signing officer through '
           'an access-controlled secure portal before the return is '
           'transmitted. No attendance in Canada is required and no meeting '
           'takes place, and that holds for six outstanding years as readily '
           'as for one.',
           'Who may hold the office of director or signing officer is settled '
           'by the statute the corporation was incorporated under, not by the '
           'return.'])],
  excerpt='Nil T2 filing for a non-resident-owned Nova Scotia corporation, and '
          'the $25.00 a day exposure. ' + FEE + '.'),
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
    b.append('<p>' + NOT_NIL_2_NS + '</p>')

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
        'None. Nova Scotia corporate income tax is reported through the '
        'federal T2 return.',
     # Nova Scotia does charge HST, so unlike British Columbia, Alberta,
     # Saskatchewan and Manitoba the word is correct here. The RATE was not
     # sourced in this pass, so no tax-inclusive total is computed and these
     # two fields stay empty rather than carrying an arithmetic nobody checked.
     # Same open item with Sharad Gondaliya as on the five provinces before it.
     'cnf_price_incl_hst': '', 'cnf_overflow_price_incl_hst': '',
     'cnf_price': FEE, 'cnf_overflow_price': OVERFLOW,
     'cnf_deadline_rule':
        "The T2 is due within six months of the corporation's fiscal year-end, "
        "every year until the corporation is formally dissolved.",
     'cnf_unique_data_block_json': json.dumps(
        JD.unique_block(PLACE_SLUG, PLACE, J['ptype'])),
     'cnf_last_verified_et': s.get('reviewed_iso', ISO),
     'cnf_primary_keyword': s['keyword'],
    }


def _recheck_place_claims():
    """Re-assert Nova Scotia's claims against the CRA table at build time.

    Manitoba's first draft claimed it was the only jurisdiction never to come
    off its peak, which Quebec also managed, and checks of this kind are what
    caught it. A sentence checked once by hand is not checked.
    """
    J_ALL = JD._CRA['jurisdictions']
    ns = J_ALL[PLACE_SLUG]
    c = ns['counts']
    assert c[-1] == 47490 and c[0] == 43740, c

    # "rose in five consecutive years and then came off its peak by 190 in
    # 2023, the first net fall in the six the table covers."
    assert all(c[i] < c[i + 1] for i in range(len(c) - 2)), c
    assert c[-1] - c[-2] == -190, c
    assert ns['peak_year'] == 2022, ns['peak_year']
    deltas = [c[i + 1] - c[i] for i in range(len(c) - 1)]
    assert len([d for d in deltas if d < 0]) == 1, deltas

    # "the largest corporate population in Atlantic Canada, and larger than
    # Newfoundland and Labrador and Prince Edward Island combined."
    ATLANTIC = ('nova-scotia', 'new-brunswick', 'newfoundland-and-labrador',
                'prince-edward-island')
    for k in ATLANTIC:
        assert k in J_ALL, k
    others = [J_ALL[k]['counts'][-1] for k in ATLANTIC if k != PLACE_SLUG]
    assert c[-1] > max(others), (c[-1], others)
    nl = J_ALL['newfoundland-and-labrador']['counts'][-1]
    pe = J_ALL['prince-edward-island']['counts'][-1]
    assert (nl, pe) == (17800, 9220), (nl, pe)
    assert c[-1] > nl + pe, (c[-1], nl + pe)

    # New Brunswick is the Atlantic province nearest Nova Scotia in size, and
    # the docstring quotes its figure, so it is checked rather than recalled.
    assert J_ALL['new-brunswick']['counts'][-1] == 34960, J_ALL['new-brunswick']

    # Nova Scotia reports through the federal T2: no separate provincial
    # return. Only Quebec and Alberta have one, and that pair is the claim
    # ONE_RETURN makes on every page.
    assert PROV_RETURN is None, PROV_RETURN
    assert sorted(JD.OWN_CORPORATE_TAX) == ['alberta', 'quebec'], \
        sorted(JD.OWN_CORPORATE_TAX)

    # Nova Scotia is an HST province, which is why these pages name HST where
    # the four before them must not.
    assert PLACE_SLUG in JD.HST, PLACE_SLUG

    for n in ('47,490', '43,740'):
        assert n in PLACE_PARA, n


if __name__ == '__main__':
    # Nova Scotia is built complete: all twelve of line 304's services in one
    # pass, making it the seventh jurisdiction at 12 of 12.
    N = 12
    _recheck_place_claims()
    assert len(SERVICES) == N, 'Nova Scotia is complete at twelve of twelve'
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
        # Nova Scotia charges HST, so rule 9's place-correct string is the one
        # with HST in it, and the tax-inclusive form stays banned.
        assert '$300.00 plus HST' in c, '%s: price string missing' % s['slug']
        assert 'including HST' not in c, '%s: rule 9 including HST' % s['slug']
        assert 'applicable sales tax' not in c, (
            '%s: names the wrong tax for an HST province' % s['slug'])
        # Hard rule 8's converse: the page must say there is no separate
        # provincial return rather than leave the subject out.
        assert 'reported on the T2 itself' in c, (
            '%s: must state that provincial corporate income tax is reported '
            'on the federal T2' % s['slug'])
        io.open(os.path.join(HERE, s['slug'] + '.html'), 'w',
                encoding='utf-8').write(c)
        print('%-62s %6d bytes   excerpt %d' % (s['slug'], len(c.encode()),
                                                len(s['excerpt'])))

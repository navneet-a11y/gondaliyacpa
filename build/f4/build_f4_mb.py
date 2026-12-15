# -*- coding: utf-8 -*-
"""Family 4 service x place pages for Manitoba: all twelve.

Manitoba is next by corporate population among the eight jurisdictions left
after Saskatchewan closed -- 69,180 assessed corporations for the 2023 tax
year against Nova Scotia's 47,490 -- and it is built complete rather than
opened with five, because Saskatchewan has just been finished the same way.

Design, CSS, section order, schema shape and the not-nil wording are imported
from build_f4_bc and build_f4_qc rather than copied, so the provinces cannot
drift apart.

MANITOBA HAS NO SEPARATE PROVINCIAL RETURN, AND THAT IS THE CLAIM.
Only Quebec and Alberta administer their own corporate income tax. Manitoba
collects its through the federal T2, so the return we file settles both
levels. Plan line 1212 requires this to be stated rather than left out, and
the build asserts the sentence is present on every page.

THE ANGLE, AND WHY IT IS NOT BRITISH COLUMBIA'S OR SASKATCHEWAN'S.
Those two are the other large provinces with no separate return, so Manitoba
had to be written away from both or it would collapse into a placename swap
-- the failure 6(k) sets its 0.60 threshold to catch. British Columbia sits at
the opening end of a corporation's life and Saskatchewan at the closing end.
Manitoba is written from neither end but from the middle: the corporation that
is simply still on the rolls, years after anyone decided anything about it.

That reading comes out of the series rather than being imposed on it.
Manitoba's count rose in all six years the table covers and is at its highest
in the final one, which only Quebec also managed. But its last step up is
+50, against +1,310, +1,480, +2,390 and +1,630 before it: growth that has
flattened at the peak without reversing. A net count that stops rising and
does not fall is a population where arrivals and departures have come into
balance, which is the one shape in the table where both ends of corporate life
are live at once.

A NEAR-MISS WORTH RECORDING. The first draft of this angle said Manitoba was
the only jurisdiction that never came off its peak. Quebec did the same, and
_recheck_place_claims() below rejects that sentence rather than trusting it.
The fact that survived the check is the pair, not the singleton, and the
trajectory paragraph jur_data.py produces already states it as a pair.

WHAT THESE PAGES DO NOT SAY, AND WHY.
companiesoffice.gov.mb.ca and web2.gov.mb.ca were not reachable to be read, so
the Manitoba annual return's due date, its fee, its statutory authority, its
filing route and the point at which the registrar may strike a corporation
appear nowhere. The pages say the annual return exists, is a registry filing
rather than a tax return, carries no tax and is not covered by the fee. Each
of those is true by the nature of a registry filing and none is a figure. The
Alberta and Saskatchewan precedent is that an unsourceable fact is withheld,
not estimated.

PRICE. Manitoba charges GST plus RST, not HST, so the fee reads "$300.00 plus
applicable sales tax per tax year" per Navneet's 2026-11-12 instruction, and
no rate and no tax-inclusive total appears. The build refuses any page
containing "HST" outside the account name "GST/HST".
"""
import io, json, os

from build_f4_bc import NOT_NIL_1, NOT_NIL_2, a, SITE, FORM
from build_f4_qc import CSS           # the 2026-11-12 container fix

import jur_data as JD

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE_SLUG = 'manitoba'
J = JD.BY_SLUG[PLACE_SLUG]
PLACE = J['name']
HUB = SITE + J['hub']
TODAY, ISO = 'December 15, 2026', '2026-12-15'
FEE = JD.fee(PLACE_SLUG)
FEE_TITLE = JD.fee_title(PLACE_SLUG)
OVERFLOW = JD.overflow(PLACE_SLUG)
PROV_RETURN = JD.prov_return(PLACE_SLUG)        # None: no separate return
PLACE_PARA = JD.trajectory(PLACE_SLUG, PLACE)

# British Columbia's not-nil paragraph names an HST overflow price, which is
# the wrong tax here as it is in Saskatchewan. Rewritten from the shared
# string rather than retyped, and asserted clean.
NOT_NIL_2_MB = NOT_NIL_2.replace('$350.00 plus HST per tax year', OVERFLOW)
assert 'HST' not in NOT_NIL_2_MB

QUAL = ('A true nil return carries no percentage late-filing penalty, because '
        'that penalty is a percentage of tax owing and the corporation owes '
        '$0.00. The unfiled year still stays open forever, invites a demand to '
        'file and an arbitrary assessment, blocks a clearance certificate and '
        'dissolution, and costs a non-resident-owned corporation $25.00 per '
        'day up to $2,500.00.')

# Manitoba's counterpart to Quebec's CO-17 block. Worded differently from
# Saskatchewan's deliberately: the fact is shared and mandatory, the sentence
# does not have to be, and 6(k) measures the sentence.
ONE_RETURN = (
 'Manitoba has no corporate income tax return of its own to file. The '
 'provincial tax is collected through the federal T2, so the single return we '
 'prepare discharges both levels at once. The two exceptions in Canada are '
 'Quebec, with its CO-17, and Alberta, with its AT1; a Manitoba corporation '
 'has neither of those sitting behind its T2.')

# The twelve cnf_service terms, verbatim from plan line 304.
SERVICE_SLUGS = (
 'nil-t2-filing', 'catch-up-nil-t2-filing', 'dormant-corporation-filing',
 'final-t2-before-dissolution', 't2-short-filing', 'nil-t2-filing-cost',
 'unfiled-corporate-tax-returns', 'no-activity-corporation-tax-return',
 'numbered-corporation-nil-filing', 'inactive-holding-corporation-t2-filing',
 'nil-t2-filing-deadline', 'nil-t2-filing-for-non-resident-owned-corporations')

SERVICES = [

 dict(
  slug='nil-t2-filing-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing',
  title='Nil T2 Filing in Manitoba',
  keyword='nil t2 filing manitoba',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='The Year Still Has a Return Behind It',
  lead=['Every Manitoba corporation that existed through a tax year owes a T2 '
        'for it, and a year in which nothing happened is reported rather than '
        'skipped. The return is due within six months of the fiscal '
        'year-end, in that year and in each one after it, until the '
        'corporation is formally dissolved. We prepare it, a CPA reviews it, '
        'and we transmit it electronically for ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Makes a Return Nil',
          ['A nil return reports no income and no expenses for the tax year. '
           'The corporation still exists, still holds a Business Number and '
           'still has a year end, so the return is still expected. Filing it '
           'is what keeps the corporation&rsquo;s record with the Canada '
           'Revenue Agency current.']),
         ('Still on the Rolls Is the Common Case Here',
          ['Manitoba&rsquo;s assessed count has risen in every year the table '
           'covers and stands at its highest in the last of them, but its '
           'final step up is 50 corporations against more than 1,600 the year '
           'before. A population that stops growing without falling is one '
           'where corporations are arriving and leaving at about the same '
           'rate, and the ones in the middle of that are the ones nobody has '
           'decided anything about.',
           'Those corporations file every year regardless. The decision to '
           'keep a company or close it changes what happens next; it does not '
           'change what is owed for the year that has already passed.'])],
  excerpt='Nil T2 filing for a Manitoba corporation that existed through the '
          'tax year and did nothing in it. ' + FEE + '.'),

 dict(
  slug='catch-up-nil-t2-filing-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='catch-up-nil-t2-filing',
  title='Catch-Up Nil T2 Filing in Manitoba',
  keyword='catch-up nil t2 filing manitoba',
  national=('/catch-up-nil-t2-filing/', 'catch-up nil T2 filing'),
  lead_h2='Several Years, Prepared in the Order They Happened',
  lead=['Where a Manitoba corporation has more than one quiet year behind it, '
        'the years are filed from the earliest forward rather than all at '
        'once. Each return opens with the closing position of the year before '
        'it, so the sequence is what makes the figures carry correctly. Each '
        'year is its own return at ' + FEE + '.',
        ONE_RETURN],
  extra=[('Why the Earliest Year Goes First',
          ['A corporate return begins where the previous one ended: share '
           'capital as issued, retained earnings brought forward, any '
           'shareholder loan balance, and the closing balance sheet. Filing '
           'the newest year first leaves the older ones without an opening '
           'position and the account without a reconciliation.',
           'It also means the work is not twelve times harder for twelve '
           'years. Once the oldest year is established, each later one opens '
           'from the one before it.']),
         ('Nothing Expires on Its Own',
          ['An unfiled year does not close itself and no number of later '
           'filings closes an earlier one. A corporation that files this year '
           'punctually while four older years stand open still has four open '
           'years.'])],
  excerpt='Several quiet years on a Manitoba corporation, filed earliest year '
          'first so the figures carry. ' + FEE + '.'),

 dict(
  slug='dormant-corporation-filing-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='dormant-corporation-filing',
  title='Dormant Corporation Filing in Manitoba',
  keyword='dormant corporation filing manitoba',
  national=('/dormant-corporation-filing/', 'dormant corporation filing'),
  lead_h2='Dormant Describes the Trading, Not the Obligation',
  lead=['A dormant Manitoba corporation is one that has stopped trading '
        'without being dissolved, and it files a T2 for every year it stays '
        'in that state. There is no dormant status to register with the '
        'Canada Revenue Agency and nothing that pauses the return: the '
        'corporation exists, so the year is reported, at ' + FEE + '.',
        ONE_RETURN],
  extra=[('Dormant Is a Position, Not a Decision',
          ['Most dormant corporations did not become dormant deliberately. '
           'The work stopped, or the contract ended, or the owner took a job, '
           'and the company was left in place because closing it was never '
           'urgent. That is the position Manitoba&rsquo;s flattened count '
           'describes: corporations neither being added nor being wound up, '
           'simply continuing.',
           'A corporation can stay there for years. What it cannot do is stay '
           'there without filing.']),
         ('What Dormancy Does Not Suspend',
          ['The year end still arrives. The six-month date still follows it. '
           'The Business Number stays open until the account is closed, and '
           'the Agency goes on expecting a return for each year the '
           'corporation is on its rolls.'])],
  excerpt='A dormant Manitoba corporation files a T2 for every year it stays '
          'dormant. ' + FEE + '.'),

 dict(
  slug='final-t2-before-dissolution-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='final-t2-before-dissolution',
  title='Final T2 Before Dissolution in Manitoba',
  keyword='final t2 before dissolution manitoba',
  national=('/final-t2-before-dissolution/', 'final T2 before dissolution'),
  lead_h2='The Closing Return Is a Separate Year',
  lead=['Winding up a Manitoba corporation means filing two different things: '
        'every quiet year still outstanding, and then a final T2 covering the '
        'period from the last year end to the dissolution date. The closing '
        'return is due six months after that date like any other, and each '
        'return in the sequence is ' + FEE + '.',
        ONE_RETURN],
  extra=[('The Order Is Fixed by the Certificate',
          ['A clearance certificate is not issued while any tax year is '
           'outstanding, and a dissolution cannot complete without it. So the '
           'outstanding quiet years go in first, the final return goes in '
           'last, and the certificate is requested once everything has been '
           'transmitted.',
           'That order is not a preference. Reversing it leaves the '
           'dissolution waiting on the years that were skipped.']),
         ('Dissolving Does Not Retire the Old Years',
          ['An unfiled year belonging to a corporation that has been struck '
           'or dissolved does not disappear with it. The obligation attached '
           'to the corporation for the year it existed through, and it is '
           'still there afterwards.'])],
  excerpt='The quiet years first, the closing return last, so a Manitoba '
          'dissolution is not held up by a skipped year.'),

 dict(
  slug='t2-short-filing-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='t2-short-filing',
  title='T2 Short Filing in Manitoba',
  keyword='t2 short filing manitoba',
  national=('/t2-short-filing/', 'T2 Short filing'),
  lead_h2='A Shorter Form for the Same Obligation',
  lead=['The T2 Short is a two-page version of the corporate return that the '
        'Canada Revenue Agency permits where a corporation meets all of its '
        'conditions, and many quiet Manitoba corporations do. It satisfies '
        'the same filing obligation as the full return and is filed at the '
        'same fee, ' + FEE + ': the form is shorter, the year is not treated '
        'differently.',
        ONE_RETURN],
  extra=[('Whether It Applies Is Checked, Not Assumed',
          ['The conditions are the Agency&rsquo;s and they are tested against the '
           'year before anything is prepared. A corporation that fails one of '
           'them files the full return instead, at the same figure, and is '
           'told which condition it was.',
           'Using the short form where it is not permitted is a rejected '
           'transmission rather than a saving, which is why the test comes '
           'first.']),
         ('What Does Not Change With the Form',
          ['The due date is the same six months. The Form T183CORP is the '
           'same authorisation. The CRA confirmation arrives the same way, '
           'within 3 business days of transmission. The fee is the same '
           'figure.'])],
  excerpt='The T2 Short for a qualifying Manitoba corporation, at the same '
          'fee and the same date as the full return. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-cost-in-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  cost_h2='What You Pay in Manitoba',
  service='nil-t2-filing-cost',
  title='Nil T2 Filing Cost in Manitoba',
  keyword='nil t2 filing cost manitoba',
  national=('/pricing/nil-t2-filing-cost/', 'nil T2 filing cost'),
  lead_h2='One Figure, Counted Per Tax Year',
  lead=['The fee is ' + FEE + '. Two years is $600.00, three is $900.00 and '
        'five is $1,500.00, each before tax, because the unit being charged '
        'for is the tax year rather than the engagement: every year is its '
        'own return, its own CPA review and its own Form T183CORP. Bringing a '
        'long gap up to date in one sitting does not reduce the figure for '
        'any year in it.',
        'Manitoba charges GST and a provincial retail sales tax rather than a '
        'single harmonised tax, so the fee is quoted before tax and the tax '
        'that applies where your corporation is resident is added at '
        'checkout. There is no second provincial filing fee behind the first '
        'here, which is what a Quebec or Alberta corporation faces.'],
  extra=[('What the Fee Includes',
          ['Everything one quiet tax year needs. The return itself, on the T2 '
           'Short where the corporation qualifies for it. Whichever of GIFI '
           'Schedules 100, 125 and 141 the year requires, Schedule 24 if it '
           'is a first return, Schedule 50 for any shareholder at 10 per cent '
           'or more, and Schedule 8 with loss continuity. Then the Form '
           'T183CORP package, signed once through a secure link, a CPA '
           'review before anything is sent, transmission by a registered '
           'EFILE electronic filer, a corrected transmission if the Agency '
           'rejects the first, and the CRA confirmation by email within 3 '
           'business days.',
           'None of it is priced by how old the year is or how large the '
           'corporation was.']),
         ('What Sits Outside It',
          ['A year that was not nil. Where a year turns out to have had '
           'activity in it, it is identified before anything further is '
           'charged and is handled at gondaliyacpa.ca at ' + OVERFLOW + '.',
           'The Manitoba annual return, which is a registry filing rather '
           'than a tax return, carries no tax, and is not covered by this '
           'fee.',
           ONE_RETURN])],
  excerpt='What a nil T2 costs a Manitoba corporation, counted per tax '
          'year, with no second provincial return behind it.'),

 dict(
  slug='unfiled-corporate-tax-returns-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='unfiled-corporate-tax-returns',
  title='Unfiled Corporate Tax Returns in Manitoba',
  keyword='unfiled corporate tax returns manitoba',
  national=('/catch-up-nil-t2-filing/', 'catch-up nil T2 filing'),
  lead_h2='An Open Year Is a Gap in the Record, Not a Bill',
  lead=['Where a Manitoba corporation owed nothing for a year it did not file, '
        'what is outstanding is the return rather than money. That distinction '
        'is why these years go unnoticed for so long: nothing arrives, nothing '
        'accrues on a nil balance, and the gap only surfaces when somebody '
        'asks the corporation to prove it is current. Each outstanding year is '
        + FEE + '.',
        ONE_RETURN],
  extra=[('What the Gap Stops',
          ['A clearance certificate will not be issued while a year is '
           'outstanding, which stops a dissolution. A buyer&rsquo;s or a lender&rsquo;s '
           'due diligence asks for the filing history and finds the hole. And '
           'the Agency can write to demand the return, which replaces an '
           'indefinite problem with a dated one.',
           QUAL]),
         ('An Estimate Is Worse Than a Nil Return',
          ['Where a demand goes unanswered the Agency may assess the '
           'corporation on figures it works out itself. An estimate raised '
           'for a quiet year is under no obligation to arrive at nil, so a '
           'year that owed nothing can end up assessed as though it owed '
           'something. Filing the real return is what displaces it.'])],
  excerpt='Unfiled years on a Manitoba corporation are a gap in the record '
          'rather than a bill. What that gap stops.'),

 dict(
  slug='no-activity-corporation-tax-return-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='no-activity-corporation-tax-return',
  title='No Activity Corporation Tax Return in Manitoba',
  keyword='no activity corporation tax return manitoba',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='Nothing Came In Is the Test',
  lead=['What makes a Manitoba corporation&rsquo;s year a no-activity year is that '
        'nothing was received into it. Not that the company was idle, not '
        'that nobody worked, and not that it held nothing: a corporation can '
        'own a vehicle, a lease, tools and a bank account through a year with '
        'no activity in it. The balance sheet can be full while the revenue '
        'line reads nil, and the return reports exactly that, at ' + FEE + '.',
        ONE_RETURN],
  extra=[('Receipts End It, Possessions Do Not',
          ['Anything invoiced ends it. So does rent collected, interest '
           'credited to an account, or an asset sold, whatever the amount. '
           'Each of those makes the year an ordinary T2 rather than a nil '
           'one, and each is tested for before the year is prepared.',
           'Paying things out does not end it. Finance instalments, insurance '
           'and fees leaving the account are not activity in this sense, '
           'because the test looks at what reached the corporation.']),
         ('There Is Nothing to Register',
          ['No activity is a description of a year rather than a status a '
           'corporation can be placed into. Nothing is filed to declare it, '
           'nothing is approved, and nothing suspends the return. The year is '
           'simply reported as it was.'])],
  excerpt='What makes a Manitoba corporation&rsquo;s year a no-activity year is '
          'that nothing was received into it. ' + FEE + '.'),

 dict(
  slug='numbered-corporation-nil-filing-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='numbered-corporation-nil-filing',
  title='Numbered Corporation Nil Filing in Manitoba',
  keyword='numbered corporation nil filing manitoba',
  national=('/nil-t2-filing-for-numbered-corporations/',
            'nil T2 filing for numbered corporations'),
  lead_h2='The Number Identifies It and Nothing More',
  lead=['Having a number instead of a name changes how a Manitoba corporation '
        'is referred to and changes nothing about what it files. The return, '
        'the date and the fee are the same, and a numbered company with no '
        'activity in a tax year owes a nil T2 for that year at ' + FEE + '. '
        'Whether anyone ever chose a trading name is not a tax question.',
        ONE_RETURN],
  extra=[('Numbered Companies Sit in the Middle Longest',
          ['A numbered corporation is usually created to hold something or to '
           'stand ready rather than to trade in its own right: a company '
           'behind an operating business, a vehicle for a single contract, or '
           'an incorporation that went ahead of a plan which then changed. '
           'None of those produces a reason to close it, which is why they '
           'accumulate quiet years more than named companies do.',
           'A purpose that never arrived is not an exemption. The first tax '
           'year starts when the corporation starts, not when it first '
           'earns.']),
         ('How Many Years Are Open Is the First Question',
          ['A numbered company that does not trade generates no '
           'correspondence of its own, so the years go by unannounced. '
           'Establishing how many are outstanding is the first piece of work, '
           'and it is settled before anything is prepared or charged for.'])],
  excerpt='A number instead of a name changes nothing a Manitoba corporation '
          'files. ' + FEE + '.'),

 dict(
  slug='inactive-holding-corporation-t2-filing-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='inactive-holding-corporation-t2-filing',
  title='Inactive Holding Corporation T2 Filing in Manitoba',
  keyword='inactive holding corporation t2 filing manitoba',
  national=('/nil-t2-filing-for-holding-corporations/',
            'nil T2 filing for holding corporations'),
  lead_h2='Earning Quietly Is Still Earning',
  lead=['A Manitoba holding corporation that took in rent, interest or '
        'dividends during the year is <strong>not</strong> a nil filer, and '
        'this page exists to say so before anybody pays the wrong fee. '
        'Investment income is income however small it was and however little '
        'anyone did to earn it, so that year is an ordinary T2. It is not '
        'filed at ' + FEE + '; it is handled at gondaliyacpa.ca at '
        + OVERFLOW + ', identified before anything is charged.',
        'Inactive is the word that causes the trouble. A holding corporation '
        'with no staff, no premises and no trade is inactive in every sense '
        'an owner would use, and can be earning the whole time. What settles '
        'the return is receipts, not effort.'],
  extra=[('The Narrow Case Where It Genuinely Is Nil',
          ['It exists and it is smaller than owners expect: shares that paid '
           'no dividend in the year, a property that sat empty and was not '
           'rented, a loan on which no interest was charged or credited. A '
           'holding corporation whose assets produced nothing at all has a '
           'year with no income in it, and that year is a nil return at '
           + FEE + '.',
           'One interest credit on a savings account is enough to take it out '
           'of that case. The size of the credit is irrelevant.']),
         ('Tested Before It Is Prepared',
          ['Every year is checked against that line before any work is done, '
           'which is what keeps a holding corporation out of the wrong fee '
           'rather than discovering it afterwards. An owner told that a quiet '
           'holding year is nil has been told something true only part of the '
           'time.',
           ONE_RETURN])],
  excerpt='A Manitoba holding corporation taking in rent, interest or '
          'dividends is not a nil filer. The narrow case where it is.'),

 dict(
  slug='nil-t2-filing-deadline-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-deadline',
  title='Nil T2 Filing Deadline in Manitoba',
  keyword='nil t2 filing deadline manitoba',
  national=('/deadlines/', 'nil T2 filing deadlines'),
  lead_h2='Your Year End Sets the Date, Not the Calendar',
  lead=['The date a Manitoba corporation&rsquo;s T2 is due is six months after its '
        'own fiscal year-end, which for most corporations is not December. A '
        'May 31 year end is due on November 30; an October 31 year end is due '
        'on April 30. A quiet year carries the same date as a trading one and '
        'the same fee, ' + FEE + '.',
        ONE_RETURN],
  extra=[('The First Year Is Not Twelve Months',
          ['A corporation&rsquo;s first tax year runs from the date of '
           'incorporation to its first year end, so it is shorter than a full '
           'year, and its date is still measured six months from that year '
           'end. A short first year is one complete tax year for filing '
           'purposes: one return, one fee, not a part charge.']),
         ('What Does Not Move the Date',
          ['Not a quiet year, not a numbered company, not an owner living '
           'outside Canada, and not several years being filed together. Each '
           'year keeps its own date measured from its own year end.',
           'The Manitoba annual return is not this date. It is a registry '
           'filing on its own schedule, it carries no tax, and it is not '
           'covered by this fee.'])],
  excerpt='A Manitoba T2 is due six months after the corporation&rsquo;s own '
          'fiscal year-end, whatever month that is. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-for-non-resident-owned-corporations-manitoba',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-for-non-resident-owned-corporations',
  title='Nil T2 Filing for Non-Resident-Owned Corporations in Manitoba',
  keyword='non-resident owned corporation nil t2 manitoba',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='The Corporation Is Here Even If the Owner Is Not',
  lead=['Residence of the shareholders does not relocate a Manitoba '
        'corporation. It files a Canadian T2 within six months of its fiscal '
        'year-end, every year, until it is formally dissolved, and the fee is '
        + FEE + '. The entire process is completed online, so there is '
        'nothing to post and no need to be in the country at any stage.',
        ONE_RETURN],
  extra=[('A Late Year Is Counted in Days Here',
          [QUAL,
           'That daily amount is what makes a quiet year urgent for a '
           'non-resident-owned corporation specifically. It is measured '
           'against days rather than against tax owing, so a year with no '
           'income in it accrues it at the same rate as a trading year, and '
           'it is the largest single exposure this kind of dormant '
           'corporation carries.']),
         ('Authorising It From Abroad',
          ['Form T183CORP is signed by an authorized signing officer before '
           'the return is transmitted, through an access-controlled secure '
           'portal. No attendance in Canada is required and no meeting takes '
           'place, and that is as true of six outstanding years as of one.',
           'Who may hold the office of director or signing officer is settled '
           'by the statute the corporation was incorporated under rather than '
           'by the return.'])],
  excerpt='Nil T2 filing for a non-resident-owned Manitoba corporation, and '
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
    b.append('<p>' + NOT_NIL_2_MB + '</p>')

    b.append('<h2>How ' + s['title'] + ' Works</h2>')
    b.append('<ol><li>Type your corporation name. We fill the Business Number '
             'and incorporation date.</li><li>Pick the tax years to file and '
             'confirm the corporation had no activity in each of them.</li>'
             '<li>Complete the attestation and identity check, then pay '
             '$300.00 plus applicable sales tax per tax year.</li><li>Sign '
             'Form T183CORP. We transmit your return electronically.</li></ol>')
    b.append('<p>Your CRA confirmation is emailed within 3 business days. '
             'Business days are Monday to Friday and exclude ' + PLACE
             + ' statutory holidays.</p>')

    b.append('<h2>' + s.get('cost_h2', s['title'].replace(' in ' + PLACE, '')
                            + ' Cost in ' + PLACE) + '</h2>')
    b.append('<p>' + FEE + '. Each tax year is a separate return and carries '
             'the same fee. The sales tax that applies where your corporation '
             'is resident is added at checkout. See the full '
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
        'None. Manitoba corporate income tax is collected through the '
        'federal T2 return.',
     # Manitoba charges GST plus RST, so an HST-inclusive figure would name
     # the wrong tax. Left empty rather than filled with a figure that is
     # wrong; the schema gap is open with Sharad Gondaliya.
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
    """Re-assert Manitoba's claims against the CRA table at build time.

    The first draft of this file's angle said Manitoba was the only
    jurisdiction that had not come off its peak. Quebec did the same, so that
    sentence was false and these checks are what caught it. A sentence checked
    once by hand is not checked.
    """
    TERR = {'yukon', 'northwest-territories', 'nunavut'}
    J_ALL = JD._CRA['jurisdictions']
    prov = {k: v for k, v in J_ALL.items() if k not in TERR}
    mb = prov[PLACE_SLUG]
    assert mb['counts'][-1] == 69180 and mb['counts'][0] == 62320, mb

    # "its count rose in all six years" -- monotonic non-decreasing.
    c = mb['counts']
    assert all(c[i] <= c[i + 1] for i in range(len(c) - 1)), c

    # "and is at its highest in the final one, which only Quebec also
    # managed." NOT "the only one": Quebec peaked in 2023 too. The pair is
    # the claim, across every jurisdiction and not only the provinces.
    at_peak_last = sorted(k for k, v in J_ALL.items()
                          if v['peak_year'] == v['years'][-1])
    assert at_peak_last == ['manitoba', 'quebec'], at_peak_last

    # "its last step up is +50, against +1,310, +1,480, +2,390 and +1,630"
    deltas = [c[i + 1] - c[i] for i in range(len(c) - 1)]
    assert deltas == [1310, 1480, 2390, 1630, 50], deltas
    # and that the final step really is the smallest of them, which is what
    # "flattened at the peak" rests on.
    assert deltas[-1] == min(deltas), deltas

    # Quebec's own final step, used to say Manitoba's flattening is its own
    # rather than something both shared.
    q = J_ALL['quebec']['counts']
    assert q[-1] - q[-2] == 2230, q

    # Manitoba reports through the federal T2: no separate provincial return.
    assert PROV_RETURN is None, PROV_RETURN

    for n in ('69,180', '62,320'):
        assert n in PLACE_PARA, n


if __name__ == '__main__':
    # Manitoba is built complete: all twelve of line 304's services in one
    # pass, making it the sixth jurisdiction at 12 of 12.
    N = 12
    _recheck_place_claims()
    assert len(SERVICES) == N, 'Manitoba is complete at twelve of twelve'
    assert len({s['slug'] for s in SERVICES}) == N
    assert len({s['service'] for s in SERVICES}) == N, 'one page per cnf_service'
    assert len({s['keyword'] for s in SERVICES}) == N, 'line 1717: distinct keywords'
    assert len({s['title'] for s in SERVICES}) == N, 'line 1717: distinct H1s'
    firsts = {s['lead'][0][:120] for s in SERVICES}
    assert len(firsts) == N, 'line 1717: the first 120 words must differ'
    # Every service slug must be one of the twelve line 304 fixes.
    assert set(s['service'] for s in SERVICES) <= set(SERVICE_SLUGS), (
        'service slugs do not match line 304: %s'
        % sorted({s['service'] for s in SERVICES} - set(SERVICE_SLUGS)))
    for s in SERVICES:
        c = build(s)
        assert 'T183' not in c or 'T183CORP' in c, '%s: bare T183' % s['slug']
        # Manitoba charges no HST. "GST/HST" is the name of the CRA account
        # and is not a price claim, so it is removed before the test.
        assert 'HST' not in c.replace('GST/HST', ''), '%s: names HST' % s['slug']
        # Hard rule 8's converse: the page must say there is no separate
        # provincial return rather than leave the subject out.
        assert 'collected through the federal T2' in c, (
            '%s: must state that provincial corporate income tax is collected '
            'through the federal T2' % s['slug'])
        io.open(os.path.join(HERE, s['slug'] + '.html'), 'w',
                encoding='utf-8').write(c)
        print('%-46s %6d bytes   excerpt %d' % (s['slug'], len(c.encode()),
                                                len(s['excerpt'])))

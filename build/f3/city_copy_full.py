"""Whole-string per-city copy for Family 3 city hubs, keyed by widget slot.

WHY THIS EXISTS ALONGSIDE city_copy.py
--------------------------------------
city_copy.py holds (old, new) substring pairs applied to the DEFAULT wording
that build_cityhub.py composes from the supplied Elementor export. That export
is not in this repository (see the 2026-12-02 entry in docs/decisions.md for
the same problem in Family 1), so build_cityhub.py can no longer compose a
city from source and the pair mechanism has nothing to rewrite.

A city built after that point is produced instead by substituting its copy into
a SIBLING's already-built template, slot by slot, which is sound because every
city hub is the same composition with different strings, and because genops.py
addresses widgets by type and index -- so a slot-for-slot replacement keeps the
op mapping exactly as it was for Toronto, Mississauga, Brampton and Ottawa.

city_from_sibling.py does the substitution and asserts that nothing of the
sibling's own place survives anywhere in the output.

SLOT NAMES
----------
They are genops.py's own addressing, so an op list can be read against this
file directly: head[n] is the nth heading, te[n] the nth text-editor, ekh[n]
the nth elementskit-heading, eicon[n] the nth elementskit-icon-box (the twelve
Family 4 service cards, in SERVICES order), eib[n] the nth
elementskit-image-box (the six fee cards), ib[n] the nth image-box (ib[0] is
the hero proof cell and is NOT written here, ib[1..4] are the four steps),
faq is the whole FAQ html.

WHAT NEVER VARIES, because it is fact or a hard rule: the price wording
($300.00 plus HST per tax year), "registered EFILE electronic filer",
T183CORP, the "is not nil" sentence, the 3-business-day confirmation window,
Firm Registration 61330051, and the fee-does-not-cover block with its Ontario
annual return and $350.00 plus applicable sales tax overflow sentences. Those
slots are left out here and inherited from the sibling unchanged.

LOCAL DATA, plan line 1211
--------------------------
te[5] carries the corporation count and its pull date in the visible caption.
The figures come from build/f3/pull_corp_counts.py, run 2026-12-09:

  Markham  13,687  (literal 13,273 + Unionville 414)
  Vaughan  11,886  (literal 6,459 + Woodbridge, Maple, Concord, Kleinburg)
  Hamilton 10,182  (literal 7,366 + Stoney Creek, Ancaster, Waterdown,
                    Dundas, Flamborough)

Thornhill's 2,980 rows are counted for NEITHER Markham nor Vaughan: the
community straddles the boundary between them and the bulk file records only a
city name, so there is no way to resolve which municipality a registered
office sits in. Both captions say so, because a reader who re-runs the pull
would otherwise get a different number.
"""

A = '’'   # the curly apostrophe the live pages use

SRC = ('Source: Corporations Canada open data, active CBCA corporations file, '
       'registered-office city and province fields. Pulled December 9, 2026.')
SPLIT = ('Thornhill is counted for neither city: it sits in both Markham and '
         'Vaughan and the file records only a city name.')


def P(*p):
    return ''.join('<p>%s</p>' % x for x in p)


# --------------------------------------------------------------- MARKHAM ---
# Angle: the corporation whose owner is on somebody else's payroll. Markham
# is the densest contractor market left unbuilt, and the live four do not
# cover this case: Toronto is definitional, Mississauga is the company that
# never started, Brampton is catching up, Ottawa is the intermittent year.
# Here the company is idle because the person behind it is employed.
MARKHAM = {
 'name': 'Markham',
 'head[0]': 'Nil T2 Filing in Markham',
 'te[0]': P('Your corporation can sit idle for a whole year while you draw a '
            'salary somewhere else. That year is still filed, at one flat fee.'),

 'ekh[0].title': 'Nil T2 Filing in Markham While You Are on a Payroll',
 'ekh[0].extra': P(
   'A large number of Markham corporations spend a tax year doing nothing at '
   'all while the person who owns them works for someone else. A contract '
   'ended, a permanent job came up, and the company stayed on the register '
   'because it may be wanted again. The salary is paid to you. The company '
   'itself has an empty year.',
   'An empty year is still a filing year. Your employment income belongs on '
   'your personal return and never touches the corporation, so the company '
   'files its own T2 reporting nil and the two are dealt with separately. '
   'Nothing about being employed removes the obligation, and nothing about it '
   'makes the year active either.'),

 'head[1]': 'A Salary Is Not Its Revenue',
 'te[2]': P('Wages paid to you by an employer never pass through the '
            'corporation, so its year can still be nil.'),
 'head[2]': 'On the Register, Owing a Return',
 'te[3]': P('A company that exists owes a T2 for the year, at $300.00 plus '
            'HST per tax year.'),
 'head[3]': 'Tested Before It Is Billed',
 'te[4]': P('The company year is checked against the nil test first, then the '
            'T183CORP goes out to sign.'),

 'head[4]': 'Federal Corporations Registered in Markham',
 'te[5]': P('Markham is the registered office of 13,687 active federal '
            'business corporations, the former village of Unionville '
            'included.',
            SRC + ' ' + SPLIT),

 'ekh[1]': 'What We File for Markham Corporations',
 'eicon': [
  ('Nil T2 Filing in Markham',
   'One tax year in which the company itself earned nothing.'),
  ('Catch-Up Nil T2 Filing in Markham',
   'Several employed years at once, filed in date order.'),
  ('Dormant Corporation Filing in Markham',
   'The company is parked while you are working elsewhere.'),
  ('Final T2 Before Dissolution in Markham',
   'For closing the company once you know you will not go back to it.'),
  ('T2 Short Filing in Markham',
   'The two-page return, where every CRA condition for it is met.'),
  ('Nil T2 Filing Cost in Markham',
   'The fee, and which years it does and does not apply to.'),
  ('Unfiled Corporate Tax Returns in Markham',
   'Years that went by while your attention was on the day job.'),
  ('No Activity Corporation Tax Return in Markham',
   'Nothing invoiced, nothing claimed and nothing banked by the company.'),
  ('Numbered Corporation Nil Filing in Markham',
   'A numbered company kept in reserve between contracts.'),
  ('Inactive Holding Corporation T2 Filing in Markham',
   'Interest, rent or dividends put the year outside nil.'),
  ('Nil T2 Filing Deadline in Markham',
   'Six months from the company year end, whichever month that is.'),
  ('Non-Resident Owned Corporations in Markham',
   'Where the shareholders are outside Canada.'),
 ],

 'ekh[2]': 'What the Fee Includes',
 'eib': [
  ('The Company Year Is Tested First',
   'A CPA Ontario registered firm, Firm Registration 61330051, confirms the '
   'year qualifies before anything is prepared.'),
  ('Sent, Not Posted',
   'As a registered EFILE electronic filer we transmit the return to the CRA '
   'with no paper involved.'),
  ('One Fee for One Year',
   '$300.00 plus HST per tax year, fixed before any work starts.'),
  ('Authorised on Screen',
   'A T183CORP covers one tax year and is signed from any device.'),
  ('Confirmation in Writing',
   'The CRA confirmation is emailed within 3 business days of transmission.'),
  ('Told Early Where It Does Not Qualify',
   'Investment income, rent, or dividends received or paid mean the year is '
   'not nil. You hear that before any further charge.'),
 ],

 'te[6]': P('How it runs'),
 'head[5]': 'From a Corporation Number to a Filed Year',
 'te[7]': P('Four steps, none of them in person. Your employment income stays '
            'on your personal return throughout and never enters the '
            'company' + A + 's.'),
 'ib': [
  ('Send the Details',
   'Corporation number, year end, and which years the company was idle.'),
  ('A CPA Tests the Year',
   'The company year is measured against the nil test, then prepared.'),
  ('Sign the T183CORP',
   'One form for that tax year, signed on screen.'),
  ('Transmitted to the CRA',
   'Sent electronically, with confirmation emailed within 3 business days.'),
 ],

 'te[8]': P('The fee'),
 'head[6]': 'What an Idle Year Costs in Markham',
 'te[9]': P('$300.00 plus HST per tax year covers the test, the preparation, '
            'the CPA review, the T183CORP and transmission to the Canada '
            'Revenue Agency. A year in which the company itself took money in '
            'is not filed under it and is not charged for under it.'),

 'head[8]': 'File the year your Markham company stood still',
 'head[9]': 'Markham Nil T2 Filing: What People Ask',
 'faq': [
  ('I was on a T4 all year. Does the corporation still file?',
   'Yes. The company reached its own year end and owes a return for it. Your '
   'salary is reported on your personal return and has no bearing on the '
   'company' + A + 's own filing. '
   '<a href="https://corpnilfilingfor300.ca/no-activity-corporation-tax-return-markham/">'
   'What no activity means</a>.'),
  ('Does my salary count as revenue for the company?',
   'No. It is paid by your employer to you, so it never reaches the '
   'corporation and does not make the company year active.'),
  ('The company invoiced one contract in March, then nothing. Is that nil?',
   'No. One invoice is revenue, so that year is an ordinary T2. The years on '
   'either side of it may still be nil, and each is judged separately.'),
  ('Three years went by while I was employed. All three?',
   'Yes, one return each, prepared from the earliest year forward at $300.00 '
   'plus HST per tax year. '
   '<a href="https://corpnilfilingfor300.ca/catch-up-nil-t2-filing-markham/">'
   'Catch-up filing</a>.'),
  ('Should I dissolve it instead of filing?',
   'That is your decision to make. If you do dissolve, a final T2 covering '
   'the period up to dissolution is due six months after that date, and the '
   'earlier years still have to be filed first. '
   '<a href="https://corpnilfilingfor300.ca/final-t2-before-dissolution-markham/">'
   'Final T2 before dissolution</a>.'),
  ('The year end is June 30. What is the date?',
   'December 31. It is six months after the company' + A + 's own year end, '
   'not a fixed date in the calendar. '
   '<a href="https://corpnilfilingfor300.ca/nil-t2-filing-deadline-markham/">'
   'Work out your date</a>.'),
  ('What do I actually sign?',
   'A T183CORP for each tax year, on screen, which authorises the electronic '
   'transmission. Nothing is printed. '
   '<a href="https://corpnilfilingfor300.ca/guides/t183corp-signing-and-transmission/">'
   'How signing works</a>.'),
  ('There is still money in the company account. Does that matter?',
   'Holding a balance is not activity. Interest credited on it is, and that '
   'takes the year out of nil. '
   '<a href="https://corpnilfilingfor300.ca/inactive-holding-corporation-t2-filing-markham/">'
   'Holding corporations</a>.'),
  ('Is the Ontario annual return part of this?',
   'No. That is a registry filing rather than a tax return, with its own form '
   'and its own date. We look at whether yours is behind and say so. '
   '<a href="https://corpnilfilingfor300.ca/tools/ontario-annual-return-due-date-calculator/">'
   'Check your date</a>.'),
  ('I have left Canada but kept the company. Can it still be filed?',
   'Yes. Where you live changes nothing about how the return is prepared or '
   'sent, and no document has to reach a Canadian address. '
   '<a href="https://corpnilfilingfor300.ca/nil-t2-filing-for-non-resident-owned-corporations-markham/">'
   'Non-resident owned corporations</a>.'),
 ],
}


# --------------------------------------------------------------- VAUGHAN ---
# Angle: the corporation that still owns things. Woodbridge and Concord are
# industrial, and the case that distinguishes Vaughan from the other hubs is
# the company with equipment on the books and nothing coming in. Owning is
# not activity; selling or renting out is.
VAUGHAN = {
 'name': 'Vaughan',
 'head[0]': 'Nil T2 Filing in Vaughan',
 'te[0]': P('A van, a unit and a yard of equipment do not make a tax year '
            'active. The quiet year is filed at one flat fee.'),

 'ekh[0].title': 'Nil T2 Filing in Vaughan With the Equipment Still on the Books',
 'ekh[0].extra': P(
   'A Vaughan corporation can own a van, a trailer, racking and a leased unit '
   'in Concord and still reach a year end with nothing in it. The work '
   'stopped, or never started, but the assets stayed where they were and the '
   'finance against them kept being paid.',
   'What the company owns is not the test. What reaches it is. The year stops '
   'being nil the moment a machine is sold, a trailer is rented to somebody '
   'else, or any money at all comes in. Until that happens the return reports '
   'nil revenue and a balance sheet that is far from empty, and both sit in '
   'the same T2.'),

 'head[1]': 'Assets Are Not Activity',
 'te[2]': P('Equipment on the books does not turn a quiet year into a trading '
            'year.'),
 'head[2]': 'Selling One Ends It',
 'te[3]': P('A machine sold or hired out is income, and the year becomes an '
            'ordinary T2 rather than a nil one.'),
 'head[3]': 'The Classes Keep Running',
 'te[4]': P('Capital cost allowance carries forward whether the equipment '
            'worked that year or stood still.'),

 'head[4]': 'Federal Corporations Registered in Vaughan',
 'te[5]': P('Vaughan is the registered office of 11,886 active federal '
            'business corporations, counting Woodbridge, Maple, Concord and '
            'Kleinburg, which became the Town of Vaughan in 1971.',
            SRC + ' ' + SPLIT),

 'ekh[1]': 'What We File for Vaughan Corporations',
 'eicon': [
  ('Nil T2 Filing in Vaughan',
   'A year with assets on the books and no money through the door.'),
  ('Catch-Up Nil T2 Filing in Vaughan',
   'Several idle years, with the equipment figures carried year to year.'),
  ('Dormant Corporation Filing in Vaughan',
   'The yard is quiet, the company and its returns are not finished.'),
  ('Final T2 Before Dissolution in Vaughan',
   'The closing return, six months from the dissolution date.'),
  ('T2 Short Filing in Vaughan',
   'The short form, where the CRA conditions for using it are all met.'),
  ('Nil T2 Filing Cost in Vaughan',
   'One figure per year, whatever the equipment is worth.'),
  ('Unfiled Corporate Tax Returns in Vaughan',
   'Years already past their date and still open.'),
  ('No Activity Corporation Tax Return in Vaughan',
   'No jobs, no invoices, no payroll, and a return due all the same.'),
  ('Numbered Corporation Nil Filing in Vaughan',
   'A numbered company holding the plant between contracts.'),
  ('Inactive Holding Corporation T2 Filing in Vaughan',
   'Rent on a unit, interest or dividends take the year out of nil.'),
  ('Nil T2 Filing Deadline in Vaughan',
   'Six months after the year end, with the assets standing still.'),
  ('Non-Resident Owned Corporations in Vaughan',
   'Where the owners are outside Canada.'),
 ],

 'ekh[2]': 'Inside the Fee',
 'eib': [
  ('Checked Before Anything Is Prepared',
   'A CPA Ontario registered firm, Firm Registration 61330051, confirms the '
   'year qualifies first.'),
  ('Filed Electronically',
   'As a registered EFILE electronic filer we transmit straight to the CRA.'),
  ('A Flat Figure Per Year',
   '$300.00 plus HST per tax year, settled at the start, with no hourly '
   'billing.'),
  ('One T183CORP Per Year',
   'You sign it on screen, and nothing has to be printed or posted.'),
  ('CRA Confirmation Emailed',
   'Within 3 business days of the return being transmitted.'),
  ('A Disposal Is Flagged',
   'Equipment sold, traded in or rented out makes the year not nil, and you '
   'are told before any further charge.'),
 ],

 'te[6]': P('The sequence'),
 'head[5]': 'How a Quiet Year With Equipment Is Filed',
 'te[7]': P('Four steps. Most of the work is in the asset figures, because a '
            'nil year with equipment still reports a full balance sheet.'),
 'ib': [
  ('Tell Us the Year',
   'Corporation number, year end, and what the company owned through it.'),
  ('The Figures Are Built',
   'Equipment at cost, the finance against it, and the year tested for nil.'),
  ('You Authorise It',
   'A T183CORP for that year, signed on screen.'),
  ('It Reaches the CRA',
   'Transmitted electronically, confirmation emailed within 3 business days.'),
 ],

 'te[8]': P('The fee'),
 'head[6]': 'What a Quiet Year Costs in Vaughan',
 'te[9]': P('$300.00 plus HST per tax year, whatever the equipment cost. The '
            'fee covers the nil test, the preparation and the CPA review, the '
            'T183CORP, and transmission to the Canada Revenue Agency. A year '
            'with a sale or a rental in it is not nil and is not filed under '
            'it.'),

 'head[8]': 'File the quiet year on your Vaughan corporation',
 'head[9]': 'Questions From Vaughan Owners',
 'faq': [
  ('The company owns a van and a trailer. Can the year still be nil?',
   'Yes. Owning them is not activity. They appear on the balance sheet and in '
   'the capital cost allowance schedule, and the revenue line reads nil. '
   '<a href="https://corpnilfilingfor300.ca/no-activity-corporation-tax-return-vaughan/">'
   'What no activity means</a>.'),
  ('We sold a machine during the year. Does that change it?',
   'Yes. A disposal is reported and the year becomes an ordinary T2 rather '
   'than a nil one, whether it sold at a gain or a loss.'),
  ('A trailer was hired out to another contractor for two weeks. Nil?',
   'No. Rent received is income, so that year is a full return. '
   '<a href="https://corpnilfilingfor300.ca/inactive-holding-corporation-t2-filing-vaughan/">'
   'Holding corporations</a>.'),
  ('Does the equipment still depreciate in a year with no work?',
   'The capital cost allowance classes carry forward regardless, which is why '
   'the figures at one year end have to open the next one.'),
  ('We paid the finance on the van all year. Is that an expense?',
   'Payments going out do not make a year active; only money coming in does. '
   'The outstanding balance is reported on the balance sheet.'),
  ('Four idle years, and the equipment changed over that time. Still one fee '
   'each?',
   'Yes, $300.00 plus HST per tax year, prepared from the earliest year '
   'forward so the asset figures carry correctly. '
   '<a href="https://corpnilfilingfor300.ca/catch-up-nil-t2-filing-vaughan/">'
   'Catch-up filing</a>.'),
  ('What is the date when the year end is October 31?',
   'April 30. Six months from your own year end, whatever month it falls in. '
   '<a href="https://corpnilfilingfor300.ca/nil-t2-filing-deadline-vaughan/">'
   'Work out your date</a>.'),
  ('How is the return authorised?',
   'By a T183CORP covering that tax year. You sign it on screen, and it is '
   'what permits the return to be transmitted at all. '
   '<a href="https://corpnilfilingfor300.ca/guides/t183corp-signing-and-transmission/">'
   'How signing works</a>.'),
  ('Is the Ontario annual return covered?',
   'No. It goes to the Ontario Business Registry separately, though we tell '
   'you whether yours is outstanding. '
   '<a href="https://corpnilfilingfor300.ca/tools/ontario-annual-return-due-date-calculator/">'
   'Check your date</a>.'),
  ('We want to sell the equipment and close the company. Which order?',
   'The sale lands in its own year and makes that year a full return, so the '
   'quiet years in front of it go in first and the closing return comes last. '
   '<a href="https://corpnilfilingfor300.ca/final-t2-before-dissolution-vaughan/">'
   'Final T2 before dissolution</a>.'),
 ],
}


# -------------------------------------------------------------- HAMILTON ---
# Angle: the corporation being wound up. Dissolution is the strongest
# converting theme on the site -- /guides/final-t2-and-dissolution/ holds 78
# impressions and 3 of its clicks -- and no city hub uses it. The page is
# written for the owner who wants the company closed and has outstanding
# years in the way.
HAMILTON = {
 'name': 'Hamilton',
 'head[0]': 'Nil T2 Filing in Hamilton',
 'te[0]': P('The quiet years have to be filed before the corporation can be '
            'closed. Each of them at one flat fee, online.'),

 'ekh[0].title': 'Nil T2 Filing in Hamilton Before the Corporation Is Closed',
 'ekh[0].extra': P(
   'Most Hamilton corporations that reach us are being wound up rather than '
   'kept. The business stopped some years ago, the returns stopped with it, '
   'and now a clearance certificate is wanted and the outstanding years are '
   'standing in the way of it.',
   'Those years are filed from the earliest forward, each as its own T2 '
   'reporting nil. The closing return is a different thing: it covers the '
   'period up to the dissolution date and is due six months after it. Getting '
   'that order right is what lets the account be closed rather than left '
   'open.'),

 'head[1]': 'An Open Year Blocks the Close',
 'te[2]': P('No clearance certificate is issued while a tax year is still '
            'unfiled.'),
 'head[2]': 'Earliest Year First',
 'te[3]': P('Each quiet year is its own return at $300.00 plus HST per tax '
            'year, in sequence.'),
 'head[3]': 'The Closing Return Is Separate',
 'te[4]': P('The final T2 runs to the dissolution date and is due six months '
            'after it.'),

 'head[4]': 'Federal Corporations Registered in Hamilton',
 'te[5]': P('Hamilton is the registered office of 10,182 active federal '
            'business corporations, counting Stoney Creek, Ancaster, Dundas, '
            'Waterdown and Flamborough, which joined the city in 2001.',
            SRC),

 'ekh[1]': 'What We File for Hamilton Corporations',
 'eicon': [
  ('Nil T2 Filing in Hamilton',
   'One empty year on the way to a clean filing record.'),
  ('Catch-Up Nil T2 Filing in Hamilton',
   'Every outstanding year, from the earliest forward.'),
  ('Dormant Corporation Filing in Hamilton',
   'Trading has stopped and the company has not been dissolved yet.'),
  ('Final T2 Before Dissolution in Hamilton',
   'The closing return, covering the period up to the dissolution date.'),
  ('T2 Short Filing in Hamilton',
   'The two-page return, where the CRA conditions are all satisfied.'),
  ('Nil T2 Filing Cost in Hamilton',
   'What each outstanding year costs to bring current.'),
  ('Unfiled Corporate Tax Returns in Hamilton',
   'The years between the last filing and today.'),
  ('No Activity Corporation Tax Return in Hamilton',
   'Nothing traded since the business stopped, and returns still owed.'),
  ('Numbered Corporation Nil Filing in Hamilton',
   'A numbered company left on the register after the work ended.'),
  ('Inactive Holding Corporation T2 Filing in Hamilton',
   'A company drawing rent, interest or dividends is not nil.'),
  ('Nil T2 Filing Deadline in Hamilton',
   'Six months after each year end, including the years already past.'),
  ('Non-Resident Owned Corporations in Hamilton',
   'Where the shareholders have moved outside Canada.'),
 ],

 'ekh[2]': 'What the Fee Pays For',
 'eib': [
  ('Each Year Tested',
   'A CPA Ontario registered firm, Firm Registration 61330051, confirms every '
   'year that is filed as nil.'),
  ('Transmitted Electronically',
   'We are a registered EFILE electronic filer, so no year goes in on paper.'),
  ('The Same Figure Every Year',
   '$300.00 plus HST per tax year, however long the gap has been.'),
  ('A T183CORP for Each Year',
   'Several outstanding years mean several forms, all signed on screen in one '
   'sitting.'),
  ('Confirmation for Every Year',
   'Each CRA confirmation is emailed within 3 business days of transmission.'),
  ('The Years That Are Not Nil',
   'A year with investment income, rent, or dividends received or paid is not '
   'nil, and you are told which ones before any further charge.'),
 ],

 'te[6]': P('The order'),
 'head[5]': 'The Order the Outstanding Years Go In',
 'te[7]': P('Four steps, and the sequence is the point: the earliest year '
            'first, the closing return last, and the clearance certificate '
            'only once everything is transmitted.'),
 'ib': [
  ('List the Years',
   'Corporation number, year end, and the last year that was filed.'),
  ('Each Year Tested',
   'A CPA checks which years are nil and which are not, then prepares them.'),
  ('Sign for Each Year',
   'One T183CORP per tax year, all of them signed on screen.'),
  ('Every Year Confirmed',
   'Each return is transmitted, with confirmation emailed within 3 business '
   'days.'),
 ],

 'te[8]': P('The fee'),
 'head[6]': 'What Each Outstanding Year Costs in Hamilton',
 'te[9]': P('$300.00 plus HST per tax year, counted per year rather than per '
            'catch-up. The fee covers the nil test, preparation, CPA review, '
            'the T183CORP for that year and transmission to the Canada '
            'Revenue Agency. A year that is not nil goes to '
            'gondaliyacpa.ca instead and is quoted before anything is done.'),

 'head[8]': 'Clear the outstanding years on your Hamilton corporation',
 'head[9]': 'Closing a Hamilton Corporation: Questions We Get',
 'faq': [
  ('The business closed four years ago. How many returns is that?',
   'One for each tax year since the last one filed, including the year the '
   'trading stopped. The obligation runs until the corporation is dissolved, '
   'not until it stops trading. '
   '<a href="https://corpnilfilingfor300.ca/unfiled-corporate-tax-returns-hamilton/">'
   'Unfiled returns</a>.'),
  ('Can I dissolve the company and leave the old years alone?',
   'No. A clearance certificate will not be issued while a year is '
   'outstanding, and the obligation does not disappear with the dissolution. '
   '<a href="https://corpnilfilingfor300.ca/final-t2-before-dissolution-hamilton/">'
   'Final T2 before dissolution</a>.'),
  ('Which year does the final return cover?',
   'The period from the last year end to the dissolution date, and it is due '
   'six months after that date like any other T2.'),
  ('Does it matter which order they are filed in?',
   'Yes. They go in from the earliest forward so each year end opens the next '
   'and the CRA account reconciles year by year. '
   '<a href="https://corpnilfilingfor300.ca/catch-up-nil-t2-filing-hamilton/">'
   'Catch-up filing</a>.'),
  ('Some of those years had a little income. What happens to them?',
   'They are not nil and are not filed under this fee. We say which years '
   'they are, and those move to gondaliyacpa.ca at $350.00 plus HST per year.'),
  ('The CRA has already written demanding returns. Does that change anything?',
   'The years still have to be filed, and the letter sets its own date for '
   'them. Filing is what answers it. '
   '<a href="https://corpnilfilingfor300.ca/blog/cra-demand-to-file-letter/">'
   'What the letter says</a>.'),
  ('How many T183CORP forms will I be signing?',
   'One for each tax year, so five outstanding years means five forms. All of '
   'them can be signed on screen in one sitting. '
   '<a href="https://corpnilfilingfor300.ca/guides/t183corp-signing-and-transmission/">'
   'How signing works</a>.'),
  ('The company still holds a bank account. Should I close it first?',
   'Filing comes first. Interest credited to the account makes a year not '
   'nil, which is one of the things the test picks up. '
   '<a href="https://corpnilfilingfor300.ca/inactive-holding-corporation-t2-filing-hamilton/">'
   'Holding corporations</a>.'),
  ('What about the Ontario annual return for those years?',
   'It is a separate filing with the Ontario Business Registry and is not '
   'part of this service, though we tell you if it is outstanding. '
   '<a href="https://corpnilfilingfor300.ca/tools/ontario-annual-return-due-date-calculator/">'
   'Check your date</a>.'),
  ('How long before the account can actually be closed?',
   'Once every year is transmitted the clearance certificate can be '
   'requested. Each return is confirmed within 3 business days of being sent, '
   'and the certificate is the CRA' + A + 's own step after that. '
   '<a href="https://corpnilfilingfor300.ca/dormant-corporation-filing-hamilton/">'
   'Dormant corporation filing</a>.'),
 ],
}

FULL = {
 'markham':  MARKHAM,
 'vaughan':  VAUGHAN,
 'hamilton': HAMILTON,
}

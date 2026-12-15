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



# Figures for the five cities added 2026-12-15. Same dataset and method as
# SRC, pulled six days later, so the date differs and nothing else does.
SRC15 = ('Source: Corporations Canada open data, active CBCA corporations '
         'file, registered-office city and province fields. Pulled '
         'December 15, 2026.')

# Each of the five was probed for former-municipality rows and every probe
# returned zero (see CITY_DATA in build_cityhub.py), so none of the five
# sentences carries an "including" clause and none needs a split note.

# --------------------------------------------------------- RICHMOND HILL ---
# Angle: the incorporation that was never used. None of the seven live hubs
# takes the company that never traded at all -- Hamilton is winding up,
# Markham is an owner on a payroll, Vaughan has assets, Brampton is missed
# years. Here the first year began at incorporation and nothing ever
# followed it, which is the one case where owners are most certain no return
# is owed.
RICHMOND_HILL = {
 'name': 'Richmond Hill',
 'head[0]': 'Nil T2 Filing in Richmond Hill',
 'te[0]': P('A company that never traded still owes a return for every year '
            'it has existed. Each one at a single flat fee.'),

 'ekh[0].title': 'Nil T2 Filing in Richmond Hill for a Company That Never Started',
 'ekh[0].extra': P(
   'A great many Richmond Hill corporations were set up for something that '
   'did not happen. The name was registered, the minute book was prepared, '
   'perhaps a bank account was opened, and then the plan changed. No invoice '
   'was ever issued and no money ever moved.',
   'The return is owed anyway, and that is the part owners do not expect. A '
   'corporation’s first tax year begins when the corporation begins, not '
   'when it first earns, so a company incorporated three years ago and never '
   'used has three tax years behind it and a return outstanding for each.'),

 'head[1]': 'The Clock Starts at Incorporation',
 'te[2]': P('The first tax year opens the day the corporation exists, not the '
            'day it first takes money.'),
 'head[2]': 'Never Trading Is Still a Year',
 'te[3]': P('A year with nothing in it is a return all the same, and there is '
            'one for every year since.'),
 'head[3]': 'Closing It Does Not Erase Them',
 'te[4]': P('A company that never traded still files the years it existed '
            'through before it can be dissolved.'),

 'head[4]': 'Federal Corporations Registered in Richmond Hill',
 'te[5]': P('Richmond Hill is the registered office of 10,091 active federal '
            'business corporations.', SRC15),

 'ekh[1]': 'What We File for Richmond Hill Corporations',
 'eicon': [
  ('Nil T2 Filing in Richmond Hill',
   'A year the company existed through and did nothing in.'),
  ('Catch-Up Nil T2 Filing in Richmond Hill',
   'Every year since incorporation, prepared in order.'),
  ('Dormant Corporation Filing in Richmond Hill',
   'Never started is not the same as never due.'),
  ('Final T2 Before Dissolution in Richmond Hill',
   'The closing return, six months from the dissolution date.'),
  ('T2 Short Filing in Richmond Hill',
   'The short form, where the CRA conditions for using it are all met.'),
  ('Nil T2 Filing Cost in Richmond Hill',
   'One figure per year, including the year nothing happened.'),
  ('Unfiled Corporate Tax Returns in Richmond Hill',
   'Years already past their date on a company that never traded.'),
  ('No Activity Corporation Tax Return in Richmond Hill',
   'No sales, no payroll, no bank movement, and a return due regardless.'),
  ('Numbered Corporation Nil Filing in Richmond Hill',
   'A numbered company registered and then left alone.'),
  ('Inactive Holding Corporation T2 Filing in Richmond Hill',
   'Interest, rent or dividends take a year out of nil.'),
  ('Nil T2 Filing Deadline in Richmond Hill',
   'Six months after a year end the company may not have noticed.'),
  ('Non-Resident Owned Corporations in Richmond Hill',
   'Where the owners are outside Canada.'),
 ],

 'ekh[2]': 'Inside the Fee',
 'eib': [
  ('The Years Are Established First',
   'A CPA Ontario registered firm, Firm Registration 61330051, works out how '
   'many years are actually open before anything is prepared.'),
  ('Filed Electronically',
   'As a registered EFILE electronic filer we transmit straight to the CRA.'),
  ('A Flat Figure Per Year',
   '$300.00 plus HST per tax year, settled at the start, with no hourly '
   'billing.'),
  ('One T183CORP Per Year',
   'You sign it on screen, and nothing has to be printed or posted.'),
  ('CRA Confirmation Emailed',
   'Within 3 business days of the return being transmitted.'),
  ('A Year That Did Trade Is Flagged',
   'If anything did move in a year, it is not nil, and you are told before '
   'any further charge.'),
 ],

 'te[6]': P('The sequence'),
 'head[5]': 'How a Company That Never Traded Is Brought Up to Date',
 'te[7]': P('Four steps. The first one is the whole job here, because what '
            'has to be established is how many years the company has quietly '
            'accumulated.'),
 'ib': [
  ('Tell Us the Company',
   'Corporation number, the date it was incorporated, and the year end.'),
  ('The Open Years Are Counted',
   'From incorporation forward, and each one tested for nil.'),
  ('You Authorise Each Year',
   'A T183CORP per tax year, signed on screen.'),
  ('They Reach the CRA',
   'Transmitted electronically, confirmation emailed within 3 business days.'),
 ],

 'te[8]': P('The fee'),
 'head[6]': 'What Each Year Costs in Richmond Hill',
 'te[9]': P('$300.00 plus HST per tax year, counted per year rather than per '
            'catch-up. The fee covers the nil test, the preparation and the '
            'CPA review, the T183CORP, and transmission to the Canada Revenue '
            'Agency. A year in which the company did trade is not nil and is '
            'not filed under it.'),

 'head[8]': 'File the years on your Richmond Hill corporation',
 'head[9]': 'Questions From Richmond Hill Owners',
 'faq': [
  ('We incorporated and never used it. Is a return really owed?',
   'Yes, for every tax year since incorporation. The obligation follows the '
   'corporation existing, not the corporation trading. '
   '<a href="https://corpnilfilingfor300.ca/no-activity-corporation-tax-return-richmond-hill/">'
   'What no activity means</a>.'),
  ('The company has never had a bank account. Does that change anything?',
   'No. A corporation with no bank account can still have had tax years, and '
   'each of them is a return.'),
  ('How many years are open on a company incorporated in 2022?',
   'That depends on its year end rather than on the calendar, and working it '
   'out is the first step. '
   '<a href="https://corpnilfilingfor300.ca/tools/unfiled-years-checker/">'
   'Check the open years</a>.'),
  ('Nobody ever told us a year end. Do we have one?',
   'Yes. A year end was set for the corporation whether or not anyone chose '
   'it deliberately, and every return is prepared against it.'),
  ('Can we dissolve it instead of filing the years?',
   'The outstanding years are filed first. A clearance certificate is not '
   'issued while a year is open, and the dissolution waits on the '
   'certificate. '
   '<a href="https://corpnilfilingfor300.ca/final-t2-before-dissolution-richmond-hill/">'
   'Final T2 before dissolution</a>.'),
  ('Three years never used. Is that three fees?',
   'Yes, $300.00 plus HST per tax year, prepared earliest year first so each '
   'closing position opens the next. '
   '<a href="https://corpnilfilingfor300.ca/catch-up-nil-t2-filing-richmond-hill/">'
   'Catch-up filing</a>.'),
  ('We put $100 of share capital in at the start. Is the year still nil?',
   'Share capital issued is not revenue. It is reported on the balance sheet '
   'and the year can still be nil.'),
  ('What is the date when the year end is June 30?',
   'December 31, and it falls six months after the year end rather than six '
   'months after anything the company did. A corporation that never traded '
   'has exactly the same date as one that traded all year. '
   '<a href="https://corpnilfilingfor300.ca/nil-t2-filing-deadline-richmond-hill/">'
   'Work out your date</a>.'),
  ('How is the return authorised?',
   'By a T183CORP for that tax year. A year in which the company did nothing at all still needs its own, signed on screen. '
   '<a href="https://corpnilfilingfor300.ca/guides/t183corp-signing-and-transmission/">'
   'How signing works</a>.'),
  ('Is the Ontario annual return covered?',
   'No. That is a Registry filing rather than a tax one, and a company that never traded owes it all the same. '
   '<a href="https://corpnilfilingfor300.ca/tools/ontario-annual-return-due-date-calculator/">'
   'Check your date</a>.'),
 ],
}


# ---------------------------------------------------------------- OAKVILLE ---
# Angle: the corporation kept on purpose. Hamilton's owners are closing theirs;
# these are the opposite and the distinction matters, because a company held
# deliberately for a future use has an annual cost that owners discover late.
# Nothing here repeats Hamilton's wind-up framing or Richmond Hill's
# never-started one: this company may well trade again.
OAKVILLE = {
 'name': 'Oakville',
 'head[0]': 'Nil T2 Filing in Oakville',
 'te[0]': P('Keeping a company for later has an annual cost, and the return '
            'is most of it. One flat fee per quiet year.'),

 'ekh[0].title': 'Nil T2 Filing in Oakville for a Corporation You Are Keeping',
 'ekh[0].extra': P(
   'Not every quiet corporation is on its way out. A number of Oakville '
   'companies are being held on purpose, because the consulting work may come '
   'back, because the name is worth keeping, or because dissolving and '
   'reincorporating later costs more than standing still.',
   'That is a reasonable decision, and it has a price that is easy to '
   'underestimate. A company kept alive files a return for every year it is '
   'kept, whether or not it does anything, and the years accumulate silently '
   'until something needs the company to be in good standing.'),

 'head[1]': 'Kept Means Filed',
 'te[2]': P('A corporation held for a future use still files for each year it '
            'is held.'),
 'head[2]': 'The Cost Is Annual, Not One-Off',
 'te[3]': P('One return per year is the standing cost of keeping the company '
            'rather than closing it.'),
 'head[3]': 'Good Standing Is Needed Later',
 'te[4]': P('When the company is used again, the years behind it are what a '
            'bank or a buyer asks for first.'),

 'head[4]': 'Federal Corporations Registered in Oakville',
 'te[5]': P('Oakville is the registered office of 10,080 active federal '
            'business corporations.', SRC15),

 'ekh[1]': 'What We File for Oakville Corporations',
 'eicon': [
  ('Nil T2 Filing in Oakville',
   'The annual return on a company being kept rather than used.'),
  ('Catch-Up Nil T2 Filing in Oakville',
   'The quiet years that accumulated while the company waited.'),
  ('Dormant Corporation Filing in Oakville',
   'Dormant on purpose is still dormant to the CRA.'),
  ('Final T2 Before Dissolution in Oakville',
   'If keeping it stops making sense, the closing return.'),
  ('T2 Short Filing in Oakville',
   'The short form, where the CRA conditions for using it are all met.'),
  ('Nil T2 Filing Cost in Oakville',
   'One figure per year, which is the cost of keeping it.'),
  ('Unfiled Corporate Tax Returns in Oakville',
   'Years that slipped by while nothing was happening.'),
  ('No Activity Corporation Tax Return in Oakville',
   'No clients, no payroll, and a return due all the same.'),
  ('Numbered Corporation Nil Filing in Oakville',
   'A numbered company held between pieces of work.'),
  ('Inactive Holding Corporation T2 Filing in Oakville',
   'Interest, rent or dividends take the year out of nil.'),
  ('Nil T2 Filing Deadline in Oakville',
   'Six months after the year end, every year it is kept.'),
  ('Non-Resident Owned Corporations in Oakville',
   'Where the owners are outside Canada.'),
 ],

 'ekh[2]': 'Inside the Fee',
 'eib': [
  ('Each Year Tested',
   'A CPA Ontario registered firm, Firm Registration 61330051, confirms every '
   'year qualifies as nil before it is prepared.'),
  ('Filed Electronically',
   'As a registered EFILE electronic filer we transmit straight to the CRA.'),
  ('A Flat Figure Per Year',
   '$300.00 plus HST per tax year, settled at the start, with no hourly '
   'billing.'),
  ('One T183CORP Per Year',
   'You sign it on screen, and nothing has to be printed or posted.'),
  ('CRA Confirmation Emailed',
   'Within 3 business days of the return being transmitted.'),
  ('A Year That Woke Up Is Flagged',
   'Any work invoiced in a year makes it not nil, and you are told before any '
   'further charge.'),
 ],

 'te[6]': P('The sequence'),
 'head[5]': 'How a Year on a Kept Company Is Filed',
 'te[7]': P('Four steps, and for a company being kept deliberately the useful '
            'part is that it becomes the same four steps every year.'),
 'ib': [
  ('Tell Us the Year',
   'Corporation number, year end, and the last year that was filed.'),
  ('The Year Is Tested',
   'Checked as nil, and the balance sheet carried forward.'),
  ('You Authorise It',
   'A T183CORP for that year, signed on screen.'),
  ('It Reaches the CRA',
   'Transmitted electronically, confirmation emailed within 3 business days.'),
 ],

 'te[8]': P('The fee'),
 'head[6]': 'What a Kept Year Costs in Oakville',
 'te[9]': P('$300.00 plus HST per tax year, which is the annual cost of '
            'keeping the company rather than closing it. The fee covers the '
            'nil test, the preparation and the CPA review, the T183CORP, and '
            'transmission to the Canada Revenue Agency. A year in which the '
            'company traded again is not nil and is not filed under it.'),

 'head[8]': 'File this year on the Oakville company you are keeping',
 'head[9]': 'Questions From Oakville Owners',
 'faq': [
  ('We are keeping the company in case the work returns. Do we file?',
   'Yes, for every year it is kept. Keeping a corporation and using one carry '
   'the same annual filing obligation. '
   '<a href="https://corpnilfilingfor300.ca/dormant-corporation-filing-oakville/">'
   'Dormant corporation filing</a>.'),
  ('Is it cheaper to dissolve and incorporate again later?',
   'That is a judgement about your own plans rather than a tax answer, and it '
   'turns on incorporation costs, the name, and how long the gap is likely to '
   'be. What we can say is what each kept year costs to file.'),
  ('Nothing has happened for five years. Is that five returns?',
   'Yes, $300.00 plus HST per tax year, prepared earliest year first. '
   '<a href="https://corpnilfilingfor300.ca/catch-up-nil-t2-filing-oakville/">'
   'Catch-up filing</a>.'),
  ('The company holds a savings account that pays interest. Still nil?',
   'No, and the amount makes no difference: interest credited to the account '
   'is income, and a corporation earning any takes the year out of nil '
   'entirely. '
   '<a href="https://corpnilfilingfor300.ca/inactive-holding-corporation-t2-filing-oakville/">'
   'Holding corporations</a>.'),
  ('We invoiced one small job in a year we thought was quiet. What then?',
   'That year is not nil. It is identified before anything is charged for it '
   'and handled as an ordinary return.'),
  ('Does filing every year keep the company in good standing?',
   'It keeps the CRA side current. The incorporating registry keeps its own '
   'record and has its own annual filing, which is separate.'),
  ('What is the date when the year end is March 31?',
   'September 30, and then that same date in every year the company is kept. '
   'The recurrence is the part worth putting in a diary, because a dormant '
   'company generates nothing that will remind you. '
   '<a href="https://corpnilfilingfor300.ca/nil-t2-filing-deadline-oakville/">'
   'Work out your date</a>.'),
  ('Can we file several quiet years at once and then keep going annually?',
   'Yes, and that is the usual pattern: the backlog goes in oldest first, '
   'then one return a year after that.'),
  ('How is the return authorised?',
   'By a T183CORP for the year, one for each year the company is kept, signed on screen before anything can be transmitted. '
   '<a href="https://corpnilfilingfor300.ca/guides/t183corp-signing-and-transmission/">'
   'How signing works</a>.'),
  ('Is the Ontario annual return covered?',
   'No. The Registry keeps its own annual filing, so keeping a company alive means keeping two records current and not one. '
   '<a href="https://corpnilfilingfor300.ca/tools/ontario-annual-return-due-date-calculator/">'
   'Check your date</a>.'),
 ],
}


# ------------------------------------------------------------------ OSHAWA ---
# Angle: the corporation that changed hands. A company bought, inherited or
# taken over arrives with a filing history the new owner did not create and
# cannot see, which is a different problem from every live hub: the years are
# someone else's and the obligation is now yours.
OSHAWA = {
 'name': 'Oshawa',
 'head[0]': 'Nil T2 Filing in Oshawa',
 'te[0]': P('A company that changed hands brings its unfiled years with it. '
            'Each of them at one flat fee.'),

 'ekh[0].title': 'Nil T2 Filing in Oshawa for a Corporation That Changed Hands',
 'ekh[0].extra': P(
   'Some Oshawa corporations reach us with a new owner and an old problem. '
   'The company was bought, inherited or taken over from a family '
   'member who had stopped running it, and the quiet years in between were '
   'nobody’s priority at the time.',
   'The obligation does not change hands with the shares, because it never '
   'belonged to the shareholder. It belongs to the corporation, which is the '
   'same corporation it was before the sale, with the same corporation number '
   'and the same open years. Establishing which years those are is the first '
   'piece of work rather than the last.'),

 'head[1]': 'The Corporation Is the Same One',
 'te[2]': P('New shareholders do not create a new corporation, and the open '
            'years stay open.'),
 'head[2]': 'The Years Have to Be Found',
 'te[3]': P('What was filed before the change is often unknown, so the '
            'position is established before anything is prepared.'),
 'head[3]': 'Each Year Opens From the Last',
 'te[4]': P('A return opens with the closing figures of the year before it, '
            'including years filed by somebody else.'),

 'head[4]': 'Federal Corporations Registered in Oshawa',
 'te[5]': P('Oshawa is the registered office of 4,935 active federal business '
            'corporations.', SRC15),

 'ekh[1]': 'What We File for Oshawa Corporations',
 'eicon': [
  ('Nil T2 Filing in Oshawa',
   'A quiet year on a company that has a new owner.'),
  ('Catch-Up Nil T2 Filing in Oshawa',
   'The years that were open when the company changed hands.'),
  ('Dormant Corporation Filing in Oshawa',
   'Inherited and idle is still a filing obligation.'),
  ('Final T2 Before Dissolution in Oshawa',
   'The closing return, six months from the dissolution date.'),
  ('T2 Short Filing in Oshawa',
   'The short form, where the CRA conditions for using it are all met.'),
  ('Nil T2 Filing Cost in Oshawa',
   'One figure per year, including the years you did not cause.'),
  ('Unfiled Corporate Tax Returns in Oshawa',
   'Years left open by a previous owner and still outstanding.'),
  ('No Activity Corporation Tax Return in Oshawa',
   'Nothing trading, nothing invoiced, and a return due regardless.'),
  ('Numbered Corporation Nil Filing in Oshawa',
   'A numbered company taken over and left idle.'),
  ('Inactive Holding Corporation T2 Filing in Oshawa',
   'Rent, interest or dividends take the year out of nil.'),
  ('Nil T2 Filing Deadline in Oshawa',
   'Six months after a year end set before you arrived.'),
  ('Non-Resident Owned Corporations in Oshawa',
   'Where the owners are outside Canada.'),
 ],

 'ekh[2]': 'Inside the Fee',
 'eib': [
  ('The Position Is Established First',
   'A CPA Ontario registered firm, Firm Registration 61330051, works out what '
   'is actually outstanding before anything is prepared.'),
  ('Filed Electronically',
   'As a registered EFILE electronic filer we transmit straight to the CRA.'),
  ('A Flat Figure Per Year',
   '$300.00 plus HST per tax year, settled at the start, with no hourly '
   'billing.'),
  ('One T183CORP Per Year',
   'An officer of the corporation signs for each year, on screen.'),
  ('CRA Confirmation Emailed',
   'Within 3 business days of the return being transmitted.'),
  ('A Year With Trading in It Is Flagged',
   'Any year the previous owner did trade in is not nil, and you are told '
   'before any further charge.'),
 ],

 'te[6]': P('The sequence'),
 'head[5]': 'How an Inherited Backlog Is Worked Through',
 'te[7]': P('Four steps. The first two matter more here than anywhere, '
            'because what was filed before the company changed hands is '
            'usually the unknown.'),
 'ib': [
  ('Tell Us the Company',
   'Corporation number, year end, and what you know of the filing history.'),
  ('The Open Years Are Established',
   'What is outstanding is confirmed, then each year tested for nil.'),
  ('You Authorise Each Year',
   'A T183CORP per tax year, signed on screen by an officer.'),
  ('They Reach the CRA',
   'Transmitted electronically, confirmation emailed within 3 business days.'),
 ],

 'te[8]': P('The fee'),
 'head[6]': 'What Each Outstanding Year Costs in Oshawa',
 'te[9]': P('$300.00 plus HST per tax year, counted per year rather than per '
            'catch-up, and the same figure whoever owned the company when the '
            'year went unfiled. The fee covers the nil test, the preparation '
            'and the CPA review, the T183CORP, and transmission to the Canada '
            'Revenue Agency. A year with trading in it is not nil and is not '
            'filed under it.'),

 'head[8]': 'Clear the inherited years on your Oshawa corporation',
 'head[9]': 'Questions From Oshawa Owners',
 'faq': [
  ('We bought the shares. Are the old unfiled years ours?',
   'They are the corporation’s, and you now control the corporation. The '
   'returns are filed in its name regardless of who held the shares when the '
   'years went by. '
   '<a href="https://corpnilfilingfor300.ca/unfiled-corporate-tax-returns-oshawa/">'
   'Unfiled corporate tax returns</a>.'),
  ('We do not know what the previous owner filed. Where does that start?',
   'With establishing the position. Which years are outstanding is confirmed '
   'before anything is prepared. '
   '<a href="https://corpnilfilingfor300.ca/tools/unfiled-years-checker/">'
   'Check the open years</a>.'),
  ('The company was left to us when a relative died. Same answer?',
   'The same for the corporation’s own returns, yes. The estate’s own '
   'filings are separate from the corporation’s and are not these returns.'),
  ('Can we make the previous owner file them?',
   'That is a question about your purchase agreement rather than about the '
   'return. The corporation’s years stay outstanding until somebody files '
   'them.'),
  ('Six years were open when we took over. Six fees?',
   'Yes. The fee is counted per tax year rather than per backlog, at $300.00 '
   'plus HST per tax year, and it does not matter which owner was in place '
   'when a year went unfiled. '
   '<a href="https://corpnilfilingfor300.ca/catch-up-nil-t2-filing-oshawa/">'
   'Catch-up filing</a>.'),
  ('Who signs the T183CORP for a year before we owned it?',
   'An authorised signing officer of the corporation as it is now. The form '
   'authorises the transmission, and it is signed by whoever holds that '
   'office today.'),
  ('CRA has written to the company about a year we did not cause. Now what?',
   'The demand is answered by filing the year it asks for, and its date is '
   'the one that matters. '
   '<a href="https://corpnilfilingfor300.ca/tools/cra-demand-to-file-deadline-calculator/">'
   'Work out the date</a>.'),
  ('What is the date when the year end is September 30?',
   'March 31. The year end arrived with the corporation rather than being '
   'chosen by you, so the date is read off the company’s own record and is '
   'not something the change of ownership reset. '
   '<a href="https://corpnilfilingfor300.ca/nil-t2-filing-deadline-oshawa/">'
   'Work out your date</a>.'),
  ('Can the year end be changed now that we own it?',
   'Changing a year end is its own request to the CRA and is not part of '
   'filing the outstanding years. The open years are filed against the year '
   'end as it stood.'),
  ('Is the Ontario annual return covered?',
   'No, and it is worth checking: the Registry filing is separate and may have lapsed under the previous owner too. '
   '<a href="https://corpnilfilingfor300.ca/tools/ontario-annual-return-due-date-calculator/">'
   'Check your date</a>.'),
 ],
}


# ------------------------------------------------------------------ GUELPH ---
# Angle: the year end that is not the calendar year. Every other hub assumes
# the owner knows when the year ended; this one is for the companies where
# that is the actual problem -- a first year shorter than twelve months, or a
# year end nobody chose on purpose. It is the one hub about the DATE rather
# than about the activity, which is why it does not collide with Brampton's
# missed years.
GUELPH = {
 'name': 'Guelph',
 'head[0]': 'Nil T2 Filing in Guelph',
 'te[0]': P('A tax year is not always twelve months and rarely ends in '
            'December. The quiet one is filed at a single flat fee.'),

 'ekh[0].title': 'Nil T2 Filing in Guelph When the Year End Is Not December',
 'ekh[0].extra': P(
   'A good number of the Guelph corporations that reach us have missed a '
   'return for a reason that has nothing to do with being inactive. They were '
   'waiting for the end of December, and their tax year had ended in August.',
   'A corporation’s tax year is its own. The first one runs from the date '
   'of incorporation to whatever year end was set, which makes it shorter '
   'than twelve months, and every year after it runs twelve months from '
   'there. The filing date follows that year end and not the calendar, so a '
   'company can be six months late while believing it has four months left.'),

 'head[1]': 'The First Year Is Short',
 'te[2]': P('It runs from incorporation to the first year end, which is '
            'usually less than twelve months.'),
 'head[2]': 'The Date Follows the Year End',
 'te[3]': P('Six months after the corporation’s own year end, in whatever '
            'month that falls.'),
 'head[3]': 'A Short Year Is Still a Year',
 'te[4]': P('Four months of existence is a full tax year for filing purposes '
            'and needs its own return.'),

 'head[4]': 'Federal Corporations Registered in Guelph',
 'te[5]': P('Guelph is the registered office of 2,511 active federal business '
            'corporations.', SRC15),

 'ekh[1]': 'What We File for Guelph Corporations',
 'eicon': [
  ('Nil T2 Filing in Guelph',
   'A quiet year, measured from your year end rather than December.'),
  ('Catch-Up Nil T2 Filing in Guelph',
   'Years that went past while the wrong date was in mind.'),
  ('Dormant Corporation Filing in Guelph',
   'Idle, and still due six months after its own year end.'),
  ('Final T2 Before Dissolution in Guelph',
   'The closing return, which runs to the dissolution date.'),
  ('T2 Short Filing in Guelph',
   'The short form, where the CRA conditions for using it are all met.'),
  ('Nil T2 Filing Cost in Guelph',
   'One figure per tax year, including a short first one.'),
  ('Unfiled Corporate Tax Returns in Guelph',
   'Years already past a date that was not the one expected.'),
  ('No Activity Corporation Tax Return in Guelph',
   'Nothing invoiced, nothing on payroll, and a return still due.'),
  ('Numbered Corporation Nil Filing in Guelph',
   'A numbered company with a year end nobody picked.'),
  ('Inactive Holding Corporation T2 Filing in Guelph',
   'Interest, rent or dividends take the year out of nil.'),
  ('Nil T2 Filing Deadline in Guelph',
   'Worked out from your year end, which is the whole question here.'),
  ('Non-Resident Owned Corporations in Guelph',
   'Where the owners are outside Canada.'),
 ],

 'ekh[2]': 'Inside the Fee',
 'eib': [
  ('The Year End Is Confirmed First',
   'A CPA Ontario registered firm, Firm Registration 61330051, establishes '
   'the year end and the dates before anything is prepared.'),
  ('Filed Electronically',
   'As a registered EFILE electronic filer we transmit straight to the CRA.'),
  ('A Flat Figure Per Year',
   '$300.00 plus HST per tax year, settled at the start, with no hourly '
   'billing.'),
  ('A Short Year Counts as a Year',
   'A first year of a few months is one tax year and one fee, not a part '
   'charge.'),
  ('One T183CORP Per Year',
   'You sign it on screen, and nothing has to be printed or posted.'),
  ('CRA Confirmation Emailed',
   'Within 3 business days of the return being transmitted.'),
 ],

 'te[6]': P('The sequence'),
 'head[5]': 'How the Dates Are Worked Out and the Year Filed',
 'te[7]': P('Four steps, and the first is the one that resolves most of the '
            'confusion, because everything else is measured from it.'),
 'ib': [
  ('Tell Us the Dates',
   'Corporation number, the date of incorporation, and the year end.'),
  ('The Years Are Mapped',
   'The short first year and each full year after it, with their own dates.'),
  ('You Authorise Each Year',
   'A T183CORP per tax year, signed on screen.'),
  ('It Reaches the CRA',
   'Transmitted electronically, confirmation emailed within 3 business days.'),
 ],

 'te[8]': P('The fee'),
 'head[6]': 'What a Quiet Year Costs in Guelph',
 'te[9]': P('$300.00 plus HST per tax year, and a short first year is one tax '
            'year at one fee rather than a part of one. The fee covers the '
            'nil test, the preparation and the CPA review, the T183CORP, and '
            'transmission to the Canada Revenue Agency. A year with activity '
            'in it is not nil and is not filed under it.'),

 'head[8]': 'File the quiet year on your Guelph corporation',
 'head[9]': 'Questions From Guelph Owners',
 'faq': [
  ('Our year end is August 31, not December. When is the return due?',
   'February 28 or 29. Six months after the corporation’s own year end, in '
   'whatever month it falls. '
   '<a href="https://corpnilfilingfor300.ca/nil-t2-filing-deadline-guelph/">'
   'Work out your date</a>.'),
  ('We incorporated in October. Is our first year three months?',
   'It runs from incorporation to your first year end, so it can be. A short '
   'first year is a complete tax year for filing purposes.'),
  ('Does a three-month first year cost less to file?',
   'No. It is one tax year and one return, at $300.00 plus HST per tax year, '
   'the same as a twelve-month one.'),
  ('Nobody told us what our year end is. How do we find it?',
   'It was set for the corporation and is on record. Establishing it is the '
   'first step, because every date follows from it. '
   '<a href="https://corpnilfilingfor300.ca/tools/unfiled-years-checker/">'
   'Check the open years</a>.'),
  ('We were waiting for December and the date has passed. What now?',
   'The year is filed late rather than not at all, and filing it is what '
   'closes it. '
   '<a href="https://corpnilfilingfor300.ca/catch-up-nil-t2-filing-guelph/">'
   'Catch-up filing</a>.'),
  ('Can we move the year end to December to make this simpler?',
   'Changing a year end is its own request to the CRA and is separate from '
   'filing. Any years already open are filed against the year end as it '
   'stood.'),
  ('Is the first year end whatever we want it to be?',
   'It is set when the corporation is set up, within the limits the CRA '
   'applies to a first year, and after that each year runs twelve months '
   'from it.'),
  ('Three quiet years with an August year end. How many returns?',
   'Three, each prepared earliest year first so one closing position opens '
   'the next.'),
  ('How is the return authorised?',
   'By a T183CORP covering that tax year, a short first year included, signed on screen. '
   '<a href="https://corpnilfilingfor300.ca/guides/t183corp-signing-and-transmission/">'
   'How signing works</a>.'),
  ('Is the Ontario annual return covered?',
   'No. It goes to the Ontario Business Registry separately, and its own date '
   'is worked out differently again. '
   '<a href="https://corpnilfilingfor300.ca/tools/ontario-annual-return-due-date-calculator/">'
   'Check your date</a>.'),
 ],
}


# ----------------------------------------------------------------- WINDSOR ---
# Angle: the owner outside Canada. Windsor is the one city on this list where
# that is an ordinary situation rather than an edge case, and it is a genuine
# filing distinction rather than a claim about the city: a non-resident-owned
# corporation sits on a different rule from the percentage one.
#
# NO FIGURE IS STATED for that rule. The family carries no penalty language on
# any of the seven live hubs, and the non-resident daily amount could not be
# sourced today -- canada.ca returned no response and laws-lois.justice.gc.ca
# 403 behind a bot challenge, as on 2026-12-14. The page says the rule is
# different and points to the service page; it does not say what the amount is.
WINDSOR = {
 'name': 'Windsor',
 'head[0]': 'Nil T2 Filing in Windsor',
 'te[0]': P('A Canadian corporation files wherever its owner lives. The quiet '
            'year goes in at one flat fee.'),

 'ekh[0].title': 'Nil T2 Filing in Windsor With the Owner Outside Canada',
 'ekh[0].extra': P(
   'Windsor corporations are more often owned from somewhere else than most, '
   'and the somewhere else is frequently a short drive away. The company was '
   'incorporated in Canada, the owner lives in the United States, and the '
   'work that justified it has paused.',
   'Where the owner lives does not move the corporation. A corporation '
   'incorporated in Canada files a Canadian return for every tax year, quiet '
   'or not, and being administered from outside the country changes neither '
   'the return nor its date. It does put the corporation on a different rule '
   'for a late one, which is worth knowing before a year is left.'),

 'head[1]': 'The Corporation Is Canadian',
 'te[2]': P('It files here for every tax year, wherever its shareholders '
            'live.'),
 'head[2]': 'Distance Does Not Change the Date',
 'te[3]': P('Six months after the year end, the same as for an owner down the '
            'road.'),
 'head[3]': 'A Late Year Is on Another Rule',
 'te[4]': P('A non-resident-owned corporation is treated differently from the '
            'ordinary case when a return is late.'),

 'head[4]': 'Federal Corporations Registered in Windsor',
 'te[5]': P('Windsor is the registered office of 4,705 active federal '
            'business corporations.', SRC15),

 'ekh[1]': 'What We File for Windsor Corporations',
 'eicon': [
  ('Nil T2 Filing in Windsor',
   'A quiet year on a Canadian company run from elsewhere.'),
  ('Catch-Up Nil T2 Filing in Windsor',
   'Years that went by at a distance, prepared in order.'),
  ('Dormant Corporation Filing in Windsor',
   'Paused from abroad is still paused here.'),
  ('Final T2 Before Dissolution in Windsor',
   'The closing return, six months from the dissolution date.'),
  ('T2 Short Filing in Windsor',
   'The short form, where the CRA conditions for using it are all met.'),
  ('Nil T2 Filing Cost in Windsor',
   'One figure per year, in Canadian dollars.'),
  ('Unfiled Corporate Tax Returns in Windsor',
   'Years already past their date on a company owned abroad.'),
  ('No Activity Corporation Tax Return in Windsor',
   'No sales, no payroll, and a Canadian return due all the same.'),
  ('Numbered Corporation Nil Filing in Windsor',
   'A numbered company held from outside the country.'),
  ('Inactive Holding Corporation T2 Filing in Windsor',
   'Rent, interest or dividends take the year out of nil.'),
  ('Nil T2 Filing Deadline in Windsor',
   'Six months after the year end, whatever the time zone.'),
  ('Non-Resident Owned Corporations in Windsor',
   'The rule that applies when the owners are outside Canada.'),
 ],

 'ekh[2]': 'Inside the Fee',
 'eib': [
  ('Each Year Tested',
   'A CPA Ontario registered firm, Firm Registration 61330051, confirms every '
   'year qualifies as nil before it is prepared.'),
  ('Filed Electronically',
   'As a registered EFILE electronic filer we transmit straight to the CRA, '
   'with nothing to post from abroad.'),
  ('A Flat Figure Per Year',
   '$300.00 plus HST per tax year, settled at the start, with no hourly '
   'billing.'),
  ('Signed From Anywhere',
   'The T183CORP is signed on screen, so an owner outside Canada signs it the '
   'same way as one here.'),
  ('CRA Confirmation Emailed',
   'Within 3 business days of the return being transmitted.'),
  ('The Non-Resident Position Is Raised Early',
   'If the corporation is non-resident-owned, that is established at the '
   'start rather than discovered later.'),
 ],

 'te[6]': P('The sequence'),
 'head[5]': 'How a Quiet Year Is Filed From Outside Canada',
 'te[7]': P('Four steps, none of which needs anyone to be in the country, '
            'because the authorisation and the transmission are both '
            'electronic.'),
 'ib': [
  ('Tell Us the Year',
   'Corporation number, year end, and where the owners are resident.'),
  ('The Year Is Tested',
   'Checked as nil, with the non-resident position established.'),
  ('You Authorise It',
   'A T183CORP for that year, signed on screen from wherever you are.'),
  ('It Reaches the CRA',
   'Transmitted electronically, confirmation emailed within 3 business days.'),
 ],

 'te[8]': P('The fee'),
 'head[6]': 'What a Quiet Year Costs in Windsor',
 'te[9]': P('$300.00 plus HST per tax year, in Canadian dollars, wherever the '
            'owner is resident. The fee covers the nil test, the preparation '
            'and the CPA review, the T183CORP, and transmission to the Canada '
            'Revenue Agency. A year with activity in it is not nil and is not '
            'filed under it.'),

 'head[8]': 'File the quiet year on your Windsor corporation',
 'head[9]': 'Questions From Windsor Owners',
 'faq': [
  ('The owner lives in Michigan. Does the company still file in Canada?',
   'Yes, for every tax year. A corporation incorporated in Canada files here '
   'regardless of where its shareholders live. '
   '<a href="https://corpnilfilingfor300.ca/nil-t2-filing-for-non-resident-owned-corporations-windsor/">'
   'Non-resident owned corporations</a>.'),
  ('Can the T183CORP be signed from outside Canada?',
   'Yes. It is signed on screen by an authorised signing officer, and nothing '
   'has to be printed, posted or witnessed in person. '
   '<a href="https://corpnilfilingfor300.ca/guides/t183corp-signing-and-transmission/">'
   'How signing works</a>.'),
  ('Is the deadline different because we are abroad?',
   'No. Six months after the corporation’s own year end, the same date as '
   'for any other Canadian corporation. '
   '<a href="https://corpnilfilingfor300.ca/nil-t2-filing-deadline-windsor/">'
   'Work out your date</a>.'),
  ('We were told a late return costs a non-resident company more. Is that so?',
   'A non-resident-owned corporation is on a different rule from the ordinary '
   'percentage one when a return is late, and it is worth reading before a '
   'year is left outstanding. The service page sets out what applies. '
   '<a href="https://corpnilfilingfor300.ca/nil-t2-filing-for-non-resident-owned-corporations-windsor/">'
   'Non-resident owned corporations</a>.'),
  ('Does the fee change if we pay from a US account?',
   'No. It is $300.00 plus HST per tax year in Canadian dollars whatever '
   'account it is paid from.'),
  ('Four quiet years while the owner was out of the country. Four fees?',
   'Yes, $300.00 plus HST per tax year. Being abroad for them changes '
   'nothing about the count or the figure. '
   '<a href="https://corpnilfilingfor300.ca/catch-up-nil-t2-filing-windsor/">'
   'Catch-up filing</a>.'),
  ('The company owns a unit here that is rented out. Is the year nil?',
   'No. That is Canadian rental income, which makes the corporation a '
   'property-earning one rather than a nil filer, and it reports a full '
   'return for the year wherever the owner lives. '
   '<a href="https://corpnilfilingfor300.ca/inactive-holding-corporation-t2-filing-windsor/">'
   'Holding corporations</a>.'),
  ('There is no Canadian director any more. Can the return still be filed?',
   'The return is filed by the corporation through an authorised signing '
   'officer, wherever that officer is resident. Who may hold that office is a '
   'matter for the incorporating statute rather than for the return.'),
  ('Is the Ontario annual return covered?',
   'No. That one goes to the Ontario Business Registry on its own schedule, and a Canadian company owes it whoever holds the shares. '
   '<a href="https://corpnilfilingfor300.ca/tools/ontario-annual-return-due-date-calculator/">'
   'Check your date</a>.'),
  ('We want to close it and stop dealing with Canadian filings. Which order?',
   'The outstanding years go in first and the closing return last, because a '
   'clearance certificate is not issued while a year is open. '
   '<a href="https://corpnilfilingfor300.ca/final-t2-before-dissolution-windsor/">'
   'Final T2 before dissolution</a>.'),
 ],
}

FULL = {
 'markham':  MARKHAM,
 'vaughan':  VAUGHAN,
 'hamilton': HAMILTON,
 # 2026-12-15: the five remaining Ontario cities, completing Family 3's real
 # set. Scarborough, Etobicoke and North York are NOT here: the open-data
 # pipeline counts all three into Toronto, so they cannot carry their own
 # local data value and /toronto/ already covers them.
 'richmond-hill': RICHMOND_HILL,
 'oakville':      OAKVILLE,
 'oshawa':        OSHAWA,
 'guelph':        GUELPH,
 'windsor':       WINDSOR,
}

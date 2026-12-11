# -*- coding: utf-8 -*-
"""Family 16 hub: /tools/.

Plan line 1154 puts the tools hub at /tools/, one of five F16 hubs, all due
live on October 9, 2026. Appendix A calls it /all-calculators/; resolved to
/tools/ because the nil_calculator rewrite base already puts every child at
/tools/<slug>/ and the BreadcrumbList on all ten already names /tools/ at
position 2.

Structure mirrors the guides hub (page 904) exactly: raw HTML with no wp:html
wrapper, a <style> block carrying no blank line so wpautop cannot break it, and
the same [cnf_child_count] shortcode for the live count line that line 1224
requires. Nothing here is a new pattern.

OCTOBER 30, 2026: TEN CARDS TO SIXTY, AND WHY THEY ARE GROUPED

The hub shipped with the ten tools 6(e) names and was never extended as
batches 4 to 8 published. On October 30 it linked 10 of 60 children, which
fails line 1224's second half: a hub links every child in its family. All
sixty are now carded.

Sixty cards in one grid is a wall, so they sit in ten groups with their own
H2. Line 1224 requires every child to be linked and says nothing about the
shape of the list, and ten headed groups also give the page ten descriptive
headings where it had one. The count line stays a shortcode: the number is
never hand-typed, and the groups do not change that.

`tools-hub-children.json` holds every published slug, read from the site.
The build asserts the cards match it exactly, so the next tool published
without a card fails this script instead of going quietly unlinked. That is
the check whose absence let this gap open in the first place.

NOVEMBER 4, 2026: EIGHTY TO EIGHTY-FIVE

Batch 11 added five tools on signing, transmission and the scope of the fee.
They do not belong in any of the ten groups, so they sit in an eleventh,
"Signing, Transmission and What the Fee Covers". The assert above is what
caught that they needed cards at all.

NOVEMBER 5, 2026, SECOND PASS: NINETY TO NINETY-FIVE

Batch 13 added five schedule checkers -- Schedule 3, 7, 9, 23 and 88 -- which
join the existing "The Return Itself: Schedules and GIFI" group, taking it
from seventeen cards to twenty-two. No new group: the group is exactly this
subject, and the five are the schedules it did not yet cover.

NOVEMBER 5, 2026: EIGHTY-FIVE TO NINETY

Batch 12 added five tools on the registry side: the Ontario Business
Registry, Schedule 546 and the 2021 cutover, outstanding Ontario annual
returns, extra-provincial registration and revival after being struck. These
are the same subject as the four cards already under "Annual Returns and
the Registry" -- which is where the four host pages batch 12 links from sit
-- so they join that group rather than opening a twelfth. The provincial
group stays separate: it is about CO-17 and AT1, which are tax returns.
NOVEMBER 9, 2026: NINETY-FIVE TO ONE HUNDRED

Batch 14 added five tools. Four join existing groups by subject: the carrying
on business checker goes with the nil question, the outstanding returns count
with unfiled years, and Schedule 11 with the schedules. The two non-resident
tools -- permanent establishment and non-resident corporation filing -- join
"Provincial, Non-Resident and Director Exposure", which is the group that
already holds the non-resident penalty calculator.

NOVEMBER 20, 2026: ONE HUNDRED TO ONE HUNDRED AND SIX

Navneet asked whether batch 16's five tools were linked from the hub. They
were not, and neither was batch 15's Ontario annual return due date
calculator, published on November 16 -- so the hub was linking 100 of 106 and
had been breaching line 1224 since then. The assert below is what caught the
Ontario one; nobody had run this script since batch 14.

Two join existing groups by subject: the GST/HST nil return deadline with the
other GST/HST account tools, and the Ontario annual return due date with the
registry group that already holds Schedule 546 and the missed-returns
calculator.

The remaining four are a twelfth group, "Penalties, Interest and Relief".
They do not belong under "Unfiled Years and Catching Up", which is about
establishing how many years are open and closing them; these four are about
what the open years cost and what can be waived. Existing cards were left
where they are rather than reshuffled, so "Unfiled Years and Catching Up"
keeps the nil return late penalty checker that host pages link to from there.
"""
import io, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://corpnilfilingfor300.ca'
HUB = SITE + '/tools/'
FORM = SITE + '/form/'
TODAY, ISO = 'November 20, 2026', '2026-11-20'
PRICE = '$300.00 plus HST per tax year'
TITLE = 'Nil T2 Filing Tools and Calculators'
PAGE_TITLE = 'Nil T2 Filing Tools and Calculators for Canadian Corporations'
META = ('Free tools and calculators for a nil T2 corporate return in Canada. '
        'Deadlines, T2 Short eligibility, GIFI schedules, unfiled years and '
        'more. Nil T2 filing is ' + PRICE + '.')
# Sixty children in ten groups. The first ten descriptions are the ones that
# shipped with the hub on October 23 and are unchanged; the other fifty were
# written for this pass. Each is one sentence saying what the tool answers,
# because a card that restates the title tells a visitor nothing.
GROUPS = [
 ('Deadlines and Dates', [
  ('nil-t2-deadline-calculator', 'Nil T2 Deadline Calculator',
   'Enter your fiscal year-end and get the T2 due date, the next business day '
   'where it falls on a weekend or holiday, and the business days remaining.'),
  ('next-t2-due-date-checker', 'Next T2 Due Date Checker',
   'Which return is the next one owed, and when, for a corporation that files '
   'on an ordinary annual cycle.'),
  ('corporate-balance-due-date-calculator',
   'Corporate Balance Due Date Calculator',
   'Paying a balance of tax comes due before the return does. Two months '
   'after the year-end, or three for a qualifying CCPC.'),
  ('short-tax-year-deadline-calculator', 'Short Tax Year Deadline Calculator',
   'A short tax year still gets the full six months. Enter a stub period to '
   'see the date it lands on.'),
  ('final-t2-return-due-date-calculator',
   'Final T2 Return Due Date Calculator',
   'The last return runs to the dissolution date. Enter that date for the '
   'deadline on the final T2.'),
  ('amalgamation-t2-due-date-calculator',
   'Amalgamation T2 Due Date Calculator',
   'An amalgamation ends each predecessor&rsquo;s tax year the day before. '
   'The dates for every return it creates.'),
  ('due-date-weekend-holiday-shift-calculator',
   'Due Date Weekend and Holiday Shift Calculator',
   'Whether a date moves, and to when, against Ontario&rsquo;s nine public '
   'holidays and both weekend days.'),
  ('business-days-between-dates-calculator',
   'Business Days Between Dates Calculator',
   'Calendar days, business days, weekend days and every public holiday in a '
   'span, with both ends counted.'),
  ('days-overdue-calculator', 'Days Overdue Calculator',
   'How far past its deadline an unfiled return is, counted in calendar days '
   'and in business days.'),
  ('corporate-deadline-calendar-generator',
   'Corporate Deadline Calendar Generator',
   'One year-end in, the whole year out: the balance date, the T2 date, the '
   'T4 date and the annual return.'),
  ('cra-demand-to-file-deadline-calculator',
   'CRA Demand to File Deadline Calculator',
   'A demand names a date. Enter the letter date and the days it allows for '
   'the deadline and the time left.'),
  ('cra-letter-response-deadline-calculator',
   'CRA Letter Response Deadline Calculator',
   'Four kinds of letter on four clocks: ninety days to object, the date a '
   'demand names, and a collections letter that runs none at all.'),
 ]),

 ('Choosing and Changing a Year-End', [
  ('corporate-fiscal-year-end-calculator',
   'Corporate Fiscal Year End Calculator',
   'What a chosen year-end means for the filing date, and how the two move '
   'together from year to year.'),
  ('first-t2-year-end-options-generator',
   'First T2 Year-End Options Generator',
   'Every month-end available as a first year-end, with the length of the '
   'first tax year and its T2 date.'),
  ('53-week-first-tax-year-checker', '53-Week First Tax Year Checker',
   'Enter the incorporation date and a proposed year-end to see whether the '
   'first tax year is within the 53 weeks it may not exceed.'),
  ('year-end-change-impact-calculator',
   'Year-End Change Impact Calculator',
   'Moving a year-end creates a period and a return. The length of it, its '
   'deadline, and the approval needed.'),
  ('year-end-change-approval-checker',
   'Year-End Change Approval Checker',
   'Some year-end changes need approval before they take effect and some do '
   'not. Which case a change falls in, and where it goes.'),
  ('fiscal-period-length-calculator', 'Fiscal Period Length Calculator',
   'A period in days and weeks, whether it clears the 53-week limit, and the '
   'T2 date that follows it.'),
  ('two-t2-returns-in-one-year-checker',
   'Two T2 Returns in One Year Checker',
   'Two tax years can both come due in one calendar year. Both deadlines and '
   'the gap between them.'),
  ('stub-period-return-checker', 'Stub Period Return Checker',
   'A fiscal period that ended early is a tax year in its own right. Its '
   'deadline, and the fee it carries on its own.'),
  ('never-traded-corporation-checker', 'Never Traded Corporation Checker',
   'A corporation that never started still owes a first return, dated from '
   'the incorporation date and the 53-week limit.'),
 ]),

 ('Is a Return Owed, and Is the Year Nil', [
  ('t2-filing-requirement-checker', 'T2 Filing Requirement Checker',
   'Whether a return is owed for this year at all, and the one case in which '
   'nothing is.'),
  ('nil-t2-eligibility-checker', 'Nil T2 Eligibility Checker',
   'Whether the year qualifies as nil, or has something in it that puts the '
   'return outside a nil filing.'),
  ('dormant-corporation-test', 'Dormant Corporation Test',
   'Ten questions decide whether the corporation is nil for the tax year, or '
   'has activity that puts it outside a nil return.'),
  ('dormant-corporation-obligation-checker',
   'Dormant Corporation Obligation Checker',
   'What a dormant corporation still owes while it stays open, and which of '
   'those filings the fee covers.'),
  ('inactive-corporation-filing-checker',
   'Inactive Corporation Filing Checker',
   'An inactive corporation still files. What else it owes alongside the '
   'return, and to whom.'),
  ('nil-return-vs-full-return-checker', 'Nil Return vs Full Return Checker',
   'Where the line falls between a nil return and a full one, and what '
   'crosses it.'),
  ('tax-years-since-incorporation-calculator',
   'Tax Years Since Incorporation Calculator',
   'How many tax years a corporation has had since it was incorporated, '
   'which is how many returns it owes.'),
  ('expenses-only-year-checker', 'Expenses Only Year Checker',
   'A year with costs and no revenue is still nil. What the expenses do to '
   'the return, and what ends a nil year instead.'),
  ('restarting-a-dormant-corporation-checker',
   'Restarting a Dormant Corporation Checker',
   'Trading again does not change the quiet years behind it. Which of them '
   'are still nil returns, and which one is not.'),
  ('carrying-on-business-in-canada-checker',
   'Carrying On Business in Canada Checker',
   'Holding a bank account, owning assets and staying registered are not '
   'carrying on business, and every one of those years is nil.'),
 ]),

 ('The Return Itself: Schedules and GIFI', [
  ('t2-short-eligibility-checker', 'T2 Short Eligibility Checker',
   'All eight T2 Short conditions on one screen. The checker names the condition '
   'that fails, where one does.'),
  ('t2-short-exclusion-checker', 'T2 Short Exclusion Checker',
   'Which of the eight conditions is the one keeping a corporation off the '
   'T2 Short, named rather than implied.'),
  ('t2-short-ccpc-condition-checker', 'CCPC Condition Checker',
   'The first T2 Short condition on its own: whether the corporation was a '
   'Canadian-controlled private corporation throughout the year.'),
  ('required-schedules-checker', 'Required Schedules Checker',
   'The whole schedule set behind one set of answers: the GIFI schedules, '
   'Schedule 24, Schedule 50 and Schedule 8.'),
  ('schedule-1-net-income-reconciliation-calculator',
   'Schedule 1 Net Income Reconciliation Calculator',
   'The one step between line 9999 of Schedule 125 and line 300 of the '
   'return, item by item, with amortisation out and capital cost allowance '
   'in.'),
  ('gifi-schedule-requirement-checker', 'GIFI Schedule Requirement Checker',
   'Five questions decide whether a nil T2 needs GIFI Schedules 100, 125 and '
   '141. Any one yes makes all three required.'),
  ('nil-gifi-balance-sheet-checker', 'Nil GIFI Balance Sheet Checker',
   'What Schedule 100 has to carry on a quiet year, and which balances end '
   'the nil year altogether.'),
  ('gifi-schedule-125-checker', 'GIFI Schedule 125 Checker',
   'Schedule 125 is the income statement. Whether it goes on the return, and '
   'whether a bank charge puts a figure on it.'),
  ('gifi-schedule-141-checker', 'GIFI Schedule 141 Checker',
   'The notes checklist: who prepared the statements, and why neither audited '
   'nor reviewed is a complete answer.'),
  ('balance-sheet-balancing-checker', 'Balance Sheet Balancing Checker',
   'Assets must equal liabilities plus equity or Schedule 100 will not '
   'validate. Enter the three totals for the difference.'),
  ('retained-earnings-rollforward-calculator',
   'Retained Earnings Rollforward Calculator',
   'Opening, plus net income, less dividends, gives closing: the figure the '
   'next return opens from.'),
  ('schedule-8-cca-requirement-checker', 'Schedule 8 CCA Requirement Checker',
   'Whether Schedule 8 belongs on the return, and why a carried balance is '
   'enough on its own.'),
  ('schedule-24-first-return-checker', 'Schedule 24 First Return Checker',
   'Three questions decide whether your T2 is the corporation&rsquo;s first '
   'return and therefore carries Schedule 24.'),
  ('nil-t2-document-checklist-checker', 'Nil T2 Document Checklist Checker',
   'What you need to hand before filing a nil return, and what you do not '
   'need to find.'),
  ('mandatory-t2-efile-checker', 'Mandatory T2 E-Filing Checker',
   'Electronic filing is mandatory for tax years starting after 2023. One '
   'date decides which side a year falls on.'),
  ('efile-rejection-reason-checker', 'E-Filing Rejection Reason Checker',
   'A refused transmission is usually one of four identifier mismatches. '
   'Which one it is, and what clears it.'),
  ('loss-continuity-on-a-nil-return-checker',
   'Loss Continuity on a Nil Return Checker',
   'A nil year claims nothing against a loss and still reports it. What an '
   'unfiled loss year does to the balance.'),
  ('t183corp-signature-requirement-checker',
   'Form T183CORP Signature Requirement Checker',
   'Who may sign, when it is signed, how long the firm keeps it, and whether '
   'it goes to the Canada Revenue Agency.'),
  ('schedule-3-dividends-paid-checker', 'Schedule 3 Dividends Paid Checker',
   'A dividend paid, received or declared puts the year on Schedule 3, and '
   'takes it out of nil at the same time.'),
  ('schedule-7-investment-income-calculator',
   'Schedule 7 Investment Income Calculator',
   'Enter the interest, rent and other passive amounts for the total that '
   'goes on Schedule 7, and what it means for the year.'),
  ('schedule-9-related-corporations-checker',
   'Schedule 9 Related Corporations Checker',
   'Related and associated corporations go here, not on Schedule 50. It '
   'reaches a dormant corporation and leaves the year nil.'),
  ('schedule-23-association-agreement-checker',
   'Schedule 23 Association Agreement Checker',
   'Associated corporations share one business limit. Whether this one has '
   'any of it to allocate, which a nil year does not.'),
  ('schedule-88-internet-activities-checker',
   'Schedule 88 Internet Activities Checker',
   'Income earned from a web page is what it reports. A parked domain that '
   'earns nothing sits outside it.'),
  ('schedule-11-shareholder-transactions-checker',
   'Schedule 11 Shareholder Transactions Checker',
   'Transactions with shareholders, officers and employees are what it '
   'reports. A balance that did not move in the year is not one.'),
  ('schedule-33-taxable-capital-checker',
   'Schedule 33 Taxable Capital Checker',
   'The schedule starts at $10,000,000.00 of taxable capital employed in '
   'Canada, and the test is applied across the related group.'),
 ]),

 ('Shareholders and Share Capital', [
  ('schedule-50-shareholder-threshold-checker',
   'Schedule 50 Shareholder Threshold Checker',
   'Enter each shareholding and the checker names every shareholder at 10% or '
   'more, who must be listed on Schedule 50.'),
  ('share-capital-reporting-checker', 'Share Capital Reporting Checker',
   'Shares issued at incorporation make the GIFI schedules required. What '
   'else the shares on your books trigger.'),
  ('shareholder-loan-balance-checker', 'Shareholder Loan Balance Checker',
   'A loan balance makes the GIFI schedules required even where it never '
   'moved, and either direction counts.'),
  ('shareholder-loan-income-inclusion-calculator',
   'Shareholder Loan Income Inclusion Calculator',
   'Miss the one-year deadline and the whole loan is income, in the '
   'shareholder hands and in the year it was taken. The corporate year can '
   'still be nil.'),
  ('shareholder-register-completeness-checker',
   'Shareholder Register Checker',
   'What Schedule 50 needs about each shareholder, and which gaps in a '
   'register have to be filled before filing.'),
  ('due-to-versus-due-from-shareholder-checker',
   'Due To vs Due From Shareholder Checker',
   'Which side of the balance sheet a shareholder balance sits on, and what '
   'either direction means for a nil year.'),
  ('sole-shareholder-corporation-checker',
   'Sole Shareholder Corporation Checker',
   'A single shareholder holds 100 per cent, which is above the Schedule 50 '
   'threshold, so the schedule always applies.'),
  ('shareholder-loan-repayment-deadline-calculator',
   'Shareholder Loan Repayment Deadline Calculator',
   'One year after the year end the loan was advanced in. Missing it taxes '
   'the shareholder, not the corporation.'),
  ('shareholder-benefit-checker', 'Shareholder Benefit Checker',
   'Subsection 15(1) puts the value in the shareholder income and gives '
   'the corporation no deduction. A loan is tested under 15(2) instead.'),
  ('paid-up-capital-calculator', 'Paid-Up Capital Calculator',
   'What the corporation received for a class, spread across its shares, and '
   'the deemed dividend a redemption above that figure produces.'),
 ]),

 ('Unfiled Years and Catching Up', [
  ('unfiled-years-checker', 'Unfiled Years Checker',
   'Which tax years are outstanding, listed year by year from the '
   'incorporation date.'),
  ('unfiled-years-cost-calculator', 'Unfiled Years Cost Calculator',
   'Enter how many tax years are unfiled and get the total, at ' + PRICE +
   ', with each year filed as its own return.'),
  ('catch-up-filing-schedule-generator',
   'Catch-Up Filing Schedule Generator',
   'A dated row per outstanding year, oldest first, with each deadline and '
   'how overdue it is.'),
  ('nil-return-late-penalty-checker', 'Nil Return Late Penalty Checker',
   'What a late nil return does and does not cost, with the whole '
   'qualification rather than a headline.'),
  ('arbitrary-assessment-response-checker',
   'Arbitrary Assessment Response Checker',
   'An assessment raised on a year nobody filed is displaced by the return '
   'for that year. The order to file the years in.'),
  ('acquired-corporation-unfiled-years-checker',
   'Acquired Corporation Unfiled Years Checker',
   'A tax account belongs to the corporation, not its owner. Which unfiled '
   'years came with a purchase.'),
  ('multiple-corporation-filing-cost-calculator',
   'Multiple Corporation Filing Cost Calculator',
   'Several quiet corporations, each with its own years. The returns owed and '
   'the total before tax.'),
  ('outstanding-returns-count-checker', 'Outstanding Returns Count Checker',
   'One T2 falls due for each tax year. Enter the year-end of the last one '
   'filed to count how many have passed their filing date since.'),
 ]),

 ('CRA Accounts, Payroll and GST/HST', [
  ('business-number-status-checker', 'Business Number Status Checker',
   'Which accounts sit on the business number, and which of them are still '
   'generating returns.'),
  ('cra-account-closure-sequencer', 'CRA Account Closure Sequencer',
   'The order for closing payroll and GST/HST accounts, and what each step '
   'costs.'),
  ('gst-hst-filing-frequency-calculator',
   'GST/HST Filing Frequency Calculator',
   'Annual taxable supplies decide whether the returns are annual, quarterly '
   'or monthly, and the deadline moves with the answer.'),
  ('gst-hst-nil-filing-checker', 'GST/HST Nil Filing Checker',
   'Three questions decide whether an open GST/HST or payroll account still '
   'needs nil filings, or whether Form RC145 closes it.'),
  ('gst-hst-account-closure-checker', 'GST/HST Account Closure Checker',
   'What it takes to close a GST/HST account, and what stays due until it is '
   'closed.'),
  ('payroll-remittance-due-date-calculator',
   'Payroll Remittance Due Date Calculator',
   'Four remitter types and two thresholds, set by a withholding figure from '
   'two calendar years ago rather than by the payroll as it is now.'),
  ('payroll-nil-remittance-checker', 'Payroll Nil Remittance Checker',
   'An open payroll account expects remittances even where nobody was paid. '
   'What is owed and when.'),
  ('t4-nil-filing-requirement-checker', 'T4 Nil Filing Requirement Checker',
   'Whether a T4 information return is expected on an open payroll account '
   'with no wages, and its date.'),
  ('payroll-account-closure-checker', 'Payroll Account Closure Checker',
   'What Form RC145 closes, and which payroll filings come first so the '
   'account can be closed at all.'),
  ('cra-account-standing-checker', 'CRA Account Standing Checker',
   'A corporation has a tax record and a registry record. Which of the two '
   'is behind, and what brings each current.'),
  ('business-number-versus-corporation-number-checker',
   'Business Number vs Corporation Number Checker',
   'Two numbers from two bodies. Which one the T2 needs and which one the '
   'registry annual return needs.'),
  ('gst-hst-nil-return-deadline-calculator',
   'GST/HST Nil Return Deadline Calculator',
   'An annual filer reports three months after the fiscal year end, a monthly '
   'or quarterly filer one month after the period ends.'),
  ('gst-hst-registration-requirement-checker',
   'GST/HST Registration Requirement Checker',
   'The $30,000.00 threshold, tested over four consecutive calendar quarters '
   'and over any single one of them.'),
  ('t4-late-filing-penalty-calculator',
   'T4 Late Filing Penalty Calculator',
   'Five bands set by slip count, each with its own daily rate, floor and '
   'ceiling under subsection 162(7.01).'),
  ('gst-hst-nil-filing-penalty-calculator',
   'GST/HST Nil Filing Penalty Calculator',
   'Section 280.1 is A plus B times C, and every term is a percentage of '
   'the amount owing. C stops at twelve complete months.'),
  ('non-resident-gst-registration-checker',
   'Non-Resident GST Registration Checker',
   'A non-resident carrying on no business in Canada is excepted outright by '
   'paragraph 240(1)(c), whatever the figures say.'),
 ]),

 ('Annual Returns and the Registry', [
  ('annual-return-vs-tax-return-checker',
   'Annual Return vs Tax Return Checker',
   'Two filings that share a word and nothing else, set side by side with '
   'what happens when each is missed.'),
  ('federal-annual-return-anniversary-calculator',
   'Federal Annual Return Anniversary Calculator',
   'Enter your federal incorporation date for the annual return due date, 60 '
   'days after the anniversary, at a $12.00 government fee.'),
  ('federal-annual-return-fee-calculator',
   'Federal Annual Return Fee Calculator',
   'A dated schedule of anniversaries and deadlines, at $12.00 a year with no '
   'HST on a government fee.'),
  ('involuntary-dissolution-risk-checker',
   'Involuntary Dissolution Risk Checker',
   'A missed annual return gets a corporation struck rather than charged, and '
   'the tax years survive it.'),
  ('ontario-business-registry-filing-checker',
   'Ontario Business Registry Filing Checker',
   'The annual return, address changes and director changes go through the '
   'Ontario Business Registry. Four answers name which of them you owe.'),
  ('schedule-546-ontario-annual-return-checker',
   'Schedule 546 Ontario Annual Return Checker',
   'The Ontario annual return travelled with the T2 until 2021. Enter a tax '
   'year-end to see which route applied to that year.'),
  ('ontario-missed-annual-returns-calculator',
   'Ontario Missed Annual Returns Calculator',
   'One annual return falls due for each tax year. Enter the year-end of the '
   'last one filed to count how many are outstanding since.'),
  ('extra-provincial-registration-checker',
   'Extra-Provincial Registration Checker',
   'A corporation registered in more than one place owes each registry an '
   'annual return. Four answers name which ones.'),
  ('corporate-revival-requirement-checker',
   'Corporate Revival Requirement Checker',
   'Being struck by a registry is not a wind-up. Three answers show what '
   'revival restores and which tax years survived the striking.'),
  ('ontario-annual-return-due-date-calculator',
   'Ontario Annual Return Due Date Calculator',
   'Six months after the fiscal year-end, not the incorporation date, and '
   'filed through the Ontario Business Registry rather than with the T2.'),
  ('ontario-initial-return-deadline-calculator',
   'Ontario Initial Return Deadline Calculator',
   'Sixty days after incorporation, filed once. Not the annual return that '
   'comes back every year on the fiscal year end.'),
  ('notice-of-change-requirement-checker',
   'Notice of Change Requirement Checker',
   'Fifteen days to notify a change of registered office or of directors. '
   'A name change is articles of amendment, not a notice.'),
  ('ontario-corporate-key-checker', 'Ontario Corporate Key Checker',
   'The registry takes no direct filing without a company key, and the key '
   'goes to the address on the record. Four positions, four next steps.'),
  ('non-resident-director-checker', 'Non-Resident Director Checker',
   'Twenty-five per cent of a federal board must be resident Canadians, and '
   'at least one where there are fewer than four. None of it reaches the T2.'),
 ]),

 ('Winding Up and Dissolution', [
  ('dissolution-readiness-checker', 'Dissolution Readiness Checker',
   'Whether the corporation is ready to be dissolved, or has something '
   'outstanding that has to come first.'),
  ('dissolve-or-keep-filing-cost-calculator',
   'Dissolve or Keep Filing Cost Calculator',
   'Years of filing totalled against winding up, with the steps this fee does '
   'not cover named rather than guessed.'),
  ('clearance-certificate-requirement-checker',
   'Clearance Certificate Requirement Checker',
   'When a clearance certificate is needed before distributing, and what the '
   'request rests on.'),
  ('dissolution-timeline-calculator', 'Dissolution Timeline Calculator',
   'The wind-up steps in order with dates, from the final tax year through '
   'to the clearance certificate request.'),
  ('post-dissolution-return-checker', 'Post-Dissolution Return Checker',
   'A dissolved corporation stops having tax years. Which periods are owed '
   'up to the dissolution date, and which never arise.'),
  ('federal-dissolution-eligibility-checker',
   'Federal Dissolution Eligibility Checker',
   'Which of the three routes in section 210 dissolves the corporation, and '
   'what has to be cleared before the articles go in.'),
 ]),

 ('Provincial, Non-Resident and Director Exposure', [
  ('provincial-return-requirement-checker',
   'Provincial Return Requirement Checker',
   'Quebec collects through CO-17 and Alberta through AT1. Whether either is '
   'a separate return for you.'),
  ('non-resident-t2-penalty-calculator', 'Non-Resident T2 Penalty Calculator',
   'A non-resident-owned corporation is charged $25.00 per day up to '
   '$2,500.00 on a late return, nil or not.'),
  ('director-liability-exposure-checker',
   'Director Liability Exposure Checker',
   'Which amounts can be assessed against a director personally, and which '
   'cannot reach past the corporation.'),
  ('permanent-establishment-checker', 'Permanent Establishment Checker',
   'Which province a corporation has a permanent establishment in decides '
   'where its return is allocated, and a quiet year still has one.'),
  ('non-resident-corporation-filing-checker',
   'Non-Resident Corporation Filing Checker',
   'A corporation incorporated in Canada files a T2 whoever owns it. '
   'Non-resident ownership changes what a late return costs.'),
  ('t1135-foreign-property-checker',
   'T1135 Foreign Property Checker',
   'Specified foreign property over $100,000.00 in cost at any point in '
   'the year, which is a cost test rather than an income one.'),
  ('t1134-filing-requirement-checker',
   'T1134 Filing Requirement Checker',
   'One per cent held by the corporation and ten across the related group '
   'make a foreign affiliate. The return is due ten months out.'),
  ('treaty-based-return-checker', 'Treaty-Based Return Checker',
   'A treaty can remove the Canadian tax and leave the T2 due. Subparagraph '
   '150(1)(a)(ii)(B) asks what the tax would have been without it.'),
  ('section-116-clearance-checker', 'Section 116 Clearance Checker',
   'Ten days to notify after the disposition, twenty-five per cent of the '
   'gain for the certificate, and the purchaser liable without one.'),
 ]),
 ('Signing, Transmission and What the Fee Covers', [
  ('t183corp-retention-expiry-calculator', 'T183CORP Retention Calculator',
   'A signed Form T183CORP is kept for six years. Enter the transmission date '
   'to date the end of that period, year by year.'),
  ('cra-confirmation-due-date-calculator',
   'CRA Confirmation Due Date Calculator',
   'Your CRA confirmation is emailed within 3 business days. Which three days '
   'those are, with Ontario statutory holidays excluded.'),
  ('what-the-nil-t2-fee-covers-checker', 'What the Nil T2 Fee Covers',
   'Six answers name which of the registry, provincial and account filings '
   'sit outside the fee, and what each one is.'),
  ('nil-t2-filing-progress-checker', 'Nil T2 Filing Progress Checker',
   'Where your return has got to in the sequence, and what happens next, from '
   'payment through to the CRA confirmation.'),
  ('multi-year-signing-requirement-checker',
   'Multi-Year Signing Requirement Checker',
   'Each tax year carries its own Form T183CORP. How many signatures and '
   'confirmations a run of years produces.'),
 ]),

 ('Penalties, Interest and Relief', [
  ('t2-late-filing-penalty-calculator', 'T2 Late Filing Penalty Calculator',
   'Five per cent of the tax unpaid at the due date plus one per cent for '
   'each complete month late, to twelve months.'),
  ('repeated-failure-to-file-penalty-calculator',
   'Repeated Failure to File Penalty Calculator',
   'The larger provision, ten per cent plus two per cent a month to twenty '
   'months, and the two conditions that both have to be met first.'),
  ('taxpayer-relief-eligibility-checker',
   'Taxpayer Relief Eligibility Checker',
   'Whether the year sits inside the ten-year window and whether a ground is '
   'identified. Relief reaches penalties and interest, never the tax.'),
  ('voluntary-disclosure-eligibility-checker',
   'Voluntary Disclosure Eligibility Checker',
   'The conditions an application has to meet, and why a year that was '
   'charged nothing has little for the programme to relieve.'),
  ('gross-negligence-penalty-checker', 'Gross Negligence Penalty Checker',
   'Subsection 163(2) is half the tax understated, and it needs a knowledge '
   'element the late-filing provisions do not.'),
  ('failure-to-comply-penalty-calculator',
   'Failure to Comply Penalty Calculator',
   'The greater of $100.00 and $25.00 a day to a hundred days. The one '
   'provision in the set that does not ask how much tax is owing.'),
  ('penalty-on-zero-balance-owing-checker',
   'Penalty on a Zero Balance Owing Checker',
   'Every charge across both Acts, sorted by what it multiplies, which is '
   'the only thing that decides whether $0.00 owing stops it.'),
 ]),
]

TOOLS = [t for _h, items in GROUPS for t in items]

# Line 1224: a hub links every child in its family. The list of children is
# read from the site, not from this file, so a tool published without a card
# fails the build here.
_LIVE = set(json.load(io.open(os.path.join(HERE, 'tools-hub-children.json'),
                              encoding='utf-8'))['slugs'])
_CARDED = [s for s, _t, _d in TOOLS]
assert len(_CARDED) == len(set(_CARDED)), (
    'the same tool is carded twice: %s'
    % sorted({s for s in _CARDED if _CARDED.count(s) > 1}))
_missing = _LIVE - set(_CARDED)
_ghost = set(_CARDED) - _LIVE
assert not _missing, (
    '%d published tools have no hub card, which breaches line 1224: %s'
    % (len(_missing), sorted(_missing)))
assert not _ghost, (
    'the hub cards a tool that is not published: %s' % sorted(_ghost))

for _s, _t, _d in TOOLS:
    assert _d.endswith('.'), '%s: description does not end in a full stop' % _s
    assert 40 <= len(_d) <= 190, (
        '%s: description is %d characters' % (_s, len(_d)))
    assert _d.lower() != _t.lower(), (
        '%s: the description only restates the title' % _s)

ALSO = [
 (SITE + '/guides/', 'Nil T2 Filing Guides',
  'Each guide covers one subject end to end, reviewed by a CPA Ontario member.'),
 (SITE + '/deadlines/', 'T2 Filing Deadlines',
  'Every fiscal year-end and its due date, with the business-day rule.'),
 (SITE + '/pricing/nil-t2-filing-cost/', 'Nil T2 Filing Cost',
  'What ' + PRICE + ' covers, and what falls outside a nil return.'),
]

# Copied from page 904 unchanged, so the two hubs cannot drift apart. No blank
# line anywhere inside, which is what keeps wpautop off it without a wrapper.
CSS = io.open(os.path.join(HERE, 'hub.css'), encoding='utf-8').read()


def card(href, title, desc):
    return ('<div class="ei-card"><h3><a href="' + href + '">' + title
            + '</a></h3><p>' + desc + '</p></div>')


def render():
    # The wp:html wrapper is not optional. Without it has_blocks() is false,
    # wpautop runs, and it inserted a stray </p> after the hero eyebrow, an
    # unclosed <p> around the CTA button and a <p> around the JSON-LD. The
    # [cnf_child_count] shortcode still resolves inside the block, because
    # do_shortcode runs on the_content at priority 11, after do_blocks at 9.
    # Both were confirmed against the rendered page, not just reasoned about.
    p = ['<!-- wp:html -->\n<style>\n', CSS, '</style>\n']
    p.append('<div class="ei-hero"><div class="ei-hero-inner">'
             '<span class="ei-hero-eyebrow">Tools</span>'
             '<h1>' + TITLE + '</h1>'
             '<p class="ei-hero-sub">' + META + '</p>'
             '<p class="ei-hero-by">Written and reviewed by Sharad Gondaliya, '
             'CPA (Ontario), CPA Ontario Membership 61040184.</p>'
             '<div class="ei-hero-btns"><a class="ei-btn-blue" href="' + FORM
             + '">Start Nil T2 Filing NOW</a></div></div></div>\n')

    # The lead-in carries the count and nothing else, then one section per
    # group. Sixty cards in a single grid is a wall; ten headed groups give a
    # visitor somewhere to start and the page ten descriptive headings.
    p.append('<div class="ei-section"><div class="ei-wrap ei-art">\n'
             '<h2 class="ei-h2">Every Tool on This Site</h2>\n'
             '<p class="ei-count">Tools published: '
             '<b>[cnf_child_count type="nil_calculator"]</b></p>\n'
             '<p>Each one answers a single question from the figures you enter, '
             'on one screen, with no sign-up. None of them is a filed return. '
             'They are grouped below by the question they answer.</p>\n'
             '</div></div>\n')

    for i, (heading, items) in enumerate(GROUPS):
        cls = 'ei-section-alt' if i % 2 == 0 else 'ei-section'
        p.append('<div class="' + cls + '"><div class="ei-wrap ei-art">\n'
                 '<h2 class="ei-h2">' + heading + '</h2>\n'
                 '<div class="ei-cards">\n'
                 + '\n'.join(card(HUB + sl + '/', t, d) for sl, t, d in items)
                 + '\n</div>\n</div></div>\n')

    # Keep the bands alternating, as the guides hub does. At ten groups this
    # is ei-section-alt, which is what it hardcoded, so the published page is
    # unchanged by the switch to a computed class.
    also_cls = 'ei-section' if (len(GROUPS) - 1) % 2 == 0 else 'ei-section-alt'
    p.append('<div class="' + also_cls + '"><div class="ei-wrap ei-art">\n'
             '<h2 class="ei-h2">Also on This Site</h2>\n<div class="ei-cards">\n'
             + '\n'.join(card(h, t, d) for h, t, d in ALSO)
             + '\n</div>\n<p class="ei-updated">Last reviewed: ' + TODAY
             + '</p>\n</div></div>\n')

    p.append('<div class="ei-cta-bottom"><div class="ei-wrap">'
             '<h2>Nil T2 Filing, ' + PRICE + '</h2>'
             '<p>Type your corporation name, pick your unfiled years, pay, and '
             'sign Form T183CORP on a secure screen. Your CRA confirmation is '
             'emailed within 3 business days.</p>'
             '<a class="ei-btn-blue" href="' + FORM + '">Start Nil T2 Filing '
             'NOW</a></div></div>\n')

    schema = {"@context": "https://schema.org", "@graph": [
      {"@type": "CollectionPage", "@id": HUB + "#webpage", "url": HUB,
       "name": PAGE_TITLE, "description": META, "inLanguage": "en-CA",
       "dateModified": ISO,
       "author": {"@type": "Person", "name": "Sharad Gondaliya",
                  "honorificSuffix": "CPA",
                  "url": SITE + "/sharad-gondaliya-cpa/"}},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Nil T2 filing in Canada",
         "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": TITLE, "item": HUB}]}]}
    p.append('<script type="application/ld+json">'
             + json.dumps(schema, ensure_ascii=False)
             + '</script>\n<!-- /wp:html -->')
    return ''.join(p)


if __name__ == '__main__':
    html = render()
    io.open(os.path.join(HERE, 'tools-hub.html'), 'w',
            encoding='utf-8').write(html)
    print('tools-hub.html %d bytes, %d child cards in %d groups'
          % (len(html.encode()), len(TOOLS), len(GROUPS)))
    for h, items in GROUPS:
        print('  %-48s %2d' % (h, len(items)))

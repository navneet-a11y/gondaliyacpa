"""Family 6 batch 3: Appendix A listicles 5 to 8.

THE FOUR SUBJECTS, and why not the next four lines. Appendix A's unbuilt
`best-way-to-` subjects in order are dormant, numbered company, startup with no
revenue, without accounting software, with a fixed fee, before dissolving, short
first tax year, the three provinces, federal, outside Canada, without visiting
an accountant, records lost, every year on time.

Taking the next four in order would give dormant, numbered company, startup and
"without accounting software", and the first three of those are the same page
three times over (a corporation that did nothing) while the fourth is the online
page from batch 2 at a slight angle. The three province subjects would cluster
with each other and duplicate Family 4, which already has twelve Ontario pages.

So these four, each on an axis no other page in the family uses:

  before dissolving    the ORDER of the closing sequence, six steps
  short first tax year the FIRST PERIOD, four shapes it can take
  outside Canada       WHERE the corporation and its directors are, four cases
  records lost         WHAT the return needs against WHERE it comes from

Batch 2's four axes were the electronic channels, what the corporation did in the
year, how many years are open, and which CRA letter arrived. Eight pages, eight
axes, which is the thing that keeps the similarity measure down and is also the
only honest reason to publish eight pages on one family of keywords.

THREE OF THE FOUR CARRY THE QUALIFICATION BLOCK. Plan line 392 puts it on every
catch-up, unfiled and deadline page. The dissolution page turns on unfiled years
blocking a clearance certificate, the outside-Canada page on the non-resident
daily charge, and the records page is a catch-up page. The short-first-year page
does not discuss late filing at all, so it does not carry it.

APOSTROPHES ARE &rsquo; AND QUOTES ARE &#8220;/&#8221;. gate.py now refuses a
straight quote in prose, because wptexturize rewrites it on output and the live
page then cannot be byte-diffed against the build. Batch 2 lost a verification
sweep to one pair of double quotes before that test existed.
"""

from batch2 import PRICE, OVERFLOW, SITE, DISCLAIMER, PENALTY_BLOCK

# The site runs on America/Toronto. The first publish of this batch was
# stamped December 7 from the session clock, which is still December 6 in
# Toronto, and WordPress correctly refused to publish a post dated in its
# own future: it came back with status "future". The review stamp, the
# schema dateModified and the post date are all the site's date now.
REVIEWED = 'December 6, 2026'
ISO = '2026-12-06'

PAGES = []

# ------------------------------------------------------- 5, before dissolving
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-before-dissolving',
 appendix='/best-way-to-file-a-nil-t2-before-dissolving/',
 h1='What to File Before Dissolving a Canadian Corporation',
 h1_html='What to File Before <span>Dissolving</span> a Canadian Corporation',
 title='What to File Before Dissolving a Canadian Corporation',
 desc=('The returns, the CRA accounts and the clearance certificate run in one '
       'fixed order, and the registry filing is last. What each step closes '
       'and what blocks it.'),
 kw='final nil t2 before dissolving a corporation',
 eyebrow='Dissolution &#183; Final T2 &#183; Canada',
 hero_sub=('Dissolution is the last step, not the first. Six things close in '
           'order, and one unfiled year sits in front of all of them.'),
 btn2=('/final-t2-before-dissolution/', 'Final T2 Before Dissolution'),
 quick_answer=(
  'Dissolution comes last. Every outstanding T2 is filed first, including a '
  'final return for the stub period from the last year-end to the dissolution '
  'date, because an unfiled year blocks the clearance certificate and the '
  'certificate is what lets the directors distribute what is left without '
  'carrying the liability personally. The GST/HST, payroll and corporate '
  'income tax accounts close after their final returns rather than before, and '
  'the registry filing happens after that. Quiet years in the run, and a quiet '
  'final period, are ' + PRICE + ' each.'),
 lead_h2='The Order Is Fixed, and the Delay Is All at the Front',
 lead_paras=[
  'People usually arrive at dissolution thinking of it as a form to file at the '
  'registry. The form is the easy part and the last part. What takes the time '
  'is everything that has to be true before the registry will act, and before '
  'the directors are safe to distribute whatever the corporation still holds.',
  'The chain runs backwards from the certificate. Articles of dissolution want '
  'the corporation&rsquo;s affairs settled; settling them safely wants a '
  'clearance certificate; the certificate wants every return filed and '
  'assessed, the final stub-period T2 included; and the final return cannot be '
  'prepared until every earlier year is filed, because the balances roll '
  'forward through it. One unfiled year nine years back therefore sits in front '
  'of the entire sequence.',
  'A corporation quiet for its last several years is the common case and the '
  'straightforward one: those years are nil returns. The '
  '<a href="' + SITE + '/guides/final-t2-and-dissolution/">guide to the final '
  'T2 and dissolution</a> sets out the sequence, the '
  '<a href="' + SITE + '/guides/winding-up-an-inactive-corporation/">guide to '
  'winding up an inactive corporation</a> covers the asset side, and the '
  '<a href="' + SITE + '/tools/dissolution-readiness-checker/">dissolution '
  'readiness checker</a> says which step the corporation has actually '
  'reached.'],
 table_h2='The Six Steps, in Order',
 table_id='the-order',
 heads=['Step, in order', 'What has to be true first', 'What it closes',
        'Who does it'],
 rows=[
  (('1. Every outstanding T2, filed oldest first',
    'Nothing: this is the front of the queue',
    'Each open tax year',
    'The corporation, or a registered EFILE electronic filer acting for it'),
   True),
  (('2. The final T2 for the stub period',
    'Every earlier year filed, and the dissolution date settled',
    'The period from the last year-end to the dissolution date',
    'The same, on the same basis'), True),
  (('3. The GST/HST and payroll accounts',
    'A final return for each account, a nil one included',
    'The accounts, so that nothing further is expected on them',
    'The corporation, through its CRA business account'), False),
  (('4. The clearance certificate request',
    'Every return filed and assessed',
    'The directors&rsquo; personal exposure for amounts assessed later',
    'The corporation or its representative, on CRA Form TX19'), False),
  (('5. Distribution of what is left',
    'The clearance certificate in hand',
    'The corporation&rsquo;s remaining property',
    'The directors'), False),
  (('6. Articles of dissolution at the registry',
    'Affairs settled and, in most jurisdictions, the annual returns up to date',
    'The corporation&rsquo;s legal existence',
    'The corporation, at the registry it was incorporated under'), False)],
 table_after=[
  'Steps 1 and 2 are the only two that are returns, and they are where a '
  'dissolution stalls. Nothing further down the list can be brought forward: a '
  'clearance certificate request on a corporation with an unfiled year is '
  'refused, and a distribution made without the certificate leaves the '
  'directors personally exposed for whatever CRA assesses afterwards.',
  'Step 6 is the one people start with. It is the last thing that happens, and '
  'in most jurisdictions the registry will not process it while the annual '
  'returns are outstanding, which is a separate default from the tax returns '
  'with its own remedy.'],
 table_info=(
  'Steps 1 and 2 are what this site does: each quiet tax year and the quiet '
  'final period, at our <a href="' + SITE + '/pricing/nil-t2-filing-cost/">'
  'published fee</a> for each. Steps 3 to 6 are the corporation&rsquo;s own '
  'filings with CRA and with its registry and are not priced here.'),
 q_h2='Six Things to Settle Before the Sequence Starts',
 q_intro=('The first two move the dates on everything after them, so they come '
          'before any form is opened:'),
 questions=[
  'What will the dissolution date be? The final T2 covers the period from the '
  'last year-end to that date, so the date fixes both the stub period and the '
  'final return&rsquo;s own due date.',
  'Which tax years are outstanding? CRA&rsquo;s list is the one that governs, '
  'and a year assessed notionally still needs the real return before a '
  'clearance certificate will issue on it.',
  'Were all of those years quiet? A disposition, a dividend paid out or a '
  'single invoice makes that year a different return, and selling the '
  'corporation&rsquo;s remaining property on the way to dissolution is itself '
  'a disposition.',
  'Are the GST/HST and payroll accounts still open? An open account keeps '
  'expecting returns long after the corporation stopped trading, and a nil '
  'return is still a return.',
  'Is the corporation in good standing at its registry? One already dissolved '
  'for missed annual returns may need reviving before it can file, and '
  'reviving in order to dissolve properly is a longer road than dissolving '
  'properly once.',
  'Who signs, and will they still be in office? One Form T183CORP is signed '
  'for each tax year transmitted, by an officer of the corporation, and the '
  'last of them is signed at the end of a sequence that can run for weeks.'],
 warn=PENALTY_BLOCK,
 warn2=('A clearance certificate is not compulsory. Distributing the '
        'corporation&rsquo;s property without one leaves the directors '
        'personally liable for amounts CRA assesses afterwards, which is the '
        'reason step 4 sits where it does rather than at the end.'),
 q_after=(
  'The <a href="' + SITE + '/answers/can-i-dissolve-my-corporation-with-'
  'unfiled-t2-returns/">answer on dissolving with unfiled returns</a> takes '
  'the second question, the <a href="' + SITE + '/tools/'
  'clearance-certificate-requirement-checker/">clearance certificate '
  'requirement checker</a> takes step 4, and the '
  '<a href="' + SITE + '/tools/final-t2-return-due-date-calculator/">final T2 '
  'due date calculator</a> takes the first.'),
 q_info=(
  'The outstanding years and the final stub-period return are prepared here by '
  'Gondaliya CPA Professional Corporation, a registered EFILE electronic '
  'filer, in the order above, so that each return opens on balances the '
  'previous one established.'),
 dark_h2='The Returns the Sequence Needs',
 dark_sub=PRICE + ', for each quiet year and for the quiet final period.',
 cards=[
  ('The stub period is a tax year',
   'From the last year-end to the dissolution date, however short that is. It '
   'carries the same GIFI balance sheet and the same shareholder schedule as a '
   'full year would.'),
  ('Oldest first, final last',
   'The final return is prepared last, because it closes balances every '
   'earlier year carried forward into it. The order is not a preference.'),
  ('Where a year was not quiet',
   'A disposition, a dividend or a gain on winding up makes that year a '
   'different return. Gondaliya CPA Professional Corporation handles it at '
   'gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('Can a corporation be dissolved with unfiled T2 returns?',
   'The registry may let the articles through, but CRA will not issue a '
   'clearance certificate, and distributing without one leaves the directors '
   'exposed. In practice the unfiled years come first.'),
  ('Is a final return different from an ordinary nil return?',
   'Only in the period it covers. A final T2 for a quiet stub period is a nil '
   'return over a short period and is prepared the same way.'),
  ('How short can the final period be?',
   'As short as the dissolution date makes it. A corporation dissolved three '
   'weeks after its year-end files a three-week final return.'),
  ('Is a clearance certificate compulsory?',
   'No, and that is exactly why it matters. Without it the directors carry '
   'personal liability for what CRA later assesses against the corporation.'),
  ('What happens to the GST/HST account?',
   'It stays open and keeps expecting returns until it is closed, and a nil '
   'return counts as one. Closing it is step 3 and follows the final filings '
   'on that account.'),
  ('Can a dissolved corporation still file?',
   'A return can be filed for a period before dissolution. Where the '
   'corporation was dissolved for missed annual returns rather than '
   'deliberately, reviving it is often needed first.'),
  ('Does dissolving clear the unfiled years?',
   'No. Dissolution does not close an open tax year, and the obligation does '
   'not end with the corporation&rsquo;s legal existence.'),
  ('The corporation still holds property.',
   'It is distributed at step 5, after the certificate. Selling it on the way '
   'there is a disposition, so that year is not nil and goes to '
   'gondaliyacpa.ca at ' + OVERFLOW + '.')],
))

# ------------------------------------------------------ 6, short first year
# The one page of the four that does not carry the qualification block: it does
# not discuss late filing, so plan line 392 does not reach it and the block
# would be padding.
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-for-a-short-first-tax-year',
 appendix='/best-way-to-file-a-nil-t2-for-a-short-first-tax-year/',
 h1='Filing a Nil T2 for a Short First Tax Year',
 h1_html='Filing a Nil T2 for a <span>Short First Tax Year</span>',
 title='Filing a Nil T2 for a Short First Tax Year',
 desc=('A first tax year can be any length up to 53 weeks, and the first '
       'return is what fixes the year-end. What the first return adds and when '
       'it falls due.'),
 kw='nil t2 for a short first tax year',
 eyebrow='First Tax Year &#183; Nil T2 Return &#183; Canada',
 hero_sub=('The first return is where the year-end gets set, and it can be set '
           'short on purpose. What that changes, and what it does not.'),
 btn2=('/tools/53-week-first-tax-year-checker/', '53-Week First Year Checker'),
 quick_answer=(
  'A corporation&rsquo;s first tax year runs from the date on its certificate '
  'of incorporation to the year-end it chooses, and it may be any length up to '
  '53 weeks. The first return is what fixes that year-end on CRA&rsquo;s '
  'record, so a short first year is a decision rather than a problem, and it is '
  'taken once. A first return carries Schedule 24 and opens its balance sheet '
  'from the incorporation figures rather than from a prior return. It falls due '
  'six months after the year-end whatever the length of the period, and a '
  'quiet first year is ' + PRICE + '.'),
 lead_h2='The First Return Sets the Year-End, and That Happens Once',
 lead_paras=[
  'A new corporation has no year-end until it files. Incorporation gives it a '
  'start date and nothing more, and the year-end on the first T2 is what '
  'CRA records from then on. That is why the first return is the one worth '
  'deciding rather than defaulting: every later deadline, every later period '
  'and every later opening balance descends from it.',
  'The only hard limit is length. A first tax year may not run beyond 53 '
  'weeks, so a corporation incorporated in March cannot choose a year-end the '
  'following June. Inside that limit a short first period is entirely ordinary '
  'and often deliberate: a three-month first year gets the first return out of '
  'the way and lines the corporation up on a calendar or seasonal cycle for '
  'every year after it.',
  'What the length does not touch is the content. A quiet three-week first '
  'year and a quiet 52-week first year carry the same documents. The '
  '<a href="' + SITE + '/guides/first-year-t2-filing/">guide to first-year T2 '
  'filing</a> covers the return and the <a href="' + SITE + '/guides/'
  'choosing-and-changing-a-fiscal-year-end/">guide to choosing and changing a '
  'fiscal year-end</a> covers the decision, which is considerably harder to '
  'undo than to make.'],
 table_h2='Four First Periods, and What Each One Needs',
 table_id='first-periods',
 heads=['The first period', 'Is it one tax year', 'What the first return adds',
        'When it falls due'],
 rows=[
  (('Incorporation to a chosen year-end inside 53 weeks',
    'Yes, and it is the corporation&rsquo;s first tax year',
    'Schedule 24, and a balance sheet opening from the incorporation figures',
    'Six months after the chosen year-end'), True),
  (('A deliberately short first period, say three months',
    'Yes. Length does not change its status',
    'The same, over a shorter period',
    'Six months after that short year-end'), True),
  (('A period running beyond 53 weeks',
    'No. It has to be split, and the first part is the first tax year',
    'Two returns, the second opening on the first one&rsquo;s closing balances',
    'Six months after each of the two year-ends'), False),
  (('A year-end changed during the first year',
    'Yes, but it creates a second short period in the same calendar year',
    'Two returns, and in most cases CRA&rsquo;s agreement to the change',
    'Six months after each year-end'), False)],
 table_after=[
  'The third row is the one that catches people. A corporation incorporated in '
  'January that files its first return to the following March has not chosen a '
  'fourteen-month first year. It has two tax years, and the second return is '
  'outstanding if it was never filed.',
  'Nothing in the last column moves with the length of the period. The filing '
  'deadline is six months after the year-end whether the period ran three '
  'weeks or 53, and where there is tax the balance-due date stands on its own '
  'separate footing.'],
 table_info=(
  'A quiet first year of any length is the ordinary nil return at our '
  '<a href="' + SITE + '/pricing/nil-t2-filing-cost/">published fee</a>. Where '
  'a period has to be split into two returns, each is its own tax year at that '
  'fee.'),
 q_h2='Five Things to Decide or Check on a First Return',
 q_intro=('The first two are decisions rather than checks, and they are the '
          'ones that are awkward to revisit:'),
 questions=[
  'What year-end do you actually want? The first return fixes it, and changing '
  'it afterwards needs a reason CRA accepts rather than a preference. A '
  'year-end matching the business cycle is worth more than one matching the '
  'month of incorporation.',
  'Is the period inside 53 weeks? Count from the date on the certificate of '
  'incorporation, not from the first bank transaction, the first invoice or '
  'the day the idea started.',
  'Where does the opening balance sheet come from? There is no prior return to '
  'carry forward, so share capital as issued on incorporation, any amount a '
  'founder put in and any incorporation costs are the opening position.',
  'Was the corporation genuinely quiet? A first year holding a single invoice, '
  'a grant received or interest on the opening deposit is not nil, whatever '
  'the size of the figure.',
  'Is Schedule 24 included? The first return reports the corporation&rsquo;s '
  'shareholders and its status at the start of its existence, and it is filed '
  'on the first return only.'],
 warn=('A short first tax year is a tax year and carries a filing obligation '
       'like any other. A corporation that incorporated, chose a three-month '
       'first period and then did nothing for two years owes three returns, '
       'not one.'),
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/first-t2-year-end-options-generator/">first '
  'year-end options generator</a> lays out the dates the 53-week limit leaves '
  'open, the <a href="' + SITE + '/tools/schedule-24-first-return-checker/">'
  'Schedule 24 first return checker</a> takes the last question, and the '
  '<a href="' + SITE + '/answers/when-should-i-file-my-first-t2-after-'
  'incorporating/">answer on when the first T2 is due</a> takes the deadline.'),
 q_info=(
  'First returns are prepared here by Gondaliya CPA Professional Corporation, '
  'a registered EFILE electronic filer, with the chosen year-end confirmed in '
  'writing before transmission, because the transmission is what puts it on '
  'the record.'),
 dark_h2='A Quiet First Year, Whatever Its Length',
 dark_sub=PRICE + ', for a first period of three weeks or of 53.',
 cards=[
  ('Schedule 24 is inside the fee',
   'The first-return schedule is filed once, on the first return, and it is '
   'part of the price rather than something added to it.'),
  ('The opening figures come from incorporation',
   'Share capital as issued, any amount the founder put in, and incorporation '
   'costs where they are carried. There is no prior return to copy from.'),
  ('A split period is two returns',
   'Where the first period runs past 53 weeks it becomes two tax years, each '
   'at one price, prepared in order.')],
 faq=[
  ('How long can a first tax year be?',
   'Up to 53 weeks from the date of incorporation. Anything longer is not one '
   'tax year and has to be split in two.'),
  ('Can a short first year be chosen on purpose?',
   'Yes, and it is common. A short first period puts the year-end where the '
   'business wants it from then on, and the return covering it is the same '
   'return a full year would carry.'),
  ('When is the first return due?',
   'Six months after the year-end chosen, whatever the length of the period '
   'that ran up to it.'),
  ('What actually sets the year-end?',
   'The first return. Nothing is on CRA&rsquo;s record until one is filed, '
   'which is why the first is worth deciding deliberately.'),
  ('Can the year-end be changed later?',
   'It needs a reason CRA accepts rather than a preference, and it creates a '
   'short period in the year it changes. Deciding once on the first return '
   'avoids both.'),
  ('What is Schedule 24?',
   'The first-return schedule. It reports the corporation&rsquo;s shareholders '
   'and its status at the start of its existence, and it is filed on the first '
   'return and not again.'),
  ('There were incorporation costs. Is the year still nil?',
   'A year with costs and no income has figures on its income statement, so it '
   'is not nil in the strict sense. The <a href="' + SITE + '/tools/'
   'expenses-only-year-checker/">expenses-only year checker</a> settles which '
   'of the two the first year was.'),
  ('The first year had one invoice in it.',
   'Then it is not a nil year, whatever the amount. That return is handled by '
   'Gondaliya CPA Professional Corporation at gondaliyacpa.ca at '
   + OVERFLOW + '.')],
))

# ------------------------------------------------------- 7, outside Canada
# Non-resident exposure is the subject, so the qualification block belongs here
# and the $25.00 daily charge inside it is the page's own point rather than
# boilerplate.
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-when-you-live-outside-canada',
 appendix='/best-way-to-file-a-nil-t2-when-you-live-outside-canada/',
 h1='Filing a Nil T2 From Outside Canada',
 h1_html='Filing a Nil T2 From <span>Outside Canada</span>',
 title='Filing a Nil T2 From Outside Canada',
 desc=('Where the directors live does not change a Canadian '
       'corporation&rsquo;s filing obligation. It changes the signing, the '
       'residence question and the late exposure. Four situations.'),
 kw='file a nil t2 from outside canada',
 eyebrow='Outside Canada &#183; Nil T2 Return &#183; Canada',
 hero_sub=('A Canadian corporation files wherever its directors live. What '
           'moves is the signing, the residence question and the exposure for '
           'filing late.'),
 btn2=('/tools/non-resident-corporation-filing-checker/',
       'Non-Resident Filing Checker'),
 quick_answer=(
  'A corporation incorporated in Canada files a T2 for every tax year wherever '
  'its directors live, and a quiet year is a nil return like any other. Living '
  'abroad changes three things rather than the obligation: Form T183CORP is '
  'signed and returned from wherever the officer is, the corporation may have '
  'become non-resident for tax purposes if its central management moved with '
  'the board, and a non-resident-owned corporation filing late is exposed to a '
  'daily charge that a nil return does not otherwise attract. A quiet year is '
  + PRICE + '.'),
 lead_h2='The Corporation&rsquo;s Residence Is Not the Director&rsquo;s',
 lead_paras=[
  'Two different residences are easy to run together. A corporation '
  'incorporated under the federal act or a provincial one is a Canadian '
  'corporation and stays one wherever its shareholders move to. Where it is '
  'resident for tax purposes is a separate question, settled by where its '
  'central management and control actually sit, and that can move when the '
  'board does.',
  'For a quiet corporation the practical consequence is small but specific. The '
  'return is the same nil return it always was. What changes is that the '
  'officer signing Form T183CORP signs from abroad, that the correspondence '
  'address CRA holds has often gone stale, and that a non-resident-owned '
  'corporation carries a daily charge for filing late which a Canadian-owned '
  'one does not.',
  'What is worth settling before anything else is which of the four situations '
  'below applies, because one of them removes the T2 obligation altogether and '
  'three do not. The <a href="' + SITE + '/guides/'
  'non-resident-owned-corporation-nil-filing/">guide to non-resident-owned '
  'corporation nil filing</a> carries the detail, and the '
  '<a href="' + SITE + '/tools/carrying-on-business-in-canada-checker/">'
  'carrying on business in Canada checker</a> settles the only row where the '
  'answer is no.'],
 table_h2='Four Situations, and What Each One Owes',
 table_id='four-situations',
 heads=['The situation', 'Is a T2 owed', 'What changes about it',
        'The exposure for filing late'],
 rows=[
  (('A Canadian corporation with one or more directors living abroad',
    'Yes, for every tax year',
    'Nothing about the return itself. The signature arrives from abroad',
    'The ordinary position for a quiet year'), True),
  (('A Canadian corporation whose central management has moved abroad',
    'Yes, for every tax year',
    'It may now be non-resident for tax purposes, which is worth settling '
    'rather than assuming',
    'The daily charge below can apply'), False),
  (('A corporation incorporated abroad that carries on business in Canada',
    'Yes, on the Canadian activity',
    'It is not a nil return: there is activity to report',
    'The daily charge below applies'), False),
  (('A corporation incorporated abroad with no Canadian activity, property or '
    'account',
    'No T2 is owed',
    'Nothing to file federally, and nothing on this site to buy',
    'None, because no return falls due'), False)],
 table_after=[
  'The fourth row is the only one that removes the obligation, and it is '
  'narrower than it looks. A Canadian bank account, Canadian real property or '
  'a disposition of taxable Canadian property each put the corporation back '
  'into one of the first three rows.',
  'The third row is not a quiet year at all. A corporation carrying on '
  'business in Canada has activity to report, so the fee on this site does not '
  'reach it and the return is handled at gondaliyacpa.ca at ' + OVERFLOW
  + '.'],
 table_info=(
  'Rows one and two are quiet years at our <a href="' + SITE + '/pricing/'
  'nil-t2-filing-cost/">published fee</a> for each tax year, signed from '
  'wherever the officer happens to be. Row three is a different return and row '
  'four is no return at all.'),
 q_h2='Six Things to Check From Abroad',
 q_intro=('The first three decide which row applies. The last three are the '
          'practical obstacles that actually hold up a filing from overseas:'),
 questions=[
  'Where was the corporation incorporated? A federal or provincial '
  'certificate makes it a Canadian corporation, and that does not move with '
  'the shareholders&rsquo; address.',
  'Where do the directors meet and decide? Central management and control is '
  'where residence for tax purposes is settled, and a board that has moved '
  'abroad has taken that with it.',
  'Is there any Canadian activity, real property or bank account? Any one of '
  'the three puts a corporation incorporated abroad into the filing population '
  'whatever its management does.',
  'Which officer can sign? Form T183CORP is signed by an officer of the '
  'corporation, and that officer sitting in another time zone is a scheduling '
  'matter rather than a legal one.',
  'Is the address CRA holds current? Correspondence goes to the address on the '
  'record, a demand to file included, and a demand nobody opened still has a '
  'date on it.',
  'Is the corporation non-resident-owned? The daily charge below attaches to '
  'that status, so it is worth establishing before a filing is left for '
  'another month.'],
 warn=PENALTY_BLOCK,
 warn2=('Everything on this page assumes the corporation was quiet. Where '
        'there was Canadian activity, a disposition of taxable Canadian '
        'property or a treaty position to take, the return is not a nil return '
        'and the fee here does not cover it.'),
 q_after=(
  'The <a href="' + SITE + '/tools/permanent-establishment-checker/">permanent '
  'establishment checker</a> takes the third question, the '
  '<a href="' + SITE + '/tools/non-resident-t2-penalty-calculator/">'
  'non-resident penalty calculator</a> puts a figure on the daily charge, and '
  'the <a href="' + SITE + '/answers/can-i-e-sign-a-t183corp/">answer on '
  'signing Form T183CORP electronically</a> takes the fourth.'),
 q_info=(
  'Returns for corporations whose officers are abroad are prepared and '
  'transmitted in Canada by Gondaliya CPA Professional Corporation, a '
  'registered EFILE electronic filer. Form T183CORP is signed on a secure '
  'screen, which works from any time zone, and no Canadian address is needed '
  'to sign it.'),
 dark_h2='A Quiet Year, Signed From Anywhere',
 dark_sub=PRICE + ', with the signature taken on a secure screen.',
 cards=[
  ('No Canadian address needed to sign',
   'Form T183CORP is signed on screen by an officer of the corporation, '
   'wherever that officer is, and one is signed for each tax year '
   'transmitted.'),
  ('Prepared and transmitted in Canada',
   'The return is prepared here and transmitted by a registered EFILE '
   'electronic filer. The corporation&rsquo;s CRA credentials are never asked '
   'for, never shared and never used offshore.'),
  ('Where the year was not quiet',
   'Canadian activity, a disposition of taxable Canadian property or a treaty '
   'position make it a different return, handled at gondaliyacpa.ca at '
   + OVERFLOW + '.')],
 faq=[
  ('I live abroad. Does my Canadian corporation still have to file?',
   'Yes, for every tax year. Where the directors live does not touch the '
   'obligation, and a quiet year is a nil return as it would be at home.'),
  ('Can Form T183CORP be signed from another country?',
   'Yes. It is signed on a secure screen by an officer of the corporation, and '
   'no Canadian address or presence is needed for it.'),
  ('Is my corporation non-resident now that I have moved?',
   'It may be. Residence for tax purposes follows central management and '
   'control rather than the place of incorporation, so a board meeting abroad '
   'has moved it. It is worth settling rather than assuming either way.'),
  ('What is the daily charge?',
   'It falls on a non-resident-owned corporation that files late: $25.00 per '
   'day up to $2,500.00. It sits apart from the percentage penalty, which a '
   'true nil return does not attract.'),
  ('My corporation was incorporated abroad and does nothing in Canada.',
   'Then no T2 falls due and there is nothing on this site to buy. A Canadian '
   'bank account, Canadian real property or a disposition of taxable Canadian '
   'property would each change that.'),
  ('Does the time difference slow the filing down?',
   'Only the signature step, and only by as long as it takes the officer to '
   'open the screen. Preparation and transmission run in Canadian business '
   'hours either way.'),
  ('Do I need a representative in Canada?',
   'Not in order to file. A registered EFILE electronic filer transmits the '
   'return against the signed Form T183CORP, and the officer who signs can be '
   'anywhere.'),
  ('I missed several years while I was abroad.',
   'Each is its own return, prepared oldest first at one price for each tax '
   'year. For a non-resident-owned corporation the daily charge makes acting '
   'sooner worth more than it is for a Canadian-owned one.')],
))

# --------------------------------------------------------- 8, records lost
# A catch-up page, so the qualification block belongs on it. The table is the
# only one in the family whose last column is a yes/no verdict rather than a
# fact: the question the page exists to answer is whether a missing file stops
# the filing, and for five of the six rows it does not.
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-when-you-have-lost-your-records',
 appendix='/best-way-to-file-a-nil-t2-when-you-have-lost-your-records/',
 h1='Filing a Nil T2 When the Records Are Gone',
 h1_html='Filing a Nil T2 When the <span>Records Are Gone</span>',
 title='Filing a Nil T2 When the Records Are Gone',
 desc=('A quiet year needs six figures, and each of them can be rebuilt from '
       'somewhere other than the file that went missing. Where each one comes '
       'from.'),
 kw='file a nil t2 without records',
 eyebrow='Missing Records &#183; Nil T2 Return &#183; Canada',
 hero_sub=('A quiet year needs six figures, not a filing cabinet. Where each '
           'of the six comes from once the originals are gone.'),
 btn2=('/tools/nil-t2-document-checklist-checker/', 'Document Checklist'),
 quick_answer=(
  'A quiet year needs remarkably little: the year-end date, the list of '
  'outstanding years, share capital as issued, any shareholder loan balance, '
  'retained earnings brought forward and the previous closing balance sheet. '
  'Every one of those can be rebuilt from a source other than the records that '
  'went missing, because CRA holds the filing history, the registry holds the '
  'incorporation documents and the bank holds the account history. Missing '
  'paperwork delays a quiet year. It very rarely prevents one. Each year is '
  + PRICE + '.'),
 lead_h2='A Quiet Year Needs Six Figures, Not a Filing Cabinet',
 lead_paras=[
  'The worry is reasonable and usually misplaced. A corporation that traded '
  'would need its invoices, its bank reconciliations and its expense records '
  'in order to file, and losing those is a serious problem. A corporation that '
  'did nothing needs the position rather than the transactions, because there '
  'were no transactions to record.',
  'That position comes to six figures, and not one of them originates in the '
  'corporation&rsquo;s own bookkeeping. Share capital comes from the '
  'incorporation documents. The filing history comes from CRA. The previous '
  'closing balance sheet comes from the last return that was filed. The '
  'shareholder loan balance comes from the bank, or from the absence of any '
  'movement in it. Retained earnings carry forward arithmetically from that '
  'last return, because nothing happened to change them.',
  'What does not survive the records going missing is the confidence that the '
  'year was quiet, and that is the thing to establish first rather than '
  'assume. The <a href="' + SITE + '/guides/'
  'catch-up-unfiled-corporate-tax-returns/">guide to catching up unfiled '
  'corporate tax returns</a> covers the sequence and the '
  '<a href="' + SITE + '/guides/gifi-schedules-100-125-141/">guide to the GIFI '
  'schedules</a> covers what the balance sheet has to show.'],
 table_h2='What the Return Needs, and Where It Comes From',
 table_id='where-from',
 heads=['What the return needs', 'Where it comes from once the file is gone',
        'If that is gone too', 'Does it stop the filing'],
 rows=[
  (('The corporation&rsquo;s year-end date',
    'The last return CRA assessed, or the first return if one was filed',
    'The incorporation date sets the outside limit, and CRA holds what was '
    'recorded',
    'No'), False),
  (('Which tax years are outstanding',
    'CRA, which holds the filing history for the corporation',
    'There is no second source, and there does not need to be',
    'No'), False),
  (('Share capital as issued',
    'The articles of incorporation, held by the registry',
    'The registry reissues them on request',
    'No'), False),
  (('The previous closing balance sheet',
    'The last T2 that was filed and assessed',
    'Where no return was ever filed, the opening position is built from '
    'incorporation instead',
    'No'), False),
  (('Any shareholder loan balance',
    'The bank account history, and the last filed balance sheet',
    'A balance that cannot be established is reported as it is understood, '
    'with the basis recorded',
    'Not usually'), False),
  (('Retained earnings brought forward',
    'Arithmetic from the previous return: nothing happened, so nothing '
    'changed',
    'The same as the row above it',
    'No'), False)],
 table_after=[
  'The last column is the point of the table. Five of the six are recoverable '
  'from a third party who still holds them, and the one that is not, the '
  'shareholder loan, is a balance rather than a transaction history. A quiet '
  'year is unusually robust against lost paperwork for exactly that reason.',
  'What the table cannot settle is whether the year was quiet. That is a '
  'question about what happened rather than about what was kept, and the bank '
  'statements usually answer it: an account with no movement across a tax year '
  'is strong evidence, and an account with movement in it means the year was '
  'not nil.'],
 table_info=(
  'Rebuilding the position is inside our <a href="' + SITE + '/pricing/'
  'nil-t2-filing-cost/">published fee</a> for a quiet year. There is no '
  'separate charge for a year whose paperwork has gone. Where the '
  'reconstruction shows the year was not quiet, it becomes a different return '
  'and is quoted rather than priced here.'),
 q_h2='Six Places to Look Before Concluding Anything Is Lost',
 q_intro=('In this order. The first three cost nothing and usually produce '
          'most of what a quiet year needs:'),
 questions=[
  'CRA&rsquo;s record of the corporation. It holds which years were filed, '
  'which were assessed and which were assessed notionally, and that list is '
  'what sets the scope of the work.',
  'The last T2 that was filed, as CRA assessed it. Its closing balance sheet '
  'is the opening balance sheet of the oldest year now outstanding.',
  'The registry the corporation was incorporated under. The articles, the '
  'share structure and the annual return history are all held there and can be '
  'reissued.',
  'The bank. Statements establish the shareholder loan movement and, more '
  'importantly, whether anything happened in the year at all.',
  'The accountant or bookkeeper who last acted. A professional keeps working '
  'papers for years after an engagement ends, and asking costs less than '
  'rebuilding.',
  'The minute book, wherever it physically sits. Share certificates, director '
  'resolutions and the register are what Schedule 50 reports, and a missing '
  'minute book is a corporate problem as well as a tax one.'],
 warn=PENALTY_BLOCK,
 warn2=('Nothing on a return is invented to fill a gap. Where a figure '
        'genuinely cannot be established it is reported as it is understood '
        'and the basis for it is recorded, which is a different thing from a '
        'guess presented as a fact.'),
 q_after=(
  'The <a href="' + SITE + '/answers/how-do-i-find-out-which-t2-years-are-'
  'outstanding/">answer on finding which years are outstanding</a> takes the '
  'first place to look, the <a href="' + SITE + '/tools/'
  'retained-earnings-rollforward-calculator/">retained earnings rollforward '
  'calculator</a> takes the last row of the table, and the '
  '<a href="' + SITE + '/tools/share-capital-reporting-checker/">share capital '
  'reporting checker</a> takes the third.'),
 q_info=(
  'Where the paperwork is incomplete, Gondaliya CPA Professional Corporation, '
  'a registered EFILE electronic filer, establishes the position from the '
  'sources above before anything is transmitted, and says plainly which '
  'figures rest on a reconstruction.'),
 dark_h2='A Quiet Year With the Paperwork Missing',
 dark_sub=PRICE + ', with the reconstruction inside the fee.',
 cards=[
  ('No surcharge for a missing file',
   'A quiet year whose records are gone costs the same as one whose records '
   'are in order. The work is looking up six figures, not rebuilding a set of '
   'books.'),
  ('Five of the six sit with somebody else',
   'CRA, the registry and the bank hold what a quiet year needs. The '
   'corporation&rsquo;s own file is the least important of the sources.'),
  ('If it turns out not to have been quiet',
   'Movement in the bank account means the year had activity in it, and that '
   'return is handled at gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('I have no records at all. Can the year still be filed?',
   'Almost always, if it was quiet. The six figures a quiet year needs come '
   'from CRA, the registry, the bank and the last filed return rather than '
   'from the corporation&rsquo;s own file.'),
  ('How do I find out which years are outstanding?',
   'CRA holds the filing history and that list governs. What the directors '
   'remember is a starting point and is commonly wrong in both directions.'),
  ('The minute book is lost. Does that stop the return?',
   'Not the T2. Schedule 50 reports the shareholders and the registry holds '
   'the share structure. A lost minute book is corporate housekeeping to put '
   'right separately.'),
  ('What if no return was ever filed at all?',
   'Then the opening position is built from the incorporation documents rather '
   'than from a previous return, and the first return carries Schedule 24.'),
  ('Can the old returns be obtained from CRA?',
   'A representative the corporation has put on its account can see the '
   'filing history and the assessments. That is the first step where the '
   'corporation&rsquo;s own copies have gone.'),
  ('Is there an extra charge for rebuilding the figures?',
   'No. A quiet year with missing paperwork is the same fee as any other quiet '
   'year, because the work is the same six lookups.'),
  ('How is it shown that the year was quiet?',
   'Bank statements showing no movement across the period are the usual '
   'evidence. They settle the opposite case just as well, which is the more '
   'important use of them.'),
  ('The bank account was closed years ago.',
   'Banks keep account history for years after closure and will produce it on '
   'request. Where they cannot, the last filed balance sheet and the absence '
   'of any later assessment are what remain.')],
))

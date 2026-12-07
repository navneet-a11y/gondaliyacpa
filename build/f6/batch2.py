"""Family 6 batch 2: the first four Appendix A listicles, after the pilot.

THE SLUGS. Appendix A lists 38 root-level F6 slugs, 19 beginning
`best-way-to-` and 19 beginning `cheapest-way-to-`. The `nil_listicle` post
type is registered with rewrite slug `best` (plan line 313), so the only URL
the CPT can produce is `/best/<slug>/`, and `/best/best-way-to-.../` would
carry the word twice. The plan's own `/best/<listicle>/` examples strip the
leading word: line 1144 gives `/best/ways-to-catch-up-unfiled-corporate-tax-
returns/` and `/best/order-to-file-six-unfiled-t2-years/`, and line 1167
titles the first of those "Best Ways to Catch Up Unfiled Corporate Tax
Returns". So the Appendix A slug minus its leading `best-` is the form the
plan itself uses, and it is the form used here. Logged as a deviation, the
same one the pilot logged.

WHY THESE FOUR AND NOT THE FIRST FOUR LINES. Appendix A's first four
`best-way-to-` subjects are online, dormant, numbered company and holding
company, and the middle two are close to the same page twice. F1 batches 11
and 12 measured what clustering costs, so these four take one subject from
each of four different problem shapes, and each page's TABLE IS BUILT ON ITS
OWN AXIS rather than on a shared one:

  online          the two electronic channels CRA accepts
  holding company what the corporation did in the year, and whether it is nil
  back years      how many years are open
  demand letter   which stage of CRA contact has been reached

That is the lever that moves the similarity measure, and it is also what makes
each page worth reading on its own.

THE CHEAPEST-WAY HALF IS DELIBERATELY NOT STARTED. 19 of the 38 slugs begin
`cheapest-way-to-`, and a page answering "what is the cheapest published
route" is a harder case under CPA Ontario Rule 217 than one answering "how to
choose" or "how to file". That is one question for Sharad Gondaliya rather
than 19 pages, and it is unresolved, so all four here are `best-way-to-`
subjects.

RULE 8 IS STRUCTURAL ON THE HOLDING PAGE. Its table is five rows of what the
corporation did in the year, and four of the five say the year is NOT nil and
route to gondaliyacpa.ca. The page tells most of its own visitors they are not
buying a nil return, which is what rule 8 requires and what is true.

NO APOSTROPHE IS WRITTEN AS AN ASCII QUOTE. WordPress texturizes a straight
quote into a curly one on output, which breaks a byte-diff of the live page
against the build (F1 batch 12 recorded a whole sweep lost to this). Every
possessive here is &rsquo;, which passes through untouched.
"""

PRICE = '$300.00 plus applicable sales tax per tax year'
OVERFLOW = '$350.00 plus applicable sales tax per year'
REVIEWED = 'November 29, 2026'
ISO = '2026-11-29'
SITE = 'https://corpnilfilingfor300.ca'

DISCLAIMER = ('This page compares routes rather than providers. No competitor '
              'is named and no competitor price appears on it.')

# The qualification block, plan line 1590, published whole or not at all.
PENALTY_BLOCK = (
 'A true nil return carries no percentage late-filing penalty, because that '
 'penalty is a percentage of tax owing and the corporation owes $0.00. The '
 'unfiled year still stays open forever, invites a demand to file and an '
 'arbitrary assessment, blocks a clearance certificate and dissolution, and '
 'costs a non-resident-owned corporation $25.00 per day up to $2,500.00.')

PAGES = []

# ---------------------------------------------------------------- 1, online
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-online-in-canada',
 appendix='/best-way-to-file-a-nil-t2-online-in-canada/',
 h1='How to File a Nil T2 Return Online in Canada',
 h1_html='How to File a <span>Nil T2 Return</span> Online in Canada',
 title='How to File a Nil T2 Return Online in Canada',
 desc=('The two electronic channels CRA accepts for a nil T2 return, what '
       'permits each transmission and what comes back from each. No provider '
       'is named and none is ranked.'),
 kw='file a nil t2 online in canada',
 eyebrow='Filing Online &#183; Nil T2 Return &#183; Canada',
 hero_sub=('The two electronic channels CRA accepts, what each one needs '
           'before it will carry the return, and what comes back when it '
           'does.'),
 btn2=('/pricing/nil-t2-filing-cost/', 'What This Fee Covers'),
 quick_answer=(
  'Online is not one route but two. A corporation can transmit its own return '
  'through CRA Corporation Internet Filing, or a registered EFILE electronic '
  'filer can transmit it for the corporation against a signed Form T183CORP. '
  'Electronic filing is mandatory for virtually all corporations for a tax '
  'year beginning after 2023, so the open question is no longer whether to '
  'file online but which channel carries the return and who holds the '
  'credentials. The fee on this site is ' + PRICE + ', covering the return, '
  'its schedules where required, a CPA Ontario review and transmission by a '
  'registered EFILE electronic filer.'),
 lead_h2='Online Filing Is Two Channels, Not One Website',
 lead_paras=[
  'A web form is not the return. The return is a structured T2 data file with '
  'its GIFI schedules, and it reaches CRA through one of exactly two '
  'electronic channels. Everything else any website does is collect the facts '
  'that go into it, which is why two services with very different screens can '
  'transmit an identical return.',
  'The first channel is Corporation Internet Filing: the corporation '
  'transmits its own return using CRA-certified software and its own access. '
  'The second is transmission by a registered EFILE electronic filer, who '
  'sends the return for the corporation and holds a Form T183CORP signed by '
  'an officer permitting it. The difference between them is not quality. It '
  'is who holds the credentials and who is the party CRA deals with at the '
  'moment of transmission.',
  'Establish the channel before anything else, because it decides what gets '
  'signed and what comes back. Whether the year is nil at all is the prior '
  'question, and the <a href="' + SITE + '/tools/nil-t2-eligibility-checker/">'
  'nil T2 eligibility checker</a> settles that; the <a href="' + SITE +
  '/guides/how-to-file-a-nil-t2-return/">guide to filing a nil T2 return</a> '
  'sets out the sequence both channels follow.'],
 table_h2='The Channels, and What Each One Needs',
 table_id='the-channels',
 heads=['Channel', 'Who transmits', 'What permits it', 'What comes back'],
 rows=[
  (('CRA Corporation Internet Filing',
    'The corporation itself, through CRA-certified software',
    'The corporation&rsquo;s own CRA access or a web access code for the year',
    'A confirmation number on screen as the transmission completes'), False),
  (('A registered EFILE electronic filer transmits for the corporation',
    'The preparer, firm or service engaged to do it',
    'A Form T183CORP signed by an officer of the corporation',
    'A confirmation number the filer passes on'), False),
  (('Paper, in the narrow cases still permitted',
    'Canada Post',
    'The return as signed and mailed',
    'Nothing until CRA works through the paper return'), False),
  (('This service, transmitting as a registered EFILE electronic filer',
    'Gondaliya CPA Professional Corporation',
    'A Form T183CORP signed on a secure screen',
    'The CRA confirmation emailed within 3 business days'), True)],
 table_after=[
  'Read the second column before the third. Whoever transmits is the party CRA '
  'deals with for that transmission, and the third column is what lets them '
  'do it. A corporation transmitting its own return signs no Form T183CORP at '
  'all, because the form exists to permit somebody else to transmit.'],
 table_info=(
  'Our own figure is our <a href="' + SITE + '/pricing/nil-t2-filing-cost/">'
  'published fee</a>. The first three rows describe a channel rather than a '
  'price: what a route costs depends on who is engaged and what the year '
  'holds, and no figure placed in those rows would hold for everyone using '
  'them.'),
 q_h2='Six Things to Settle Before Anything Is Transmitted',
 q_intro=('Choosing a website answers none of these, and all six apply as '
          'much to transmitting the return yourself as to engaging someone:'),
 questions=[
  'Is the year-end on the return the corporation&rsquo;s actual year-end? A '
  'return transmitted for the wrong period files a year that was never open, '
  'and the year you meant to close stays outstanding.',
  'Does the GIFI balance sheet balance? Total assets have to equal '
  'liabilities plus equity before certified software will build a '
  'transmittable file, and a quiet year still carries share capital issued on '
  'incorporation, any shareholder loan and retained earnings brought forward.',
  'Who holds the CRA access? Corporation Internet Filing needs the '
  'corporation&rsquo;s own, and a web access code belongs to the corporation '
  'and the tax year rather than to a person.',
  'Is this one tax year or several? Each outstanding year is its own return '
  'and its own transmission. No channel carries two tax years at once.',
  'What happens if the transmission is refused? A refused transmission is not '
  'a filed return. The year stays exactly as open as it was, and the refusal '
  'reason has to be cleared before the return will go.',
  'Which filings never travel on this channel? An Ontario annual return, a '
  'federal Corporations Canada annual return at $12.00, an Alberta AT1, a '
  'Quebec CO-17 and a nil GST/HST or payroll filing each go their own way '
  'whatever happens to the T2.'],
 warn=('A corporation may transmit its own return through Corporation '
       'Internet Filing without engaging anyone. Nothing here should be read '
       'as saying a nil T2 requires an accountant.'),
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/mandatory-t2-efile-checker/">mandatory '
  'electronic filing checker</a> settles whether the corporation sits inside '
  'the mandatory rule, the <a href="' + SITE + '/tools/'
  'efile-rejection-reason-checker/">rejection reason checker</a> takes the '
  'fifth question, and the <a href="' + SITE + '/tools/'
  't183corp-signature-requirement-checker/">T183CORP signature requirement '
  'checker</a> says who inside the corporation can sign the form in the '
  'second row.'),
 q_info=(
  'Returns on this site are prepared and transmitted in Canada by Gondaliya '
  'CPA Professional Corporation, a registered EFILE electronic filer. The '
  'corporation&rsquo;s own CRA credentials are never asked for, never shared '
  'and never used offshore.'),
 dark_h2='What Comes Back on This Channel',
 dark_sub='One price for one tax year: ' + PRICE + '.',
 cards=[
  ('A confirmation, not a submission',
   'Transmission returns a CRA confirmation number, emailed to you within 3 '
   'business days. It is the evidence that the year is closed, and a '
   'submitted web form is not evidence of anything.'),
  ('One Form T183CORP for each year',
   'Signed on a secure screen. The form permits the transmission of one '
   'return for one period, so four open years are four signatures.'),
  ('What sits outside it',
   'A year that was not quiet, and every filing that is not the federal '
   'return. Those years are handled at gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('Can a nil T2 still be filed on paper?',
   'Only in the narrow cases still permitted. Electronic filing is mandatory '
   'for virtually all corporations for a tax year beginning after 2023, so '
   'paper is an exception rather than one of two equal options.'),
  ('Do I need a web access code?',
   'Only to transmit the return yourself through Corporation Internet Filing. '
   'Where a registered EFILE electronic filer transmits it, no code is used '
   'and a signed Form T183CORP takes its place.'),
  ('Is the web form the return?',
   'No. The form gathers the facts; the return is the structured T2 file with '
   'its GIFI schedules that reaches CRA. The screens differ between services '
   'far more than the returns do.'),
  ('How soon does the confirmation arrive?',
   'Transmission is immediate and returns a confirmation number at once. On '
   'this site it reaches you by email within 3 business days of the signed '
   'Form T183CORP coming back.'),
  ('Can one transmission cover several years?',
   'No. One transmission carries one return for one period. Open years go one '
   'after another, oldest first, and each needs its own signed Form '
   'T183CORP.'),
  ('What if CRA refuses the transmission?',
   'The year stays open. A refusal names its reason, the reason is cleared, '
   'and the return goes again. Nothing about the year changes until a '
   'transmission is accepted.'),
  ('Does this file the provincial return as well?',
   'No. Corporation Internet Filing and the electronic filer channel both '
   'carry the federal return and nothing else. Alberta administers its own '
   'AT1 and Quebec its own CO-17, each on its own filing route.'),
  ('What if the year turns out not to be nil?',
   'The channel is unchanged but the return is not, and a file built as a nil '
   'return would transmit figures the year did not have. Investment income, '
   'rent and a dividend each bring schedules with them, and those years are '
   'quoted by Gondaliya CPA Professional Corporation at gondaliyacpa.ca at '
   + OVERFLOW + '.')],
))

# ------------------------------------------------------- 2, holding company
# Hard rule 8 is carried by the table itself: four of its five rows say the
# year is not nil and route to gondaliyacpa.ca. Most visitors arriving on this
# subject are not buying a nil return, and the page says so before it says
# anything else.
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-for-a-holding-company',
 appendix='/best-way-to-file-a-nil-t2-for-a-holding-company/',
 h1='Filing a T2 for a Holding Corporation With a Quiet Year',
 h1_html='Filing a T2 for a <span>Holding Corporation</span> With a Quiet Year',
 title='Filing a T2 for a Holding Corporation With a Quiet Year',
 desc=('A holding corporation that received a dividend, interest or rent is '
       'not nil. What makes a holding year genuinely quiet, and what the '
       'return carries when it is not.'),
 kw='nil t2 filing for a holding company',
 eyebrow='Holding Corporations &#183; T2 Return &#183; Canada',
 hero_sub=('Most holding corporations are not filing a nil return. What the '
           'corporation did in the year decides it, and five common years '
           'are set out below.'),
 btn2=('/inactive-holding-corporation-t2-filing/',
       'Inactive Holding Corporations'),
 quick_answer=(
  'A holding corporation that received a dividend, earned interest, collected '
  'rent or paid a dividend to its own shareholder is not nil, and no nil '
  'return describes its year. Investment income is income: it belongs on '
  'Schedule 7, dividends belong on Schedule 3, and Part IV tax can arise on '
  'what was received. A holding year is nil only where the corporation held '
  'its investments and received nothing at all from them, in which case the '
  'return is the balance sheet and little else. Quiet years of that kind are '
  'filed here at ' + PRICE + '. Every other year on this page is handled by '
  'Gondaliya CPA Professional Corporation at gondaliyacpa.ca at '
  + OVERFLOW + '.'),
 lead_h2='Holding Something Is Not the Same as Earning Nothing',
 lead_paras=[
  'The phrase that causes the trouble is &#8220;the corporation did not '
  'do anything&#8221;. A holding corporation usually does not trade, employ anyone or '
  'issue an invoice, and it is easy to read that as a quiet year. What '
  'matters for the return is narrower and harder: did anything come in.',
  'Shares sitting in a holding corporation can pay a dividend without anyone '
  'doing anything at all. Cash in a term deposit earns interest the same way. '
  'A property can be rented by a tenant who deals with a manager. In each '
  'case the corporation received income in the year, so the year is not nil, '
  'and a return priced and prepared as a nil return would be describing a '
  'year that did not happen.',
  'The reverse is also true and is often missed. A holding corporation that '
  'held shares which paid nothing, kept cash in a chequing account that paid '
  'no interest and owned no property had a genuinely quiet year, and its '
  'return is mostly its balance sheet. The '
  '<a href="' + SITE + '/tools/schedule-7-investment-income-calculator/">'
  'Schedule 7 investment income calculator</a> and the '
  '<a href="' + SITE + '/tools/schedule-3-dividends-paid-checker/">Schedule 3 '
  'dividends checker</a> settle which of the two it was, and the '
  '<a href="' + SITE + '/guides/how-to-file-a-nil-t2-return/">guide to filing '
  'a nil T2 return</a> covers the quiet case.'],
 table_h2='Five Holding Years, and Which of Them Is Nil',
 table_id='five-years',
 heads=['What the corporation did in the tax year', 'Is the year nil',
        'What the return has to carry', 'Where it is handled'],
 rows=[
  (('Held shares or cash and received nothing from either: no dividend, no '
    'interest, no fee',
    'The year can be nil',
    'The GIFI balance sheet, carrying the investment at cost, share capital '
    'and retained earnings brought forward',
    'This service, at ' + PRICE), True),
  (('Received a dividend from a connected corporation or any other',
    'The year is not nil',
    'Schedule 3 for dividends received, and Part IV tax where it applies',
    'gondaliyacpa.ca at ' + OVERFLOW), False),
  (('Earned interest on a deposit, a term deposit or a loan to a shareholder',
    'The year is not nil',
    'Schedule 7, which reports aggregate investment income',
    'gondaliyacpa.ca at ' + OVERFLOW), False),
  (('Owned a property that produced rent, even for part of the year',
    'The year is not nil',
    'The rental income, with Schedule 7 and the capital cost allowance '
    'schedule where it is claimed',
    'gondaliyacpa.ca at ' + OVERFLOW), False),
  (('Paid a dividend out to its own shareholder',
    'The year is not nil',
    'Schedule 3 for dividends paid, and a T5 slip for the shareholder',
    'gondaliyacpa.ca at ' + OVERFLOW), False)],
 table_after=[
  'Only the first row is a nil year, and it is the least common of the five. '
  'A holding corporation with investment income is not nil, a rental '
  'corporation is not nil, and an investment corporation is not nil, whatever '
  'the volume of activity looked like from the outside.',
  'The second column is the whole decision. Where it reads that the year is '
  'not nil, the right answer is not a cheaper return; it is the return the '
  'year actually calls for, which is why those four rows leave this site.'],
 table_info=(
  'The nil fee here is our <a href="' + SITE + '/pricing/nil-t2-filing-cost/">'
  'published fee</a> and it buys a return for a quiet year. Where a holding '
  'year carried income, the work is a different return and it is quoted by '
  'Gondaliya CPA Professional Corporation rather than priced on this site.'),
 q_h2='Five Questions That Decide a Holding Year',
 q_intro=('Answer these from the records before the fee matters, because four '
          'of the five answers move the year off this site:'),
 questions=[
  'Did any share held by the corporation pay a dividend in the year, '
  'including a dividend credited rather than paid out? A credited dividend is '
  'received, and the year is not nil.',
  'Did any cash balance earn interest? Interest of any size is investment '
  'income and belongs on Schedule 7, so a chequing account that paid a few '
  'dollars has ended the quiet year.',
  'Is there a loan to or from a shareholder, and did it carry interest? The '
  'balance alone sits on the balance sheet and keeps the year quiet; interest '
  'charged on it does not.',
  'Did the corporation dispose of anything, including a partial sale of a '
  'holding? A disposition brings a capital gain or loss into the year and '
  'Schedule 6 with it.',
  'Did the corporation pay a dividend out, or declare one? Paying a dividend '
  'is an act of the corporation and carries Schedule 3 and a T5, so the year '
  'is not nil even where nothing came in.'],
 warn=('A holding corporation with investment income is not nil. Nothing on '
       'this page offers a nil return for a year in which the corporation '
       'received a dividend, interest or rent, and the fee here does not '
       'cover one.'),
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/nil-t2-eligibility-checker/">nil T2 '
  'eligibility checker</a> runs all five questions in order, the '
  '<a href="' + SITE + '/tools/shareholder-loan-balance-checker/">shareholder '
  'loan balance checker</a> takes the third, and the '
  '<a href="' + SITE + '/answers/do-i-need-to-file-a-t2-if-my-corporation-had'
  '-no-activity/">answer on a corporation with no activity</a> covers the '
  'filing obligation itself, which does not depend on whether the year was '
  'quiet.'),
 q_info=(
  'Gondaliya CPA Professional Corporation is a registered EFILE electronic '
  'filer and handles both cases: the quiet holding year at the fee on this '
  'site, and the year with investment income at gondaliyacpa.ca. The same '
  'CPA Ontario member reviews each.'),
 dark_h2='The Quiet Holding Year, and What It Costs',
 dark_sub=PRICE + ', where the holding corporation received nothing in the '
          'year.',
 cards=[
  ('The balance sheet is the return',
   'A quiet holding year still reports the investment at cost, share capital '
   'issued on incorporation, any shareholder loan balance and retained '
   'earnings brought forward. Zero activity is not an empty return.'),
  ('Schedule 50 still applies',
   'The shareholder schedule is filed on a quiet year as on any other, and a '
   'holding corporation usually has a short and stable shareholder list.'),
  ('The year with income is quoted, not priced',
   'Dividends, interest, rent and dispositions are a different return. '
   'Gondaliya CPA Professional Corporation handles those at gondaliyacpa.ca '
   'at ' + OVERFLOW + '.')],
 faq=[
  ('Is a holding corporation ever nil?',
   'Yes, in the single case where it received nothing in the year: no '
   'dividend, no interest, no rent and no fee. That is the first row of the '
   'table above and it is the least common of the five.'),
  ('A dividend came in from my operating corporation. Is that nil?',
   'No. The year is not nil. A dividend received goes on Schedule 3, Part IV '
   'tax can arise on it, and the return is handled by Gondaliya CPA '
   'Professional Corporation at gondaliyacpa.ca at ' + OVERFLOW + '.'),
  ('What about a few dollars of bank interest?',
   'It is still investment income, and the year is not nil. The amount does '
   'not change what the return has to report, only how little difference it '
   'makes to the tax.'),
  ('My holding corporation owns a rental property.',
   'Then it is a rental corporation for the year and it is not nil. Rental '
   'income is income whoever manages the property and whatever the mortgage '
   'leaves behind.'),
  ('Does holding shares on its own create income?',
   'No. Holding is not earning. Shares that paid nothing, cash that earned '
   'nothing and property that produced nothing leave the year quiet, and that '
   'year is filed here.'),
  ('Does the quiet year still need Schedule 50?',
   'Yes. The shareholder schedule is required on a quiet year as on any '
   'other, and it is inside the fee on this site.'),
  ('Is an investment corporation the same as a holding corporation?',
   'For this purpose the label does not decide anything. What the corporation '
   'received in the year decides it, and an investment corporation that '
   'earned income is not nil.'),
  ('Can I file a quiet holding year myself?',
   'Yes. A corporation may file its own return. The questions above are the '
   'ones to settle first, whoever prepares it.')],
))

# ---------------------------------------------------------- 3, back years
# A catch-up page, so plan line 392 puts the whole late-filing qualification
# block on it: both sentences publish together or neither publishes.
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-for-multiple-back-years',
 appendix='/best-way-to-file-a-nil-t2-for-multiple-back-years/',
 h1='How to File Several Back Years of Nil T2 Returns',
 h1_html='How to File <span>Several Back Years</span> of Nil T2 Returns',
 title='How to File Several Back Years of Nil T2 Returns',
 desc=('Each outstanding tax year is its own return, filed oldest first so '
       'the closing balances of one open the next. What changes as the number '
       'of open years grows.'),
 kw='file multiple years of nil t2 returns',
 eyebrow='Back Years &#183; Nil T2 Returns &#183; Canada',
 hero_sub=('Four open years are four returns, not one catch-up filing. What '
           'changes between one open year and seven, and the order they go '
           'in.'),
 btn2=('/catch-up-nil-t2-filing/', 'Catch-Up Nil T2 Filing'),
 quick_answer=(
  'Each outstanding tax year is a separate return for a separate period, so a '
  'corporation with four quiet years behind it is filing four returns and '
  'signing four Forms T183CORP. They are prepared oldest first, because the '
  'closing balance sheet of one year is the opening balance sheet of the '
  'next, and a year filed out of sequence has to be built on figures that '
  'have not been established yet. What changes as the count grows is not the '
  'return but the surrounding position: the annual returns, the risk of a '
  'demand to file, and whether the records still exist. Each year is '
  + PRICE + ' here.'),
 lead_h2='The Count Changes the Problem, Not the Return',
 lead_paras=[
  'One quiet year and seven quiet years are the same return seven times over. '
  'Nothing about the T2 gets harder with age: the GIFI balance sheet, the '
  'shareholder schedule and the zero income statement are the same documents '
  'in the seventh year as in the first.',
  'What does change is everything around them. The balances have to be rolled '
  'forward through each year in order, so an error in the oldest return '
  'propagates through every one after it. By the fourth or fifth open year a '
  'demand to file is likely to have arrived, and the provincial or federal '
  'annual returns have almost always been missed alongside the tax returns, '
  'which is a separate default with its own consequence. Past six or seven '
  'years, the records needed to establish the opening position may no longer '
  'be anywhere.',
  'So the first task is not filing. It is establishing which years are '
  'actually outstanding and what the last filed return left behind. The '
  '<a href="' + SITE + '/tools/outstanding-returns-count-checker/">'
  'outstanding returns count checker</a> and the '
  '<a href="' + SITE + '/tools/catch-up-filing-schedule-generator/">catch-up '
  'filing schedule generator</a> do that, and the '
  '<a href="' + SITE + '/guides/how-to-file-a-nil-t2-return/">guide to filing '
  'a nil T2 return</a> covers each individual year.'],
 table_h2='What Changes as the Open Years Add Up',
 table_id='by-count',
 heads=['How many tax years are open', 'What that changes',
        'What you need before starting', 'What it costs here'],
 rows=[
  (('One year',
    'Nothing beyond the ordinary. A single return for a single period',
    'The year-end date, and the closing balance sheet of the last return '
    'filed',
    PRICE), False),
  (('Two or three years',
    'Order begins to matter, because each year closes on the balances the '
    'next one opens with',
    'The last filed return, or the incorporation documents where none was '
    'ever filed',
    PRICE + ', for each year'), False),
  (('Four to six years',
    'A demand to file becomes likely, and the annual returns have usually '
    'been missed as well',
    'Every year-end since the last return, and the annual return history for '
    'the jurisdiction',
    PRICE + ', for each year'), False),
  (('Seven or more, or no return ever filed',
    'The first return is still owed with its Schedule 24, and the opening '
    'position has to be reconstructed',
    'The articles of incorporation, the share register, and whatever bank '
    'records survive',
    PRICE + ', for each year'), False)],
 table_after=[
  'The third column is the one that takes the time. Preparing a quiet year is '
  'quick once the opening figures are settled; settling them for a '
  'corporation that last filed nine years ago is the work.',
  'Nothing in the fourth column changes with the count. One price for one tax '
  'year holds whether the corporation is one year behind or nine, because '
  'each year is its own return either way.'],
 table_info=(
  'The figure in the last column is our <a href="' + SITE + '/pricing/'
  'nil-t2-filing-cost/">published fee</a>, charged once for each tax year '
  'filed. The <a href="' + SITE + '/tools/unfiled-years-cost-calculator/">'
  'unfiled years cost calculator</a> totals it for a given number of years.'),
 q_h2='Six Things to Establish Before the Oldest Year Is Prepared',
 q_intro=('These are in order, and the first two decide whether the rest of '
          'the sequence is even built on the right periods:'),
 questions=[
  'Which years are genuinely outstanding? CRA holds the list, and it is '
  'commonly shorter or longer than the one the directors remember. A year '
  'assessed arbitrarily is filed, from CRA&rsquo;s point of view, until the '
  'real return replaces it.',
  'What is the corporation&rsquo;s year-end, and has it ever changed? A '
  'changed year-end means a short period somewhere in the run, and that '
  'period is its own return.',
  'Was the oldest open year a short first tax year? A first return carries '
  'Schedule 24 and starts the balance sheet from the incorporation figures '
  'rather than from a prior return.',
  'Was any year in the run not quiet? One year with income sits in the middle '
  'of the sequence as a different return, and it cannot be skipped to keep '
  'the balances rolling.',
  'Is the corporation still in good standing where it was incorporated? '
  'Dissolution for non-filing of annual returns is a separate process from '
  'the tax returns, and a dissolved corporation may need reviving before it '
  'can file.',
  'Who will sign? One Form T183CORP is signed for each tax year transmitted, '
  'so seven open years are seven signatures by an officer of the corporation.'],
 warn=PENALTY_BLOCK,
 warn2=('A corporation may file its own back years. Nothing here should be '
        'read as saying several open years require an accountant, and the '
        'sequence above is the same whoever prepares the returns.'),
 q_after=(
  'The <a href="' + SITE + '/answers/how-do-i-catch-up-on-years-of-unfiled-t2'
  '-returns/">answer on catching up unfiled returns</a> takes the first '
  'question, the <a href="' + SITE + '/tools/'
  'corporate-revival-requirement-checker/">corporate revival requirement '
  'checker</a> takes the fifth, and the <a href="' + SITE + '/tools/'
  'multi-year-signing-requirement-checker/">multi-year signing requirement '
  'checker</a> takes the sixth.'),
 q_info=(
  'Back years are prepared here in sequence by Gondaliya CPA Professional '
  'Corporation, a registered EFILE electronic filer, with each return '
  'reviewed by a CPA Ontario member before it is transmitted.'),
 dark_h2='One Price for Each Tax Year',
 dark_sub=PRICE + ', however many years are open.',
 cards=[
  ('Oldest first, always',
   'The closing balances of one year are the opening balances of the next, so '
   'the run is prepared in order and each return is built on figures already '
   'established.'),
  ('A signature for every year',
   'One Form T183CORP for each tax year transmitted, signed on a secure '
   'screen. Four open years are four forms.'),
  ('Where a year was not quiet',
   'A year with income is a different return and leaves this site. Gondaliya '
   'CPA Professional Corporation handles it at gondaliyacpa.ca at '
   + OVERFLOW + '.')],
 faq=[
  ('Can several back years go in one filing?',
   'No. Each tax year is its own return and its own transmission. They can be '
   'prepared together and transmitted one after another on the same day, '
   'which is not the same as one filing.'),
  ('Does the order really matter?',
   'Yes. Each return opens on the balances the previous year closed with, so '
   'the oldest is prepared first. Filing a recent year first means guessing '
   'figures that the earlier returns are supposed to establish.'),
  ('How far back can CRA ask me to go?',
   'There is no point at which an unfiled year stops being owed. The '
   'obligation to file does not expire with time, which is why old quiet '
   'years are still worth closing.'),
  ('What if one of the years had income?',
   'That year is not nil and is a different return. It is prepared in its '
   'proper place in the sequence by Gondaliya CPA Professional Corporation at '
   'gondaliyacpa.ca at ' + OVERFLOW + '.'),
  ('Do I need the old bank statements?',
   'For a genuinely quiet year, usually not. What is needed is the opening '
   'balance sheet position: share capital, any shareholder loan and retained '
   'earnings. Bank records help establish that nothing moved.'),
  ('What if the corporation was dissolved for not filing?',
   'Dissolution for missed annual returns is separate from the tax returns. '
   'The corporation may need reviving in its jurisdiction before the back '
   'years can be transmitted.'),
  ('Are the annual returns part of this?',
   'No. A federal Corporations Canada annual return at $12.00, and the '
   'provincial equivalents, are separate filings from the T2 and are not '
   'inside the fee here.'),
  ('Is the fee lower for a batch of years?',
   'Each year is one return at one price, and the figure does not move with '
   'the count. The fee is ' + PRICE + '.')],
))

# ------------------------------------------------------- 4, demand to file
# Also an unfiled page, so plan line 392 puts the qualification block here too.
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-after-a-cra-demand-letter',
 appendix='/best-way-to-file-a-nil-t2-after-a-cra-demand-letter/',
 h1='What to Do After a CRA Demand to File a T2',
 h1_html='What to Do After a <span>CRA Demand to File</span> a T2',
 title='What to Do After a CRA Demand to File a T2',
 desc=('A reminder, a demand under subsection 150(2) and a notional '
       'assessment are four different positions with four different clocks. '
       'What each one gives you, and what ends it.'),
 kw='cra demand to file a t2 return',
 eyebrow='Demand to File &#183; Nil T2 Return &#183; Canada',
 hero_sub=('A reminder and a demand are not the same letter, and a notional '
           'assessment is not the same again. What arrived decides how much '
           'time there is.'),
 btn2=('/deadlines/', 'T2 Filing Deadlines'),
 quick_answer=(
  'Find out which of four letters arrived, because they carry four different '
  'clocks. A reminder sets no date of its own. A demand to file under '
  'subsection 150(2) names a date, and missing it is an offence separate from '
  'the unfiled return. A notional assessment under subsection 152(7) means '
  'CRA has already assessed figures of its own for the year, and the real '
  'return replaces them. Collection contact means the assessed figure is '
  'being pursued as a debt. In every one of the four the thing that ends it '
  'is the same: the outstanding return, filed. A quiet year costs ' + PRICE
  + ' here.'),
 lead_h2='Four Letters, Four Clocks',
 lead_paras=[
  'The letter in front of you decides how much time there is, and the four '
  'stages are easy to confuse because each one mentions the others. A '
  'reminder is informational. A demand to file is an instruction with a date '
  'attached. A notional assessment is CRA having given up waiting and '
  'assessed a figure. Collection is that figure being pursued.',
  'What does not change across the four is the return itself. The quiet year '
  'CRA is asking about is the same return it was before the letter arrived: '
  'the same GIFI balance sheet, the same shareholder schedule, the same zero '
  'income statement. A demand does not make the return bigger, and a notional '
  'assessment does not replace the obligation to file the real one.',
  'The order of operations matters most at the third and fourth stages, '
  'because an assessed figure sits on the account until the real return '
  'displaces it. The <a href="' + SITE + '/tools/'
  'cra-demand-to-file-deadline-calculator/">demand to file deadline '
  'calculator</a> takes the date off the letter, and the '
  '<a href="' + SITE + '/tools/arbitrary-assessment-response-checker/">'
  'arbitrary assessment response checker</a> sorts the third stage from the '
  'fourth. The <a href="' + SITE + '/guides/how-to-file-a-nil-t2-return/">'
  'guide to filing a nil T2 return</a> covers the return itself.'],
 table_h2='What Arrived, and What It Gives You',
 table_id='four-letters',
 heads=['What arrived from CRA', 'What it means', 'What ends it',
        'The time it allows'],
 rows=[
  (('A reminder that a return is outstanding',
    'CRA has noticed the gap but has set no date of its own',
    'Filing the outstanding return',
    'None stated, which is the quietest stage at which to act'), False),
  (('A demand to file, under subsection 150(2)',
    'A date is now fixed, and not meeting it is an offence separate from the '
    'unfiled return itself',
    'Filing every tax year the letter names, by the date printed on it',
    'The date on the letter, commonly around 30 days'), False),
  (('A notional assessment, under subsection 152(7)',
    'CRA has assessed figures of its own for a year that was never filed',
    'Filing the real return, which displaces the assessed figures',
    '90 days from the date of the assessment to object'), False),
  (('Collection contact on an assessed amount',
    'The assessed figure is being pursued as a debt of the corporation',
    'Filing the real return, then asking for the reassessment, in that order',
    'Act at once: collection does not pause for a return in progress'), False)],
 table_after=[
  'The third column is identical in all four rows for a reason. Whatever the '
  'letter says and whatever stage it represents, the thing that resolves it '
  'is the outstanding return. Nothing else on the list of possible responses '
  'does anything at all.',
  'A notional assessment is the row people most often misread. It is not the '
  'year being settled: it is CRA assessing in the absence of a return, and '
  'the figure stands until the real return is filed and the year reassessed '
  'on it.'],
 table_info=(
  'A quiet year named in a demand is the ordinary nil return at our '
  '<a href="' + SITE + '/pricing/nil-t2-filing-cost/">published fee</a>. '
  'Where a demand names several years, each is its own return at that fee.'),
 q_h2='Six Things to Do in the Week the Letter Arrives',
 q_intro=('In this order. The first three take an hour and decide everything '
          'that follows:'),
 questions=[
  'Read which tax years the letter names, and check them against what the '
  'corporation believes is outstanding. The lists differ more often than not, '
  'and the letter is the one with the date attached.',
  'Find the date on the letter and write it down. A demand to file carries a '
  'fixed date, and the consequence of missing it is separate from the '
  'consequence of the unfiled year.',
  'Establish whether a year has already been assessed notionally. An assessed '
  'year is not a filed year, and it needs the real return plus a reassessment '
  'rather than a return alone.',
  'Check whether any year named was not quiet. A year with income is a '
  'different return, and a demand naming four years may need two kinds of '
  'return across them.',
  'Confirm the corporation is still in good standing where it was '
  'incorporated. A demand often arrives at the same time as a dissolution '
  'notice for missed annual returns, which is a separate matter on its own '
  'timetable.',
  'Identify the officer who will sign. One Form T183CORP is signed for each '
  'tax year transmitted, so a demand naming three years needs three '
  'signatures.'],
 warn=PENALTY_BLOCK,
 warn2=('Ignoring a demand to file is the one response with a consequence of '
        'its own. The return is the same return it was before the letter '
        'arrived, and filing it is what closes the matter.'),
 q_after=(
  'The <a href="' + SITE + '/answers/what-happens-if-i-dont-respond-to-a-cra-'
  'demand-to-file-a-t2/">answer on not responding to a demand</a> sets out '
  'what follows the second row, the <a href="' + SITE + '/tools/'
  'outstanding-returns-count-checker/">outstanding returns count checker</a> '
  'takes the first question, and the <a href="' + SITE + '/tools/'
  'involuntary-dissolution-risk-checker/">involuntary dissolution risk '
  'checker</a> takes the fifth.'),
 q_info=(
  'Years named in a demand are prepared and transmitted here by Gondaliya CPA '
  'Professional Corporation, a registered EFILE electronic filer, oldest '
  'first, with the confirmation for each year emailed as it is accepted.'),
 dark_h2='Filing the Years a Demand Names',
 dark_sub=PRICE + ', for each tax year the letter asks for.',
 cards=[
  ('The return does not grow',
   'A demand does not add schedules. The quiet year it asks about carries the '
   'same GIFI balance sheet and shareholder schedule it would have carried if '
   'it had been filed on time.'),
  ('An assessed year still needs filing',
   'A notional assessment is CRA assessing without a return. The real return '
   'displaces the figures, and the year is reassessed on what was actually '
   'there.'),
  ('Several years, several returns',
   'A demand naming four years is four returns at one price each, prepared '
   'oldest first so each opens on balances already established.')],
 faq=[
  ('What is the difference between a reminder and a demand?',
   'A reminder notes that a return is outstanding and sets no date. A demand '
   'to file is issued under subsection 150(2) and carries a fixed date, and '
   'not meeting that date is an offence separate from the unfiled year.'),
  ('CRA has already assessed the year. Do I still file?',
   'Yes. A notional assessment under subsection 152(7) is an assessment made '
   'without a return. Filing the real return is what displaces the figures '
   'and gets the year reassessed on what was actually there.'),
  ('How long does a demand give me?',
   'The date is printed on the letter, commonly around 30 days from issue. '
   'The letter governs rather than any general rule, which is why the first '
   'step is to find the date on it.'),
  ('The demand names years that are already filed.',
   'That happens, and it is worth resolving rather than ignoring. Check the '
   'confirmation numbers for the years in question against the list in the '
   'letter before filing anything again.'),
  ('Can I object instead of filing?',
   'An objection runs against an assessment, not against a demand, and it has '
   '90 days from the assessment date. It does not remove the obligation to '
   'file the return the demand asked for.'),
  ('Does a demand mean an audit?',
   'No. A demand to file is a request for an outstanding return. It is issued '
   'when a return is missing rather than because of anything found in one.'),
  ('What if one of the years was not quiet?',
   'That year is a different return and is handled by Gondaliya CPA '
   'Professional Corporation at gondaliyacpa.ca at ' + OVERFLOW + '. A demand '
   'can name quiet and active years together.'),
  ('What if the corporation was dissolved in the meantime?',
   'A demand can arrive after a dissolution for missed annual returns. The '
   'corporation may need reviving in its jurisdiction before the years named '
   'can be transmitted.')],
))

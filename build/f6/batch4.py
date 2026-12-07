"""Family 6 batch 4: Appendix A listicles 9 to 12.

WHAT IS LEFT, AND WHY THESE FOUR. Eight of Appendix A's 19 `best-way-to-`
subjects are live. The eleven unbuilt are dormant, numbered company, startup
with no revenue, without accounting software, with a fixed fee, the three
provinces, federal, without visiting an accountant, and every year on time.

Four of those eleven are not worth building as separate pages and that is worth
recording rather than rediscovering: dormant and numbered company are the same
page as each other and as Family 1's and Family 4's existing coverage, and
"without accounting software" and "without visiting an accountant" are both the
batch 2 online page at a slight angle. The three province subjects would
cluster with each other and duplicate Family 4's twelve Ontario pages.

So this batch takes the four that each bring an axis the family does not have:

  startup, no revenue  what the spending does to the return AND to the losses
  with a fixed fee     what sits inside a fixed price and what sits outside
  federal corporation  WHICH AUTHORITY each filing goes to
  every year on time   the recurring dates through a year

Running total: twelve pages, twelve axes. The axis is the unit of work in this
family, not the keyword, because two pages on one axis are one page twice.

THE STARTUP PAGE TELLS MOST OF ITS READERS NOT TO BUY. Five of its six rows are
expenses-only years, which are not nil, and the page says so in its hero. The
useful thing it has to say is the opposite of a sale: a pre-revenue year with
spending in it creates a non-capital loss worth carrying forward, and filing
nothing loses it.

ONE OF THE FOUR CARRIES THE QUALIFICATION BLOCK. Plan line 392 reaches deadline
pages, so the "every year on time" page carries it. The other three do not
discuss late filing.
"""

from batch2 import PRICE, OVERFLOW, SITE, DISCLAIMER, PENALTY_BLOCK

REVIEWED = 'December 6, 2026'
ISO = '2026-12-06'

PAGES = []

# --------------------------------------------------- 9, startup, no revenue
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-for-a-startup-with-no-revenue',
 appendix='/best-way-to-file-a-nil-t2-for-a-startup-with-no-revenue/',
 h1='Filing a T2 for a Startup Before Any Revenue',
 h1_html='Filing a T2 for a <span>Startup</span> Before Any Revenue',
 title='Filing a T2 for a Startup Before Any Revenue',
 desc=('A pre-revenue year with spending in it is not a nil year, and the loss '
       'it creates is worth carrying forward. Where each kind of spending '
       'lands.'),
 kw='nil t2 for a startup with no revenue',
 eyebrow='Startups &#183; Pre-Revenue Years &#183; Canada',
 hero_sub=('No revenue is not the same as no activity. Most pre-revenue years '
           'have spending in them, which makes them expenses-only years rather '
           'than nil ones, and the difference is worth money.'),
 btn2=('/tools/expenses-only-year-checker/', 'Expenses-Only Year Checker'),
 quick_answer=(
  'A startup year is nil only where nothing happened at all: incorporated, '
  'nothing spent, nothing received. The moment the corporation pays for '
  'anything, including its own incorporation, the year has an income statement '
  'with figures on it and is an expenses-only year rather than a nil one. That '
  'is worth knowing rather than worth avoiding, because the costs create a '
  'non-capital loss the corporation can carry forward against profit in later '
  'years, and a year that is never filed carries nothing forward. A genuinely '
  'empty year is ' + PRICE + ' here; a year with spending in it is quoted by '
  'Gondaliya CPA Professional Corporation at gondaliyacpa.ca at '
  + OVERFLOW + '.'),
 lead_h2='No Revenue and No Activity Are Different Years',
 lead_paras=[
  'The phrase founders use is &#8220;we have not made any money yet&#8221;, '
  'and it is true. It is also not the test. What the return turns on is whether anything '
  'moved at all, in either direction, and in a startup something has usually '
  'moved on the way out: the registry fee, a domain, a contractor, a laptop.',
  'A year with costs and no revenue is an expenses-only year. It has a real '
  'income statement, it reports a loss, and it is not a nil return. Nothing '
  'about that is a problem. The loss is a non-capital loss, it can be carried '
  'forward for up to twenty years, and the first profitable year is when it '
  'earns its keep. What loses it is not filing: a year nobody filed has no '
  'loss on the record to carry anywhere.',
  'So the question to settle is which of the two years the corporation '
  'actually had, and the answer is usually visible in one place. The '
  '<a href="' + SITE + '/tools/expenses-only-year-checker/">expenses-only year '
  'checker</a> and the <a href="' + SITE + '/tools/'
  'never-traded-corporation-checker/">never-traded corporation checker</a> '
  'settle it, and the <a href="' + SITE + '/guides/'
  'schedule-8-and-loss-continuity/">guide to Schedule 8 and loss '
  'continuity</a> covers what happens to the loss afterwards.'],
 table_h2='Six Pre-Revenue Years, and Where Each One Lands',
 table_id='six-years',
 heads=['Where the startup got to in the year', 'Where it lands on the return',
        'What it does to the losses', 'Does the year stay nil'],
 rows=[
  (('Incorporated and then nothing: no account used, nothing spent, nothing '
    'received',
    'The balance sheet alone, carrying share capital and any founder loan',
    'Nothing to carry forward, because nothing was spent',
    'Yes'), True),
  (('Paid the incorporation and registry costs',
    'An income statement with costs on it and no revenue',
    'A non-capital loss, available to carry forward for up to twenty years',
    'No. It is an expenses-only year'), False),
  (('Paid for development, hosting, a domain or a contractor',
    'The same income statement, with larger figures',
    'A larger non-capital loss to carry forward',
    'No'), False),
  (('Bought equipment',
    'The balance sheet as an asset, with capital cost allowance on Schedule 8 '
    'where it is claimed',
    'A loss only to the extent the allowance is claimed in the year',
    'No'), False),
  (('Received a grant or a refundable credit',
    'The income statement, as income',
    'It reduces the loss, and a large enough one removes it',
    'No'), False),
  (('Issued a first invoice, however small',
    'Revenue',
    'It absorbs the loss first and becomes profit after that',
    'No'), False)],
 table_after=[
  'Only the first row is a nil year, and in a startup it is the least common of '
  'the six: a corporation that has incorporated has usually paid for '
  'incorporating. Rows two to six are ordinary returns with a loss or a small '
  'profit, and they are not what the fee on this site buys.',
  'The third column is the reason to care. A startup that spent two years '
  'building something and filed nothing for either year has not saved the cost '
  'of two returns; it has lost two years of losses it could have set against '
  'the profit it is hoping for. The losses do not accrue on their own: they '
  'exist because a return reported them.'],
 table_info=(
  'The first row is the nil return at our <a href="' + SITE + '/pricing/'
  'nil-t2-filing-cost/">published fee</a>. Rows two to six are expenses-only '
  'or trading years and are handled by Gondaliya CPA Professional Corporation '
  'at gondaliyacpa.ca at ' + OVERFLOW + ', which is where the loss '
  'carry-forward is set up properly.'),
 q_h2='Five Questions a Founder Can Answer in Ten Minutes',
 q_intro=('All five are answered from the bank statement and the incorporation '
          'paperwork, and together they decide which row applies:'),
 questions=[
  'Did the corporation&rsquo;s bank account move at all in the year, in either '
  'direction? One outgoing payment is enough to end the nil year, and the '
  'amount does not matter.',
  'Who paid the incorporation costs, the corporation or a founder personally? '
  'Paid by the corporation they are its expenses; paid personally they are '
  'either a shareholder loan or nothing to do with the corporation, and the '
  'two give different returns.',
  'Is there a founder loan, and was anything repaid? The balance alone sits on '
  'the balance sheet and leaves a quiet year quiet. A repayment is movement.',
  'Was equipment bought or expensed? Equipment is an asset with an allowance '
  'claimed against it rather than a cost deducted in full, and that changes '
  'the size of the loss rather than its existence.',
  'Has any grant, credit or pre-order money arrived? Money in is income or a '
  'liability depending on what it was for, and either way the year is not '
  'nil.'],
 warn=('No revenue does not make a year nil. A pre-revenue year with spending '
       'in it is an expenses-only year, it is not covered by the fee on this '
       'site, and the loss it reports is worth more than the cost of reporting '
       'it.'),
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/answers/do-i-need-to-file-a-nil-t2-if-i-never-'
  'started-operating/">answer on never having started operating</a> takes the '
  'first question, the <a href="' + SITE + '/tools/'
  'loss-continuity-on-a-nil-return-checker/">loss continuity checker</a> takes '
  'the third column of the table, and the <a href="' + SITE + '/guides/'
  'first-year-t2-filing/">guide to first-year T2 filing</a> covers the return '
  'itself.'),
 q_info=(
  'The genuinely empty year is filed here by Gondaliya CPA Professional '
  'Corporation, a registered EFILE electronic filer. The expenses-only year is '
  'the same firm at gondaliyacpa.ca, and it is worth the difference because '
  'the loss has to be reported to exist.'),
 dark_h2='The Year Where Nothing Happened At All',
 dark_sub=PRICE + ', for a year with no movement in either direction.',
 cards=[
  ('What an empty year still reports',
   'Share capital as issued on incorporation, any founder loan balance, and '
   'retained earnings brought forward. An empty year is not an empty return.'),
  ('Schedule 24 on the first one',
   'The first return reports the shareholders and the corporation&rsquo;s '
   'status at the start. It is filed once and it is inside the fee.'),
  ('The year with spending in it',
   'An expenses-only year reports a loss worth carrying forward. Gondaliya CPA '
   'Professional Corporation handles it at gondaliyacpa.ca at ' + OVERFLOW
   + '.')],
 faq=[
  ('We have no revenue. Is that a nil return?',
   'Only if nothing was spent either. No revenue with costs in the year is an '
   'expenses-only year: it reports a loss, and it is a different return from a '
   'nil one.'),
  ('Does paying the incorporation fee really end the nil year?',
   'If the corporation paid it, yes. The year then has a cost on its income '
   'statement, which is what a nil return does not have. If a founder paid it '
   'personally it may not touch the corporation at all.'),
  ('Why does it matter, if there is no tax either way?',
   'Because of the loss. A reported loss can be carried forward for up to '
   'twenty years against later profit, and an unfiled year reports nothing, so '
   'there is nothing to carry.'),
  ('How long can a loss be carried forward?',
   'A non-capital loss is available for up to twenty years. That is long enough '
   'to cover most of the gap between incorporating and making money.'),
  ('We bought a laptop. What happens to it?',
   'It goes on the balance sheet as an asset, and capital cost allowance is '
   'claimed against it where the corporation chooses to. It is not deducted in '
   'full in the year it was bought.'),
  ('A grant arrived but we still have no sales.',
   'The grant is income, so the year is not nil and the loss is smaller than '
   'the spending alone would make it. The return is handled at gondaliyacpa.ca '
   'at ' + OVERFLOW + '.'),
  ('Can we file the empty years here and the rest elsewhere?',
   'That is exactly how it works. A year with no movement is the nil return on '
   'this site; a year with spending goes to Gondaliya CPA Professional '
   'Corporation, and the same CPA Ontario member reviews both.'),
  ('We incorporated two years ago and have filed nothing.',
   'Then two returns are outstanding and each is its own tax year, prepared '
   'oldest first. Which of them is nil depends on what moved in each one '
   'rather than on the pair being treated the same way.')],
))

# ----------------------------------------------------- 10, with a fixed fee
# The only page in the family whose table is an inside/outside split. It is
# also the one most exposed to Rule 217, because it is about the price, so it
# names no competitor, makes no comparison, and the second column says what is
# NOT inside at the same size as what is.
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-with-a-fixed-fee',
 appendix='/best-way-to-file-a-nil-t2-with-a-fixed-fee/',
 h1='What a Fixed Nil T2 Fee Does and Does Not Cover',
 h1_html='What a Fixed <span>Nil T2 Fee</span> Does and Does Not Cover',
 title='What a Fixed Nil T2 Fee Does and Does Not Cover',
 desc=('Eleven items, six inside the fee and five outside it. What a fixed '
       'price for one quiet tax year includes, and where the rest of the '
       'filings go.'),
 kw='fixed fee nil t2 filing',
 eyebrow='Fixed Fee &#183; Nil T2 Return &#183; Canada',
 hero_sub=('A fixed fee is only fixed if the list is complete. Six items sit '
           'inside this one and five sit outside, and the five are the ones '
           'worth reading.'),
 btn2=('/tools/what-the-nil-t2-fee-covers-checker/', 'What the Fee Covers'),
 quick_answer=(
  'The fee here is ' + PRICE + ', and the unit is one tax year rather than one '
  'corporation or one engagement. Inside it: the T2 itself, the GIFI '
  'schedules, Schedule 50, Schedule 24 on a first return, a CPA Ontario '
  'review, transmission by a registered EFILE electronic filer, and a second '
  'transmission if the first is refused. Outside it: a second tax year, which '
  'is the same fee again, the annual returns, the provincial returns, the '
  'GST/HST and payroll accounts, and any year that was not quiet. A fixed fee '
  'is only fixed if that second list is stated, so it is stated below at the '
  'same length as the first.'),
 lead_h2='A Fixed Fee Is a Claim About Scope, Not About Price',
 lead_paras=[
  'The number is the easy half. What makes a fixed fee fixed is the scope '
  'behind it: what counts as one unit of work, and what happens when something '
  'turns up that the unit does not cover. A price with an open-ended scope '
  'behind it is an estimate wearing a fixed-fee label.',
  'The unit here is one tax year. Not one corporation, not one filing session '
  'and not a year of service. A corporation four years behind is buying four '
  'units at the same price each, and that is the whole of the arithmetic. '
  'There is no discount for volume and no surcharge for an old year, because '
  'the work in a quiet year does not change with either.',
  'The part worth more than the number is the second half of the table: the '
  'filings a nil T2 fee does not reach. Most of them are not CRA income tax at '
  'all, which is why they survive the return being filed. The '
  '<a href="' + SITE + '/guides/t2-schedules-on-a-nil-return/">guide to the '
  'schedules on a nil return</a> covers the first half and the '
  '<a href="' + SITE + '/tools/what-the-nil-t2-fee-covers-checker/">fee '
  'coverage checker</a> runs the whole list against one corporation.'],
 table_h2='Eleven Items, Six Inside the Fee and Five Outside',
 table_id='inside-outside',
 heads=['The item', 'Inside the fixed fee', 'Why it sits there',
        'Where it goes instead'],
 rows=[
  (('The T2 return for one quiet tax year',
    'Yes',
    'It is the thing being bought, and the tax year is the unit',
    'Nothing to redirect'), True),
  (('GIFI Schedules 100, 125 and 141',
    'Yes',
    'A quiet year still files a balance sheet and an income statement, even an '
    'empty one',
    'Nothing to redirect'), True),
  (('Schedule 50, and Schedule 24 on a first return',
    'Yes',
    'Both are required by the return rather than offered beside it',
    'Nothing to redirect'), True),
  (('A review by a CPA Ontario member',
    'Yes',
    'The review is what the fee buys that self-filing does not have',
    'Nothing to redirect'), True),
  (('Transmission by a registered EFILE electronic filer',
    'Yes',
    'A prepared return is not a filed one until it is transmitted',
    'Nothing to redirect'), True),
  (('A second transmission after a refusal',
    'Yes',
    'A refused transmission is not a filed return, so the work is not '
    'finished',
    'Nothing to redirect'), True),
  (('A second or fourth tax year',
    'No',
    'Each tax year is its own return, so each is its own unit',
    'The same fee again, once for each year'), False),
  (('The federal annual return at $12.00, and the provincial equivalents',
    'No',
    'A corporate filing to a registry rather than a tax return to CRA',
    'The registry the corporation was incorporated under'), False),
  (('An Alberta AT1 or a Quebec CO-17',
    'No',
    'A separate provincial corporate return with its own form and deadline',
    'The province, which administers it itself'), False),
  (('A nil GST/HST return, or a nil payroll filing',
    'No',
    'A different CRA account, which keeps expecting returns on its own cycle',
    'CRA, on that account'), False),
  (('A tax year that was not quiet',
    'No',
    'Income, a dividend, rent or a disposition make it a different return',
    'Gondaliya CPA Professional Corporation at gondaliyacpa.ca at '
    + OVERFLOW), False)],
 table_after=[
  'The six yes rows are the ones a fixed fee has to contain to be worth '
  'buying, and the sixth is the one most worth checking anywhere: a service '
  'whose price covers one transmission attempt has priced a hope rather than a '
  'filing.',
  'The five no rows are not exclusions carved out of the service. Four of them '
  'are not CRA income tax filings at all, and the fifth is a different kind of '
  'return. They are on this page because a fee that does not say what it '
  'leaves out is not fixed, whatever number it carries.'],
 table_info=(
  'The figure is our <a href="' + SITE + '/pricing/nil-t2-filing-cost/">'
  'published fee</a>, charged once for each tax year filed. The '
  '<a href="' + SITE + '/tools/multiple-corporation-filing-cost-calculator/">'
  'multiple corporation cost calculator</a> totals it where more than one '
  'corporation is involved.'),
 q_h2='Six Questions to Put to Any Fixed Fee',
 q_intro=('These are the questions that decide whether a fixed figure stays '
          'fixed, and they apply to this one as much as to anyone '
          'else&rsquo;s:'),
 questions=[
  'What is the unit? One tax year, one corporation, one engagement and one '
  'year of service are four different things, and only the first is a price '
  'for a return.',
  'Are the schedules inside it? A nil return still carries GIFI schedules and '
  'the shareholder schedule, so a fee that charges for them separately is not '
  'a fee for a return.',
  'What happens if the transmission is refused? The year stays open until a '
  'transmission is accepted, so the question is who pays for the second '
  'attempt.',
  'Who reviews it before it goes? A review by a CPA is a cost, so a fee '
  'noticeably below the cost of one is telling you something about the scope '
  'rather than about efficiency.',
  'Which filings does it not touch? The annual returns, the provincial '
  'returns and the GST/HST and payroll accounts all survive a T2 being filed, '
  'and none of them is on this fee.',
  'What happens if the year turns out not to be nil? The honest answer is a '
  'different return at a different price, and it is better heard before the '
  'work starts than after.'],
 warn=('Nothing on this page compares this fee with anybody else&rsquo;s. The '
       'six questions above are the ones to ask of any fixed price for a '
       'return, and they are set out so they can be asked of this one.'),
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/required-schedules-checker/">required '
  'schedules checker</a> takes the second question, the '
  '<a href="' + SITE + '/tools/unfiled-years-cost-calculator/">unfiled years '
  'cost calculator</a> takes the first, and the '
  '<a href="' + SITE + '/guides/zero-activity-corporate-tax-returns/">guide to '
  'zero-activity corporate tax returns</a> covers what the return contains.'),
 q_info=(
  'The fee is charged once for each tax year filed, by Gondaliya CPA '
  'Professional Corporation, a registered EFILE electronic filer. Where a year '
  'turns out not to have been quiet, the work stops and is re-quoted rather '
  'than carried on at this price.'),
 dark_h2='One Price, One Tax Year',
 dark_sub=PRICE + ', with the six inside items and the five outside ones above.',
 cards=[
  ('The unit is the tax year',
   'Four open years are four returns at the same price each. Nothing about the '
   'figure moves with the count, the age of the year or the province.'),
  ('A refusal does not end the job',
   'A refused transmission is not a filed return. The reason is cleared and the '
   'return goes again, inside the same fee.'),
  ('A year that was not quiet is re-quoted',
   'The work stops rather than continuing at this price. Gondaliya CPA '
   'Professional Corporation handles it at gondaliyacpa.ca at ' + OVERFLOW
   + '.')],
 faq=[
  ('Is the fee per corporation or per year?',
   'Per tax year. A corporation with three outstanding years buys three '
   'returns at the same price each, and two corporations with one year each buy '
   'two.'),
  ('Is there a discount for several years?',
   'No. Each year is one return at one price, because the work in a quiet year '
   'does not fall with the number of them.'),
  ('Are the schedules extra?',
   'No. The GIFI schedules, Schedule 50 and Schedule 24 on a first return are '
   'inside the fee, because the return cannot be filed without them.'),
  ('What if CRA refuses the transmission?',
   'The reason is cleared and the return is transmitted again inside the same '
   'fee. A refused transmission is not a filed return, so the job is not '
   'finished.'),
  ('Does the fee cover the annual return?',
   'No. A federal Corporations Canada annual return at $12.00, and the '
   'provincial equivalents, are registry filings rather than tax returns and '
   'are not on this fee.'),
  ('Does it cover GST/HST or payroll?',
   'No. Those are separate CRA accounts on their own cycles, and they keep '
   'expecting returns whatever happens to the T2.'),
  ('What if the year turns out not to be nil?',
   'The work stops and is re-quoted. The year goes to Gondaliya CPA '
   'Professional Corporation at gondaliyacpa.ca at ' + OVERFLOW + ' rather '
   'than being finished at this price.'),
  ('Is a provincial return included?',
   'Ontario rides with the federal return. Alberta administers its own AT1 and '
   'Quebec its own CO-17, and each is a separate return outside this fee.')],
))

# ------------------------------------------------- 11, federal corporation
# The axis is WHICH AUTHORITY, which no other page in the family uses. The
# confusion this page exists to fix is specific and common: a federal
# corporation has a CRA tax return and a Corporations Canada annual return, and
# they are routinely taken for the same filing.
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-for-a-federal-corporation',
 appendix='/best-way-to-file-a-nil-t2-for-a-federal-corporation/',
 h1='What a Federal Corporation Files, and to Whom',
 h1_html='What a <span>Federal Corporation</span> Files, and to Whom',
 title='What a Federal Corporation Files, and to Whom',
 desc=('A federal corporation answers to CRA and to Corporations Canada, and '
       'the two want different filings. Six filings, who each one goes to and '
       'when.'),
 kw='nil t2 filing for a federal corporation',
 eyebrow='Federal Corporations &#183; Nil T2 Return &#183; Canada',
 hero_sub=('Two authorities, not one. The tax return goes to CRA and the '
           'annual return goes to Corporations Canada, and filing one does '
           'nothing for the other.'),
 btn2=('/tools/annual-return-vs-tax-return-checker/',
       'Annual Return or Tax Return'),
 quick_answer=(
  'A corporation incorporated under the Canada Business Corporations Act has '
  'two separate reporting lines that are easy to mistake for one. CRA wants '
  'the T2 corporate income tax return, six months after the year-end, and a '
  'quiet year is a nil return at ' + PRICE + ' here. Corporations Canada wants '
  'an annual return within sixty days of the anniversary of incorporation, at '
  '$12.00, and it is a registry filing with no tax in it at all. Filing the T2 '
  'does nothing for the annual return and filing the annual return does '
  'nothing for the T2. Missing the second for long enough gets the corporation '
  'dissolved while its tax account is perfectly in order.'),
 lead_h2='Two Authorities That Do Not Talk to Each Other for You',
 lead_paras=[
  'The two filings share a word and almost nothing else. An annual return is a '
  'registry form confirming the corporation still exists, where its registered '
  'office is and who its directors are. A tax return reports a tax year. One '
  'goes to Corporations Canada, the other to CRA, and neither authority treats '
  'the other&rsquo;s filing as evidence of anything.',
  'The practical consequence lands on quiet corporations hardest, because they '
  'are the ones most likely to have stopped paying attention. A dormant '
  'federal corporation that keeps filing nil T2 returns and forgets its annual '
  'returns will eventually be dissolved by Corporations Canada for '
  'non-compliance, with a clean CRA record right up to the moment it stops '
  'existing. The reverse happens too, and is worse, because an unfiled tax '
  'year does not go away with the corporation.',
  'Being federally incorporated also does not remove the provinces. A federal '
  'corporation carrying on business in a province registers there and files '
  'what that province asks. The <a href="' + SITE + '/guides/'
  'provincial-and-federal-annual-returns/">guide to provincial and federal '
  'annual returns</a> covers the registry side and the '
  '<a href="' + SITE + '/guides/quebec-co17-and-alberta-at1/">guide to the '
  'Quebec CO-17 and the Alberta AT1</a> covers the two provinces with their '
  'own corporate returns.'],
 table_h2='Six Filings, and Who Each One Goes To',
 table_id='who-gets-what',
 heads=['The filing', 'Who it goes to', 'When it falls due',
        'Inside the fee here'],
 rows=[
  (('The T2 corporate income tax return',
    'CRA',
    'Six months after the tax year-end',
    'Yes, for a quiet year'), True),
  (('The federal annual return, at $12.00',
    'Corporations Canada',
    'Within sixty days of the anniversary of incorporation',
    'No. A registry filing, not a tax return'), False),
  (('Extra-provincial registration, and its renewal',
    'Each province where the corporation carries on business',
    'On the province&rsquo;s own cycle',
    'No'), False),
  (('A provincial annual return, where the province wants one',
    'The province, sometimes through the T2 and sometimes directly',
    'With the return, or on the province&rsquo;s own date',
    'No'), False),
  (('A nil GST/HST return, while the account is open',
    'CRA, on the GST/HST account',
    'On the assigned reporting period',
    'No'), False),
  (('A nil payroll remittance or T4 summary, while the account is open',
    'CRA, on the payroll account',
    'The remittance on its cycle, the summary by the end of February',
    'No'), False)],
 table_after=[
  'The second column is the whole page. Rows one, five and six go to CRA but '
  'to three different accounts that do not cover for each other, and rows two '
  'to four go to registries that do not see the CRA filings at all. Six '
  'filings, four recipients, no overlap.',
  'The fourth column has one yes in it, and that is not a limitation of the '
  'service so much as a description of what a nil T2 fee is for. The other '
  'five are filings the corporation makes itself, mostly online and mostly in '
  'minutes, once it knows they exist.'],
 table_info=(
  'The first row is the nil return at our <a href="' + SITE + '/pricing/'
  'nil-t2-filing-cost/">published fee</a> for each quiet tax year. The '
  '<a href="' + SITE + '/tools/federal-annual-return-anniversary-calculator/">'
  'federal annual return anniversary calculator</a> gives the date in the '
  'second row, which is the one most often missed.'),
 q_h2='Six Things a Federal Corporation Should Confirm',
 q_intro=('The first two take a minute each on the Corporations Canada and CRA '
          'records, and they catch the great majority of problems:'),
 questions=[
  'Is the corporation in good standing with Corporations Canada? The register '
  'is public, and a corporation two annual returns behind is already on the '
  'path to administrative dissolution.',
  'What is the anniversary of incorporation? The annual return is due within '
  'sixty days of it, and that date has nothing to do with the fiscal '
  'year-end, which is what the tax deadline runs from.',
  'Which provinces is the corporation registered in? Federal incorporation '
  'gives the name across Canada, not the right to carry on business in a '
  'province without registering there.',
  'Is the registered office address current at the registry? Correspondence '
  'about dissolution goes there, and a notice nobody received still runs its '
  'clock.',
  'Are the GST/HST and payroll accounts open? An open account expects returns '
  'whether or not the corporation trades, and closing one is a deliberate '
  'step.',
  'Which tax years are outstanding at CRA? That list is separate from the '
  'registry&rsquo;s, and being current at one authority says nothing about the '
  'other.'],
 warn=('A federal corporation can be in perfect order with CRA and still be '
       'dissolved by Corporations Canada for missed annual returns. The two '
       'filings are separate, and neither authority warns the other on the '
       'corporation&rsquo;s behalf.'),
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/provincial-return-requirement-checker/">'
  'provincial return requirement checker</a> takes the third and fourth rows, '
  'the <a href="' + SITE + '/tools/extra-provincial-registration-checker/">'
  'extra-provincial registration checker</a> takes the third question, and the '
  '<a href="' + SITE + '/tools/corporate-revival-requirement-checker/">'
  'corporate revival requirement checker</a> is the one to run if the answer '
  'to the first is no.'),
 q_info=(
  'The T2 in the first row is prepared and transmitted here by Gondaliya CPA '
  'Professional Corporation, a registered EFILE electronic filer. The registry '
  'filings in rows two to four are the corporation&rsquo;s own and are not '
  'filed on its behalf from this site.'),
 dark_h2='The Tax Return in the First Row',
 dark_sub=PRICE + ', for each quiet tax year a federal corporation owes CRA.',
 cards=[
  ('Ontario rides with the return',
   'An Ontario corporation&rsquo;s provincial annual return goes through the '
   'federal T2. Alberta and Quebec do not: each administers its own corporate '
   'return.'),
  ('The anniversary is not the year-end',
   'The annual return runs from the date of incorporation and the tax return '
   'from the fiscal year-end. Two dates, two authorities, two clocks.'),
  ('Where a year was not quiet',
   'Income, a dividend or a disposition make it a different return, handled at '
   'gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('Is the annual return the same as the T2?',
   'No, and this is the most common confusion in the family. The annual return '
   'is a $12.00 registry filing with Corporations Canada confirming the '
   'corporation exists. The T2 is a tax return to CRA.'),
  ('I filed my T2. Am I up to date?',
   'With CRA on income tax, for that year. Not with Corporations Canada, not '
   'with any province, and not on the GST/HST or payroll accounts if they are '
   'open.'),
  ('When is the federal annual return due?',
   'Within sixty days of the anniversary of incorporation, which is the date '
   'on the certificate rather than the fiscal year-end.'),
  ('What happens if I miss the annual returns?',
   'Corporations Canada can dissolve the corporation administratively. It '
   'happens to dormant corporations in particular, and it happens whatever '
   'state the CRA account is in.'),
  ('Does federal incorporation cover me in every province?',
   'It protects the name across Canada. Carrying on business in a province '
   'still means registering there and filing what that province asks.'),
  ('Do I file an Ontario annual return separately?',
   'For an Ontario corporation it goes through the federal T2. A federally '
   'incorporated corporation registered extra-provincially in Ontario has its '
   'own obligations there to check.'),
  ('My corporation was dissolved for missed annual returns.',
   'Reviving it at the registry usually comes before the outstanding tax years '
   'can be transmitted. The unfiled years did not disappear with the '
   'dissolution.'),
  ('Can you file the annual return for me?',
   'No. The fee here covers the T2 for a quiet tax year. The annual return is '
   'a registry filing the corporation makes itself, and it takes minutes once '
   'the anniversary date is known.')],
))

# --------------------------------------------------- 12, every year on time
# A deadline page, so plan line 392 puts the qualification block on it. Its
# axis is the recurring calendar: the rows are dates rather than situations,
# which no other page in the family does.
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-every-year-on-time',
 appendix='/best-way-to-file-a-nil-t2-every-year-on-time/',
 h1='Filing a Nil T2 on Time Every Year',
 h1_html='Filing a Nil T2 <span>on Time</span> Every Year',
 title='Filing a Nil T2 on Time Every Year',
 desc=('Six dates run through a dormant corporation&rsquo;s year, set by three '
       'different things. What falls due on each one and what falling behind '
       'costs.'),
 kw='file a nil t2 on time every year',
 eyebrow='Every Year &#183; Nil T2 Return &#183; Canada',
 hero_sub=('Six dates, three of them fixed by the fiscal year-end and three by '
           'something else entirely. The ones that catch people are not the '
           'tax ones.'),
 btn2=('/tools/corporate-deadline-calendar-generator/', 'Deadline Calendar'),
 quick_answer=(
  'A dormant corporation has one tax deadline and several others, and the tax '
  'one is the easiest. The T2 falls due six months after the fiscal year-end, '
  'every year, without reminder. The federal annual return runs from the '
  'anniversary of incorporation instead, which is a different date in a '
  'different month, and the provincial and GST/HST dates run on cycles of '
  'their own. Nothing arrives to prompt any of them. The reliable approach is '
  'to put all six on one calendar once and work from it, and the fee for each '
  'quiet year is ' + PRICE + '.'),
 lead_h2='Six Dates, Set by Three Different Things',
 lead_paras=[
  'A corporation that trades notices its deadlines because money moves. A '
  'dormant one has no such prompt: nothing comes in, nothing goes out, and the '
  'dates pass in silence. That is why dormant corporations fall behind far '
  'more often than busy ones, and it is also why catching up is usually '
  'straightforward once somebody looks.',
  'The dates come from three unrelated places. The fiscal year-end fixes the '
  'tax filing and the balance-due date. The date of incorporation fixes the '
  'federal annual return, in a month that usually has nothing to do with the '
  'year-end. And each CRA account the corporation still holds runs its own '
  'cycle regardless of either. Three origins, six dates, no single reminder '
  'covering them.',
  'The practical fix is one calendar, built once and kept. The '
  '<a href="' + SITE + '/tools/corporate-deadline-calendar-generator/">'
  'corporate deadline calendar generator</a> builds it from the two dates that '
  'matter, the <a href="' + SITE + '/guides/corporate-compliance-calendar/">'
  'guide to the corporate compliance calendar</a> explains each entry, and the '
  '<a href="' + SITE + '/guides/t2-filing-deadlines/">guide to T2 filing '
  'deadlines</a> covers the tax one in detail.'],
 table_h2='The Six Dates, and What Sets Each One',
 table_id='six-dates',
 heads=['The date', 'What falls due', 'What sets it',
        'What falling behind costs'],
 rows=[
  (('The fiscal year-end itself',
    'Nothing, but both tax clocks start here',
    'The first return the corporation ever filed',
    'Nothing. It is a starting line, not a deadline'), False),
  (('Six months after the year-end',
    'The T2 for that tax year',
    'Statute, counted from the year-end',
    'The year stays open. See the block below'), True),
  (('Two or three months after the year-end',
    'The balance due, where there is tax to pay',
    'Statute, and the corporation&rsquo;s own circumstances',
    'Interest, which a quiet year with nothing owing does not attract'), False),
  (('Within sixty days of the anniversary of incorporation',
    'The federal annual return, at $12.00',
    'The date on the certificate of incorporation',
    'Registry default, and eventually administrative dissolution'), False),
  (('The province&rsquo;s own annual return date',
    'The provincial annual return, where the province wants one',
    'Provincial statute, and sometimes the T2 itself',
    'Provincial default, on the same pattern'), False),
  (('Each GST/HST or payroll reporting period',
    'A return on that account, nil or not, while it stays open',
    'The reporting period CRA assigned to the account',
    'That account&rsquo;s own penalty regime, separate from the T2'), False)],
 table_after=[
  'The second row is the one this site exists for and the fourth is the one '
  'that causes the most damage, because registry dissolution removes the '
  'corporation while leaving its unfiled tax years behind. A corporation can be '
  'destroyed by the cheapest filing on the list.',
  'Rows five and six are conditional: they apply only while the corporation is '
  'registered in that province or holds that account. Closing an account the '
  'corporation no longer needs removes a date from the calendar permanently, '
  'which is a better fix than remembering it every quarter.'],
 table_info=(
  'The second row is our <a href="' + SITE + '/pricing/nil-t2-filing-cost/">'
  'published fee</a> for each quiet tax year. The '
  '<a href="' + SITE + '/tools/next-t2-due-date-checker/">next T2 due date '
  'checker</a> gives the next one, and the '
  '<a href="' + SITE + '/tools/due-date-weekend-holiday-shift-calculator/">'
  'weekend and holiday shift calculator</a> settles a date that lands on a '
  'Saturday or a statutory holiday.'),
 q_h2='Five Things to Set Up Once, Rather Than Remember Yearly',
 q_intro=('The point of all five is to stop the dates depending on anyone '
          'remembering them:'),
 questions=[
  'Write down the fiscal year-end and the date of incorporation together, in '
  'the same place. Nearly every missed deadline on a dormant corporation comes '
  'from working off one of the two and assuming it governs both.',
  'Close the accounts the corporation does not need. A GST/HST or payroll '
  'account kept open for a corporation that will never use it again generates '
  'filing obligations for as long as it stays open.',
  'Check the registered office address at the registry, and the address CRA '
  'holds, are both current. Both authorities write to the address on file and '
  'neither checks whether anyone is there.',
  'Decide who in the corporation signs. Form T183CORP is signed by an officer '
  'for each tax year, and a corporation whose sole officer has moved on has a '
  'signing problem before it has a filing one.',
  'Put the whole list on a calendar with reminders a month ahead, not on the '
  'date. A month is enough to find the figures for a quiet year; the date '
  'itself is not.'],
 warn=PENALTY_BLOCK,
 warn2=('The cheapest filing on the list is the one that can end the '
        'corporation. A registry can dissolve a corporation for missed annual '
        'returns while its CRA account is entirely in order, and the unfiled '
        'tax years survive the dissolution.'),
 q_after=(
  'The <a href="' + SITE + '/answers/how-long-do-i-have-to-file-a-t2-after-my-'
  'year-end/">answer on the filing deadline</a> takes the second row, the '
  '<a href="' + SITE + '/tools/cra-account-closure-sequencer/">CRA account '
  'closure sequencer</a> takes the second question, and the '
  '<a href="' + SITE + '/tools/involuntary-dissolution-risk-checker/">'
  'involuntary dissolution risk checker</a> takes the fourth row.'),
 q_info=(
  'Each year&rsquo;s return is prepared and transmitted here by Gondaliya CPA '
  'Professional Corporation, a registered EFILE electronic filer, with the '
  'CRA confirmation emailed within 3 business days of the signed Form '
  'T183CORP coming back.'),
 dark_h2='One Quiet Year at a Time, On Time',
 dark_sub=PRICE + ', for each tax year, filed before the six-month date.',
 cards=[
  ('The tax date never moves',
   'Six months after the fiscal year-end, every year, with no reminder sent. '
   'It is the one date on the list that is entirely predictable.'),
  ('The anniversary is a different month',
   'The federal annual return runs from the certificate of incorporation, not '
   'from the year-end. Two dates, and conflating them is the usual cause of a '
   'registry default.'),
  ('A year that was not quiet',
   'Income, a dividend or a disposition make it a different return, handled at '
   'gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('When is a nil T2 due?',
   'Six months after the fiscal year-end, the same as any other T2. Having '
   'nothing to report does not move the date.'),
  ('Does CRA send a reminder?',
   'Not reliably, and not as a matter of course. A reminder that a return is '
   'outstanding tends to arrive after the deadline rather than before it.'),
  ('Why is the annual return on a different date?',
   'Because it runs from the anniversary of incorporation rather than from the '
   'fiscal year-end. The two dates are usually months apart and are set by '
   'different authorities.'),
  ('What is the balance-due date for a nil year?',
   'There is no balance to pay on a true nil year, so the date passes without '
   'consequence. It matters only where there is tax owing.'),
  ('Can the GST/HST account be closed to reduce the list?',
   'Yes, and for a corporation that will not use it again that is the right '
   'move. An open account keeps expecting returns on its own cycle.'),
  ('What if a deadline lands on a weekend?',
   'It shifts to the next business day. The weekend and holiday shift '
   'calculator on this site works out which day that is.'),
  ('Is it worth filing a quiet year early?',
   'It costs the same and it closes the year. For a dormant corporation the '
   'practical argument for filing early is that nothing will prompt you '
   'later.'),
  ('I am already a few years behind.',
   'Each outstanding year is its own return, prepared oldest first at one price '
   'for each. Getting current is the step that makes a calendar useful '
   'afterwards.')],
))

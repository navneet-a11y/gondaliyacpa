# -*- coding: utf-8 -*-
"""Family 1 batch 14: the five Appendix A industries the footer already lists.

WHY THESE FIVE. The footer of every page carries an "Industries" column of
twelve labels written to Appendix A's names. Only two of the twelve resolve:
dental-professional and e-commerce. The other ten are plain spans, which is
the only reason the site is not already serving ten broken footer links.

Navneet asked for five. These five were chosen so that none of them duplicates
a live page's subject, because seven of the twelve name a topic a live page
already covers under a prefixed slug, and a second page on the same topic is a
near-duplicate whatever it is called:

  Shell                  live sibling is shelf-corporations, a different thing
  Real Estate Brokerage  live sibling is real-estate-holding, and the brokerage
                         is also kept clear of mortgage-brokerage, which is live
  Holding                base form; the live sibling is numbered-holding
  Numbered               base form; the live sibling is numbered-holding
  Restaurant             base form; the live sibling is closed-restaurant

Appendix A carries both the base form and its prefixed compounds as separate
entries, so building a base form beside a live prefixed sibling is on-plan,
not a duplicate. What makes it safe is that the two take different slices:

  shelf    never traded at all          | shell  traded once, then stopped
  numbered-holding  holds the group     | numbered  the number is the name
  real-estate-holding  owns the building| brokerage  earns the commission
  closed-restaurant  after the doors shut| restaurant  before they open
  numbered-holding  a forgotten entity  | holding  a deliberate structure

MEDICAL PROFESSIONAL IS DELIBERATELY NOT HERE. Appendix A #7 is
medical-professional-corporations and the live page is
medicine-professional-corporations. Those are the same corporation: "medicine
professional corporation" is the term the College authorises in Ontario and
"medical" is the colloquial form. Two pages would be one topic twice. That
one is a re-slug with a 301, not a build, and it waits on Navneet and Sharad
Gondaliya along with the other seven off-plan slugs.

RULE 8. holding-corporations is the page where Rule 8 does the most work: a
holding corporation that received a dividend, interest or rent is not nil, and
the page says so in the lede, in the not-nil boxes, in the checklist and in the
FAQ rather than once in passing. real-estate-brokerage carries the same
sentence for commission and trust interest. Neither page is allowed to read as
though holding assets were by itself a nil year.

THE FEE WORDING. As batch 13: "$300.00 plus HST per tax year", the family
form, because the six service cards in template 2682's services grid are
shared chrome no op rewrites and they say "plus HST" on all 55 live pages.
The 'fee' and 'overflow' keys stay the migration's mechanism.
"""

FEE = '$300.00 plus HST per tax year'
OVER = '$350.00 plus HST per year'
REVIEWED = 'Reviewed 7 December 2026.'

BATCH14 = {}

BATCH14['shell-corporations'] = {
    'name': 'Shell Corporations',
    'short': 'shell corporation',
    'plural': 'shell corporations',
    'kw': 'shell corporation nil t2',
    'title': 'Nil T2 Filing for Shell Corporations',
    'desc': 'A corporation kept registered after the business stopped still '
            'reaches a year end. What makes an empty year nil, what breaks it, '
            'and the flat fee for each one.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Shell Corporations',
    'lede': 'The business stopped and the corporation did not. Where no sale '
            'was made, no receivable was collected and no interest was '
            'credited, the year costs ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Corporation With Nothing Left Running',
    'intro': [
        'A corporation becomes a shell the day the operations stop and the '
        'registration does not. The trade is gone, the staff are gone and the '
        'premises are gone, but the entity is still incorporated, still has a '
        'business number, and still reaches a fiscal year end every twelve '
        'months. Keeping it is usually deliberate: a name worth holding, a '
        'contract that has not run out, a bank account nobody wants to close '
        'yet, or a buyer who may want the entity rather than the assets.',
        'None of that is activity. A corporation that holds a name and an '
        'empty account has nothing to report but the fact of itself, and that '
        'is what a nil return reports. What ends the quiet year is money '
        'arriving: a receivable from the old trade finally paid, interest '
        'credited on whatever balance is left, or a payment for the entity '
        'itself. Each of those is a receipt, and a year with a receipt is not '
        'a nil year.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Shell Corporation',
    'notnil_boxes': [
        ('An Empty Company Still Has a Year End',
         'The fiscal year end arrives on its own date whether or not anything '
         'moved through the company, and the return is owed for that year.'),
        ('The Old Trade Can Still Pay',
         'A receivable from the business that stopped is income of the year it '
         'is collected, however long after the doors closed it arrives.'),
        ('A Buyer Looks at the Filings First',
         'The reason to keep a shell is usually that somebody may want it, and '
         'the first thing that somebody checks is whether its years are filed.'),
        ('Unfiled Years Block the Wind-Up',
         'A corporation cannot be dissolved cleanly with years outstanding, so '
         'the gap has to be closed before the entity can be closed.'),
    ],
    'notnil_text': [
        'A shell is easy to stop thinking about, because nothing about it '
        'asks for attention. No invoices go out, no payroll runs, no supplier '
        'chases anything. The corporation simply sits, and the year ends '
        'without anybody noticing that it did. That is the whole problem: the '
        'obligation is tied to the existence of the corporation, not to '
        'whether it did anything, so the return comes due on a company that '
        'gave nobody a reason to remember it.',
        'The cost of forgetting lands later and all at once. A buyer asks for '
        'the filing history, a bank asks before it will keep the account open, '
        'or the Canada Revenue Agency issues a demand and then assesses the '
        'corporation on its own figures. Each of those turns a stack of quiet '
        'years into work that has to be done in order, oldest first, before '
        'anything else can proceed.',
    ],
    'sched_h': 'Schedules a Shell Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'Whatever is left: a bank balance, an uncollected receivable from the '
         'old trade, any loan to or from the shareholder, and the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with a collected receivable or credited interest '
         'entered against the year it was actually received.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and that no audit or review was '
         'performed, which is the usual position for an empty corporation.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more, which on a '
         'shell is almost always a single person or a single holdco.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which matters where '
         'the entity was incorporated and then never traded at all.'),
        ('Schedule 8', 'Capital cost allowance', 'Only if assets remain',
         'Filed where depreciable property was retained rather than sold off '
         'when the trade stopped. Most shells have none left.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'corporation whose balance sheet has outlasted its trade. '
                  + REVIEWED,
    'sched_boxes': [
        ('An Empty Account Is Still a Balance Sheet',
         'A bank balance of a few hundred dollars is an asset, and the shares '
         'issued against it are equity, so Schedules 100 and 125 are filed '
         'even where nothing at all happened in the year.'),
        ('Interest Is the Common Surprise',
         'A balance sitting in an account can be credited with interest '
         'without anybody doing anything. That credit is income, and it is the '
         'single most frequent reason a shell year turns out not to be nil.'),
        ('A Shareholder Loan Does Not Disappear',
         'Money the owner put in or took out stays on the balance sheet until '
         'it is repaid or formally forgiven, and it carries forward from one '
         'quiet year to the next.'),
    ],
    'chk_yes': [
        'No sale, service or trade of any kind took place',
        'No receivable from the old business was collected',
        'No interest or other credit reached the account',
        'No asset was sold, transferred or written off for value',
        'Nothing was received for the corporation or its name',
    ],
    'chk_no': [
        'A receivable from the former trade was paid',
        'Interest was credited on a retained balance',
        'An asset left behind was sold or traded in',
        'A payment was taken for the entity, its name or its contract',
        'Rent, a royalty or a commission reached the corporation',
    ],
    'chk_both': [
        'An empty year still ends on its own date and still owes a return',
        'A retained bank balance and a shareholder loan are reported each year',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so the balance sheet carries forward',
        'The corporation exists until it is dissolved, and so does the filing',
    ],
    'why_h': 'Why an Empty Corporation Is Filed This Way',
    'why': [
        ('Built for the Year With Nothing In It',
         'The whole service assumes a company that did nothing. There is no '
         'discovery call and no engagement letter for a return that reports an '
         'empty account and a share balance.'),
        ('A Stack of Years at One Price',
         'Four quiet years cost four times ' + FEE.replace(' per tax year', '') +
         ' and nothing else. A shell that was forgotten for a while is the '
         'ordinary case here, not an exception.'),
        ('The Nil Test Comes First',
         'The year is checked against collections, interest and disposals '
         'before anything is charged. A year with a receipt in it is sent to '
         'the right service instead.'),
        ('Filed So the Entity Can Be Used or Closed',
         'The point of keeping a shell is that it can be sold, revived or '
         'wound up. All three need the filing history complete first.'),
    ],
    'strip': [
        ('No Trade, Still a Year',
         'The year end does not ask whether the company traded.'),
        ('Oldest Year First',
         'Balances carry forward, so the order the returns go in matters.'),
        ('Signed on Screen',
         'One T183CORP for each year, signed in a browser.'),
    ],
    'svc_h': 'What a Shell Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years After the Trade Stopped',
    'proc_lede': 'Four steps. What is left in the company is identified '
                 'before any year is called nil.',
    'proc_note': 'Money received, not work performed, is what ends a quiet '
                 'year:',
    'steps': [
        ('Find What the Company Still Holds',
         'The bank balance, any uncollected receivable, any asset never '
         'disposed of and any shareholder loan are listed. That list is the '
         'balance sheet for every year that follows.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which on a long-quiet corporation is often not the date the '
         'owner remembers.'),
        ('Test Each Year for a Receipt',
         'Every year is checked separately for a collection, an interest '
         'credit or a disposal. One receipt moves that year, and only that '
         'year, off the nil return.'),
        ('Sign and Transmit, Oldest First',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With Nothing In It',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which the corporation did nothing is ' + FEE +
                  '. That covers the T2, the GIFI schedules, Schedule 50, '
                  'Schedule 24 on a first return, CPA review and electronic '
                  'filing. Where a year turns out to have a receipt in it, '
                  'that year is not nil and moves to gondaliyacpa.ca at ' +
                  OVER + '.',
    'geo_h': 'Shell Corporations Filed Across Canada',
    'cta_h': 'File the Years the Company Sat Idle',
    'faq': [
        ('The company has done nothing for three years. Do we file all three?',
         'Yes, one return for each year. The corporation existed through all '
         'three and each year end brought its own T2 with it.'),
        ('Is a shell corporation with only a bank account nil?',
         'It can be, provided nothing was credited to the account. Holding a '
         'balance is not income. Interest paid on that balance is, and that '
         'turns the year into a return with income to report.'),
        ('We collected an old invoice last year. Is that year still nil?',
         'No. A receivable from the former trade is income of the year it is '
         'collected, however long after the business stopped it arrives. That '
         'one year is a full T2 and is handled by Gondaliya CPA Professional '
         'Corporation at ' + OVER + '.'),
        ('What is the difference between this and a shelf corporation?',
         'A shelf corporation was incorporated and never traded at all. A '
         'shell traded and then stopped, so it usually has a history, a '
         'balance sheet and sometimes receivables that a shelf company never '
         'had.'),
        ('Can we just stop filing until we need the company again?',
         'The obligation does not pause. Each skipped year stays open, and '
         'reviving the corporation for a sale or a new contract means filing '
         'all of them first anyway, usually under time pressure.'),
        ('Does keeping the name registered count as activity?',
         'No. Holding a corporate name is not a transaction and produces no '
         'revenue. The year stops being nil only when money reaches the '
         'corporation.'),
        ('Someone wants to buy the company itself. What then?',
         'A payment for the shares is received by the shareholder, not by the '
         'corporation, so it does not by itself make the corporate year '
         'non-nil. A payment to the corporation for its name or a contract '
         'would. The filing history is checked in either case.'),
        ('How many unfiled years can be filed at once?',
         'No limit applies. A company left alone for six years is six '
         'returns, each signed on its own form, and they are prepared in date '
         'order because every opening balance is the previous closing one.'),
        ('Is the T183CORP signed once or once per year?',
         'Once per tax year. A corporation catching up four years signs four '
         'T183CORP forms, all of them in a browser through a secure portal.'),
        ('What has to happen before the company can be dissolved?',
         'Anything left in it is dealt with, every outstanding year is filed, '
         'and a clearance certificate is requested last. Unfiled years stop '
         'that sequence at the first step.'),
    ],
}

BATCH14['real-estate-brokerage-corporations'] = {
    'name': 'Real Estate Brokerage Corporations',
    'short': 'real estate brokerage corporation',
    'plural': 'real estate brokerage corporations',
    'kw': 'real estate brokerage corporation nil t2',
    'title': 'Nil T2 Filing for Real Estate Brokerage Corporations',
    'desc': 'A registered brokerage can hold its registration through a year '
            'with no deal closed. Why one commission ends a nil year, and the '
            'flat fee for a quiet one.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Real Estate Brokerage Corporations',
    'lede': 'The registration is annual and the market is not. Where no '
            'commission, referral fee or trust interest reached the '
            'brokerage, the year costs ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Registered Brokerage That Closed No Deals',
    'intro': [
        'A brokerage corporation can hold its registration through a year in '
        'which it closes nothing. The registration renews on its own cycle, '
        'the broker of record stays in place, insurance stays current and the '
        'trust account stays open, all of which cost money and none of which '
        'earns any. A one-broker brokerage between markets, a brokerage whose '
        'agents have all moved, or one kept registered while its owner works '
        'elsewhere can run a full fiscal year without a single completed '
        'transaction.',
        'What ends that year is a commission, and a commission is earned when '
        'a deal completes rather than when it is signed. A firm deal that '
        'collapses before closing produces nothing. A deal that closes pays '
        'the brokerage, and the brokerage is the party the cheque is made out '
        'to even where almost all of it is paid straight out to the agent. A '
        'referral fee from another brokerage does the same thing, and so does '
        'interest credited to the corporation.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Brokerage Corporation',
    'notnil_boxes': [
        ('Registration Does Not Pause the Year',
         'The fiscal year end arrives whether the brokerage closed forty deals '
         'or none, and the return is owed for that year either way.'),
        ('One Closing Ends the Nil Year',
         'A single completed transaction pays commission to the corporation, '
         'and commission received is revenue of the year the deal closed.'),
        ('The Regulator and the Agency Are Separate',
         'Filing the annual information a real estate regulator asks for does '
         'nothing about a corporate tax return, and neither one substitutes '
         'for the other.'),
        ('A Gap Is Visible When the Brokerage Is Sold',
         'Buying a book of business means buying the corporation or its '
         'assets, and the first thing examined is whether its years are '
         'filed.'),
    ],
    'notnil_text': [
        'The quiet year is a real pattern in this business rather than a '
        'failure. Agents leave for another brokerage and the roster empties. '
        'A brokerage is registered ahead of a launch that slips. An owner '
        'keeps the registration alive while working under somebody else for a '
        'season. In each case the costs run, the registration renews, and '
        'nothing completes.',
        'Where it goes wrong is the assumption that no income means no '
        'return. The obligation follows the corporation, not the deal flow, '
        'so a year with an empty transaction log still has a year end and '
        'still owes a T2. Left alone, those years stay open, and they surface '
        'when the brokerage is sold, when a lender asks, or when the Canada '
        'Revenue Agency issues a demand and assesses the corporation on '
        'figures nobody chose.',
    ],
    'sched_h': 'Schedules a Brokerage Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'Commission receivable on deals that closed but have not settled, '
         'the operating account, prepaid insurance and registration, office '
         'equipment, and the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any commission, referral fee or credited '
         'interest entered against the year the deal actually completed.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and that no audit or review was '
         'performed, which is normal for a brokerage with no completed deals.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more, which on a '
         'small brokerage is usually the broker of record alone.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which catches a '
         'brokerage registered in one year and launched in the next.'),
        ('Schedule 8', 'Capital cost allowance', 'Only if assets are held',
         'Filed where office equipment, signage or a vehicle sits on the '
         'books. A brokerage working from a laptop often has none.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'registered brokerage whose transaction log is empty for '
                  'the year. ' + REVIEWED,
    'sched_boxes': [
        ('Money Held in Trust Is Not the Brokerage Money',
         'Deposits held for the parties to a transaction are not revenue and '
         'are not the corporation assets. They are held on behalf of others '
         'and are reported as what they are, not as income of the brokerage.'),
        ('Interest Credited to the Corporation Counts',
         'Interest that reaches the brokerage own account, rather than being '
         'dealt with under the rules that govern a trust deposit, is income '
         'and makes the year a reporting year.'),
        ('Commission Receivable Is Not a Nil Year',
         'A deal that closed before the year end but settled after it is '
         'still earned in the year it closed, and that year is not nil even '
         'though no money had arrived by the year end.'),
    ],
    'chk_yes': [
        'No transaction completed in the year',
        'No commission was received or became receivable',
        'No referral or finder fee was paid to the brokerage',
        'No interest was credited to the corporation own account',
        'No equipment, listing or book of business was sold',
    ],
    'chk_no': [
        'A transaction closed and commission was earned',
        'A referral fee arrived from another brokerage',
        'Interest was credited to the corporation own account',
        'A deposit was forfeited and released to the brokerage',
        'Office equipment or a vehicle was sold or traded in',
    ],
    'chk_both': [
        'A year with no closings still ends on its own date and owes a return',
        'Prepaid registration and insurance are reported at each year end',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so balances carry forward correctly',
        'The regulator annual filing is separate from the corporate return',
    ],
    'why_h': 'Why Brokerages Use This for a Year With No Closings',
    'why': [
        ('For the Year the Roster Emptied',
         'Agents gone, registration renewed, insurance current and no deal '
         'completed. The year ends on its own date regardless.'),
        ('Earned at Closing, Not at Signing',
         'A firm deal that fell apart before completion paid the brokerage '
         'nothing, and a year of collapsed deals can be a genuine nil year.'),
        ('One Price Whatever the Market Did',
         'Three quiet years cost three times ' + FEE.replace(' per tax year', '') +
         '. No hourly billing and no surcharge for the catch-up.'),
        ('Tested Before It Is Charged',
         'Commission, referral fees and credited interest are checked first. '
         'A year with any of them is not nil and is sent to the right '
         'service.'),
    ],
    'strip': [
        ('No Closings, Still a Year',
         'The year end does not read the transaction log.'),
        ('Each Year Its Own Return',
         'Two quiet years are two T2 returns and two signatures.'),
        ('Nothing to Print',
         'The T183CORP is signed through a secure portal.'),
    ],
    'svc_h': 'What a Brokerage Corporation Commonly Needs Alongside',
    'proc_h': 'Filing a Year With No Completed Transactions',
    'proc_lede': 'Four steps. Every closing in the year is accounted for '
                 'before the year is called nil.',
    'proc_note': 'Completion, not the listing or the offer, is what ends a '
                 'quiet year:',
    'steps': [
        ('Account for Every Completion',
         'Each transaction that reached completion inside the year is listed '
         'against its closing date. One completion makes that year a revenue '
         'year even where the money arrived later.'),
        ('Separate Trust From Brokerage Money',
         'Deposits held for the parties are set apart from the corporation '
         'own funds, so that what belongs to others is never reported as '
         'income of the brokerage.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, or the transmission is rejected before it is assessed.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With No Closings',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which no transaction completed is ' + FEE +
                  ', whatever the registration cost to keep and however many '
                  'deals fell through. That covers the T2, the GIFI '
                  'schedules, Schedule 50, Schedule 24 on a first return, CPA '
                  'review and electronic filing. A year with a commission in '
                  'it is not nil and moves to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Brokerage Corporations Filed Across Canada',
    'cta_h': 'File the Years With No Deal Closed',
    'faq': [
        ('No deal closed all year. Does the brokerage still file a T2?',
         'Yes. The return is owed for every tax year the corporation exists, '
         'and an empty transaction log does not change the year end or the '
         'obligation that follows it.'),
        ('A deal closed in the year but we were paid after year end. Is it nil?',
         'No. Commission is earned when the transaction completes, so it '
         'belongs to the year of closing even where the money arrived later. '
         'That year is a full T2 handled at ' + OVER + '.'),
        ('Does money in the trust account make the year non-nil?',
         'Not by itself. Deposits held for the parties to a transaction are '
         'not the brokerage revenue and are not its assets. What matters is '
         'whether anything was credited to the corporation own account.'),
        ('We renewed the registration and paid insurance. Is that activity?',
         'No. Those are costs, not receipts, and a year of expenses with no '
         'income is still a nil year for this purpose. The expenses are '
         'simply not deducted against revenue that does not exist.'),
        ('A referral fee came in from another brokerage. What then?',
         'That is income of the corporation and the year is not nil. One '
         'referral fee is enough to move the year to a full return with '
         'income to report.'),
        ('How is this different from a mortgage brokerage?',
         'A different regulator, a different licence and a different payer. A '
         'mortgage brokerage is paid by lenders on funded loans; a real '
         'estate brokerage is paid on completed property transactions. The '
         'nil test is the same, but what breaks it is not.'),
        ('Can the broker of record file personally instead?',
         'No. A corporation files its own T2 whatever its officers do on '
         'their personal returns, and a personal return never discharges a '
         'corporate filing obligation.'),
        ('How many unfiled years can be caught up at once?',
         'As many as are outstanding, in one engagement. Order matters here '
         'more than most: commission receivable at one year end is the '
         'settlement recorded in the next, so the years are prepared in '
         'sequence rather than together.'),
        ('What happens if the brokerage never files?',
         'An unfiled year does not expire. The Canada Revenue Agency can '
         'demand the return and, where it still does not arrive, assess the '
         'brokerage on an estimate of its own. In practice the gap is found '
         'first by whoever is buying the book of business.'),
        ('We are closing the brokerage. What order does this go in?',
         'The registration is wound up with the regulator, the trust account '
         'is reconciled and closed, every outstanding year is filed, and '
         'clearance comes last.'),
    ],
}

BATCH14['holding-corporations'] = {
    'name': 'Holding Corporations',
    'short': 'holding corporation',
    'plural': 'holding corporations',
    'kw': 'holding corporation nil t2',
    'title': 'Nil T2 Filing for Holding Corporations',
    'desc': 'A holdco that received a dividend, interest or rent is not nil. '
            'Where the shares below it paid nothing, the year is, and it '
            'costs a flat fee.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Holding Corporations',
    'lede': 'A holding corporation that received a dividend, interest or rent '
            'is not nil. Where the shares below it paid nothing all year, '
            'the year is nil and costs ' + FEE + '.',
    'intro_h': 'When a Holdco Year Is Nil, and When It Is Not',
    'intro': [
        'A holding corporation is built on purpose. It sits above an '
        'operating company to take profits out of reach of trade creditors, '
        'to hold the frozen shares after an estate freeze, to let a family '
        'trust sit in the structure, or simply to keep retained earnings '
        'somewhere other than the company that earns them. None of that is '
        'activity in the sense the return cares about. The holdco holds, and '
        'in a year when what it holds pays nothing, it has nothing to report '
        'but its own balance sheet.',
        'The distinction matters more here than almost anywhere else, so it '
        'is worth stating plainly. A holding corporation that received a '
        'dividend from the company below it is not filing a nil return. '
        'Neither is one that was paid interest on a loan to the operating '
        'company, or rent on a property it owns. Each of those is income to '
        'the holdco and makes the year a full T2 with income to report. The '
        'nil year is the year in which the structure stood still: no '
        'dividend declared, no interest paid, no rent collected, nothing '
        'sold.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Holding Corporation',
    'notnil_boxes': [
        ('A Dividend Received Is Not a Nil Year',
         'Money moved up from the operating company is income to the holdco. '
         'The year it arrives is a full return with income to report, not a '
         'nil one.'),
        ('Interest and Rent Do the Same Thing',
         'A shareholder loan that pays interest, or a property that collects '
         'rent, makes the holdco year a reporting year on exactly the same '
         'principle as a dividend.'),
        ('The Structure Below Is Affected',
         'An unfiled holdco sits above the operating company in every lender '
         'review and every sale process, and a gap at the top is a gap in the '
         'whole group.'),
        ('A Freeze or a Sale Waits on the Filings',
         'Reorganising, unwinding a freeze or selling the opco all run '
         'through the holdco, and none of it proceeds cleanly with years '
         'outstanding.'),
    ],
    'notnil_text': [
        'The holdco is the entity in a group most likely to be overlooked, '
        'because nothing visible happens inside it. The operating company '
        'invoices, hires and files; the holding company sits above it and, in '
        'a year with no distribution, does nothing anybody would write down. '
        'The year end still arrives, and the obligation attaches to the '
        'corporation rather than to whether it moved any money.',
        'The cost of a gap at the top of a structure is disproportionate. A '
        'lender reviewing the group, a buyer pricing the operating company, '
        'or an accountant asked to unwind a freeze all begin by reading the '
        'holdco filings. Where those are missing, the work stops until they '
        'are complete, and the Canada Revenue Agency can meanwhile issue a '
        'demand and assess the holding corporation on figures nobody chose.',
    ],
    'sched_h': 'Schedules a Holding Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'The investment in the operating company, any loan to or from it, '
         'cash or securities held, property owned, and the share capital. A '
         'holdco always has a balance sheet.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any dividend, interest or rent entered against '
         'the year it was received rather than the year it was declared.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and that no audit or review was '
         'performed, which is the usual position for a holdco with no '
         'distribution in the year.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more. On a '
         'holdco this is the individual, the spouse or the family trust that '
         'sits above it.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which catches a '
         'holdco set up in one year and used from the next.'),
        ('Schedule 8', 'Capital cost allowance', 'Only if assets are held',
         'Filed where the holdco owns depreciable property in its own right, '
         'such as a building leased to the operating company.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'corporation whose only function is to hold. ' + REVIEWED,
    'sched_boxes': [
        ('Holding Shares Is Not Receiving Income',
         'Owning the operating company produces nothing until that company '
         'declares something. A year in which the shares paid no dividend is '
         'a year with no income from them.'),
        ('The GIFI Schedules Are Not Optional Here',
         'A holding corporation has a balance sheet by definition. Share '
         'capital, the investment in the opco and any intercompany loan all '
         'have to be reported even where the income statement is empty.'),
        ('An Intercompany Loan Carries Forward',
         'Money lent down to the operating company or taken up from it stays '
         'on the balance sheet from one year to the next until it is repaid, '
         'and it is reported at every year end.'),
    ],
    'chk_yes': [
        'No dividend was received from any company below',
        'No interest was paid on a loan to the operating company',
        'No rent was collected on property the holdco owns',
        'No shares, securities or property were sold',
        'No management or service fee was charged to the group',
    ],
    'chk_no': [
        'A dividend was received from the operating company',
        'Interest was paid on an intercompany or shareholder loan',
        'Rent was collected on a property the holdco owns',
        'Shares, securities or property were sold or transferred',
        'A management fee was charged down to the operating company',
    ],
    'chk_both': [
        'A year with no distribution still ends and still owes a return',
        'The investment in the operating company is reported every year',
        'An intercompany loan is reported at each year end until repaid',
        'Every unfiled year stays open until its return is transmitted',
        'Returns go oldest first so the balance sheet carries forward',
    ],
    'why_h': 'Why Holding Corporations Use This for a Still Year',
    'why': [
        ('For the Year the Structure Stood Still',
         'No dividend declared, no interest paid, nothing sold. The holdco '
         'held what it held and the year ended on its own date.'),
        ('The Nil Test Is Run First',
         'Dividends, interest, rent and disposals are checked before anything '
         'is charged, because on a holdco any one of them means the year is '
         'not nil.'),
        ('One Price Across the Quiet Years',
         'Five still years cost five times ' + FEE.replace(' per tax year', '') +
         ' and nothing else, which is the common position for a holdco left '
         'alone between transactions.'),
        ('Filed So the Group Reads Cleanly',
         'A lender, a buyer or an adviser reading the structure starts at the '
         'top. The point of filing the still years is that the top is '
         'complete.'),
    ],
    'strip': [
        ('Holding Is Not Earning',
         'Shares that paid nothing produced nothing to report.'),
        ('A Dividend Changes the Year',
         'One distribution up and that year is a full return.'),
        ('One Signature Per Year',
         'Each tax year carries its own T183CORP.'),
    ],
    'svc_h': 'What a Holding Corporation Commonly Needs Alongside',
    'proc_h': 'Filing a Year With No Distribution',
    'proc_lede': 'Four steps. Everything that moved between the companies is '
                 'identified before a year is called nil.',
    'proc_note': 'Receipt by the holdco, not activity below it, is what ends '
                 'a still year:',
    'steps': [
        ('Trace What Moved Up',
         'Every dividend, interest payment, rent receipt and management fee '
         'reaching the holding corporation is listed against its year. One of '
         'them moves that year off the nil return.'),
        ('Fix the Balance Sheet Position',
         'The investment in the operating company, any intercompany loan and '
         'any property held are set out, because they are reported at every '
         'year end whether or not anything was received.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which on a holdco is often different from the operating '
         'company year end.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With No Distribution',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which the holding corporation received nothing '
                  'is ' + FEE + ', whatever sits on its balance sheet. That '
                  'covers the T2, the GIFI schedules, Schedule 50, Schedule '
                  '24 on a first return, CPA review and electronic filing. A '
                  'year with a dividend, interest or rent in it is not nil '
                  'and moves to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Holding Corporations Filed Across Canada',
    'cta_h': 'File the Years the Structure Stood Still',
    'faq': [
        ('Our holdco received a dividend. Is that a nil return?',
         'No, and this is the line that matters most on a holdco. Money '
         'moved up from the company below is a receipt, which puts that year '
         'into a full return reporting the income. Those years are prepared '
         'by Gondaliya CPA Professional Corporation at ' + OVER + '.'),
        ('The opco paid nothing up last year. Is the holdco year nil?',
         'It can be. Holding shares that paid no dividend produces no income, '
         'so a year in which nothing moved up, no interest was paid and '
         'nothing was sold is a nil year.'),
        ('Does the holdco file even though the opco files its own return?',
         'Yes. Each corporation files its own T2. The operating company '
         'return says nothing about the holding company obligation, and the '
         'two have separate year ends more often than not.'),
        ('We charge a management fee down to the operating company. What then?',
         'That fee is income to the holding corporation in the year it is '
         'charged, so the year is not nil even though the money came from '
         'inside the group.'),
        ('The holdco owns the building the opco works from. Is it nil?',
         'Only in a year with no rent. A holding corporation that collects '
         'rent is not nil, and rent charged within the group counts in '
         'exactly the same way as rent from a stranger.'),
        ('Which schedules does a holdco with no income file?',
         'Schedules 100, 125, 141 and usually 50, plus Schedule 24 on the '
         'first return. The balance sheet schedules are filed even where the '
         'income statement is nil, because a holdco always has one.'),
        ('Can we skip the holdco return in a year nothing happened?',
         'No. The obligation is tied to the corporation existing, not to '
         'whether anything moved. Each skipped year stays open until its '
         'return is transmitted.'),
        ('How many unfiled years can be filed at once?',
         'There is no maximum. What governs the work is sequence, not '
         'volume: the investment in the company below and any intercompany '
         'loan have to roll from one year end into the next, so the returns '
         'are built in date order.'),
        ('What happens to a holding corporation that never filed?',
         'Nothing closes a missing year on its own. A demand can be issued '
         'and an assessment raised on figures the Agency chooses, and until '
         'then the hole sits at the top of the structure, which is exactly '
         'where a lender or a buyer starts reading.'),
        ('We are unwinding the structure. What order does this go in?',
         'The operating company position is settled, anything held is '
         'distributed or transferred, every outstanding year is filed for '
         'both companies, and clearance comes last.'),
    ],
}

BATCH14['numbered-corporations'] = {
    'name': 'Numbered Corporations',
    'short': 'numbered corporation',
    'plural': 'numbered corporations',
    'kw': 'numbered corporation nil t2',
    'title': 'Nil T2 Filing for Numbered Corporations',
    'desc': 'The number is the legal name, and it files like any other '
            'corporation. What makes a quiet year nil, what breaks it, and '
            'the flat fee per year.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Numbered Corporations',
    'lede': 'A number instead of a name changes nothing about the return. '
            'Where nothing was invoiced, sold or collected, the year costs ' +
            FEE + '.',
    'intro_h': 'Nil T2 Filing When the Number Is the Legal Name',
    'intro': [
        'A numbered corporation is one that was incorporated without choosing '
        'a name, so the registry assigned it a number and that number is its '
        'legal name. People incorporate this way because it is quicker, '
        'because a name search was not wanted, or because the business was '
        'always going to trade under something else registered separately. '
        'The entity is in every other respect an ordinary corporation: it '
        'can hire, invoice, borrow and own, and it reaches a fiscal year end '
        'every twelve months like any other.',
        'That last point is what catches people. A numbered corporation that '
        'has gone quiet looks like nothing at all on paper, because there is '
        'no name to recognise and often no trade name still in use. The year '
        'end arrives anyway. Where the corporation invoiced nobody, sold '
        'nothing and collected nothing, that year is nil and reports exactly '
        'that. Where any money came in, under the number or under a '
        'registered trade name, the year is not nil.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Numbered Corporation',
    'notnil_boxes': [
        ('A Number Still Reaches a Year End',
         'Having no name does not change the fiscal year end or the return '
         'that follows it. The obligation is identical to a named '
         'corporation.'),
        ('Trade Name Income Is the Corporation Income',
         'Money earned under a registered business name belongs to the '
         'corporation behind it, so a year that looks empty under the number '
         'may not be.'),
        ('A Demand Can Name Several Years',
         'Quiet numbered corporations accumulate unfiled years quietly, and a '
         'demand to file usually arrives naming more than one of them.'),
        ('A Name Change Does Not Reset Anything',
         'Giving the corporation a name later leaves the same entity with the '
         'same history, including every year that was never filed under the '
         'number.'),
    ],
    'notnil_text': [
        'The number is the thing that makes this entity easy to lose. There '
        'is no brand to remind anyone it exists, correspondence arrives '
        'addressed to a string of digits, and where the business traded under '
        'a separate registered name, the owner may think of that name as the '
        'business and the corporation as paperwork. The corporation is the '
        'taxpayer, and it is the corporation that owes a return for every '
        'year it exists.',
        'Left unfiled, the years stay open and the figures stop being yours '
        'to choose. The Canada Revenue Agency can issue a demand and then '
        'assess the corporation arbitrarily on its own estimate. Meanwhile a '
        'bank, a buyer or a registry asking about the entity gets a filing '
        'history with holes in it, and the number that was convenient at '
        'incorporation becomes the thing nobody can account for.',
    ],
    'sched_h': 'Schedules a Numbered Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'Whatever the corporation holds: the bank account, any equipment '
         'from the trade, amounts owed to or by the shareholder, and the '
         'shares issued.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with anything invoiced or collected under the '
         'number or a registered trade name entered against its own year.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and that no audit or review was '
         'performed, which is the usual position on a quiet year.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more. On a '
         'numbered corporation that is very often one individual.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which catches a '
         'numbered corporation set up and then never traded.'),
        ('Schedule 8', 'Capital cost allowance', 'Only if assets are held',
         'Filed where equipment or a vehicle from the trade is still on the '
         'books rather than sold when the work stopped.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'corporation whose legal name is its registry number. ' +
                  REVIEWED,
    'sched_boxes': [
        ('The Return Carries the Number Exactly',
         'The corporation name on the return is the number as the registry '
         'holds it, including the jurisdiction wording that follows it. A '
         'mismatch is a common reason a transmission is rejected.'),
        ('A Business Name Is Not a Second Taxpayer',
         'A registered trade name is a label the corporation operates under, '
         'not a separate entity. It has no return of its own and everything '
         'it earned belongs to the corporation.'),
        ('Federal and Provincial Numbers Differ',
         'A federally incorporated number and a provincially incorporated '
         'one are formatted differently, and the return has to match the '
         'registry that actually issued it.'),
    ],
    'chk_yes': [
        'Nothing was invoiced under the number or a trade name',
        'No sale, service or contract produced a receipt',
        'No equipment or vehicle was sold or traded in',
        'No interest or other credit reached the account',
        'No rent, royalty or commission was collected',
    ],
    'chk_no': [
        'An invoice was issued or paid under any name the corporation uses',
        'A contract or job produced money in the year',
        'Equipment or a vehicle was sold, traded or written off for value',
        'Interest was credited on a retained balance',
        'Rent, a royalty or a commission was received',
    ],
    'chk_both': [
        'A quiet year still ends on its own date and still owes a return',
        'The number is the legal name and is carried exactly on the return',
        'Income under a registered trade name is income of the corporation',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so balances carry forward correctly',
    ],
    'why_h': 'Why Numbered Corporations Are Filed This Way',
    'why': [
        ('Built for the Year Nothing Was Invoiced',
         'The service assumes a corporation that earned nothing. There is no '
         'discovery call and no engagement letter for a return that reports '
         'an empty year.'),
        ('The Number Is Carried Correctly',
         'The corporation name is taken from the registry rather than from '
         'memory, which is what stops the transmission being rejected on a '
         'name mismatch.'),
        ('Several Years at One Price',
         'Six quiet years cost six times ' + FEE.replace(' per tax year', '') +
         '. A numbered corporation left alone for years is the ordinary case '
         'here.'),
        ('Tested Before It Is Charged',
         'Invoices, collections and disposals under every name the '
         'corporation uses are checked first, and a year with any of them is '
         'sent to the right service.'),
    ],
    'strip': [
        ('A Number Files Like a Name',
         'The obligation does not change with the absence of a name.'),
        ('Trade Name Money Counts',
         'Earned under the trade name is earned by the corporation.'),
        ('Oldest Year First',
         'Each year opens where the last one closed.'),
    ],
    'svc_h': 'What a Numbered Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Quiet Years of a Numbered Corporation',
    'proc_lede': 'Four steps, starting with the registry record rather than '
                 'with the books.',
    'proc_note': 'Money received under any name the corporation uses is what '
                 'ends a quiet year:',
    'steps': [
        ('Take the Name From the Registry',
         'The corporation legal name is the number exactly as the registry '
         'records it. That string goes on the return, and any registered '
         'trade name is noted separately.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds. On a corporation that never traded, that date is frequently '
         'not the one the owner expects.'),
        ('Test Each Year for a Receipt',
         'Every year is checked for an invoice, a collection or a disposal '
         'under the number and under any trade name. One receipt moves that '
         'year off the nil return.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Quiet Year',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which the corporation earned nothing is ' + FEE +
                  ', whether it traded under the number, under a registered '
                  'name, or not at all. That covers the T2, the GIFI '
                  'schedules, Schedule 50, Schedule 24 on a first return, CPA '
                  'review and electronic filing. A year with a receipt in it '
                  'is not nil and moves to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Numbered Corporations Filed Across Canada',
    'cta_h': 'File the Years the Number Sat Quiet',
    'faq': [
        ('Does a numbered corporation need a name before it can file?',
         'No, and naming it later would not change anything either. '
         'Whatever the registry issued is what the company is called in law, '
         'and that exact string belongs in the name field. Getting it wrong '
         'is a common cause of a rejected transmission.'),
        ('We never used the company at all. Do we still file?',
         'Yes, for every year since incorporation. A corporation that never '
         'traded still reached a year end each year, and Schedule 24 is '
         'filed with the first of those returns.'),
        ('We traded under a registered business name. Does that change it?',
         'Not the obligation. A business name is a label the corporation '
         'operates under, not a separate taxpayer, so anything earned under '
         'it is income of the corporation and makes that year non-nil.'),
        ('If we give the company a name now, do the old years go away?',
         'No. A name change leaves the same corporation with the same '
         'history and the same unfiled years. Nothing about the number is '
         'erased by naming it.'),
        ('How is this different from a numbered holding corporation?',
         'Only in what the corporation does. A numbered holding corporation '
         'exists to hold shares or property; a numbered corporation may have '
         'traded, employed people and invoiced customers. The nil test is the '
         'same for both.'),
        ('The company has equipment but earned nothing. Is the year nil?',
         'It can be. Owning equipment is not income. Selling a piece of it is, '
         'so a year with a disposal in it is a full return rather than a nil '
         'one.'),
        ('Can the owner report the company income on a personal return?',
         'No. A corporation is a separate taxpayer and files its own T2 '
         'whatever the shareholder does personally. A personal return never '
         'discharges the corporate obligation.'),
        ('How many unfiled years can be caught up at once?',
         'However many are outstanding. One return per year, each signed '
         'separately, and the registry name goes on every one of them. They '
         'are prepared in date order so figures roll forward correctly.'),
        ('What happens to a numbered corporation that never filed?',
         'Nothing resolves it by itself. A demand to file can be issued, an '
         'arbitrary assessment can follow it, and dissolving the entity is '
         'not possible while any year is still outstanding.'),
        ('We want to close the company. What order does this go in?',
         'Anything still held is dealt with, every outstanding year is filed, '
         'the articles are dissolved with the registry that issued the '
         'number, and clearance is requested last.'),
    ],
}

BATCH14['restaurant-corporations'] = {
    'name': 'Restaurant Corporations',
    'short': 'restaurant corporation',
    'plural': 'restaurant corporations',
    'kw': 'restaurant corporation nil t2',
    'title': 'Nil T2 Filing for Restaurant Corporations',
    'desc': 'A restaurant corporation reaches a year end before it ever '
            'serves anyone. Why a deposit or a gift card ends a nil year, '
            'and what a quiet one costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Restaurant Corporations',
    'lede': 'The lease starts long before the first cover. Where nothing was '
            'served, sold or taken as a deposit, the year costs ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Restaurant That Has Not Opened Yet',
    'intro': [
        'A restaurant corporation usually exists for a year before it feeds '
        'anybody. The company is incorporated to sign the lease, the '
        'build-out runs long, equipment is ordered, a licence application '
        'sits with a municipality, and a fiscal year end goes past with the '
        'dining room still a construction site. The same thing happens in the '
        'middle of a restaurant life: a location closes, a new lease is '
        'signed, and a full year passes between the last cover at one address '
        'and the first at the next.',
        'Those years have costs and no revenue, which is not the same as '
        'having nothing to report. The corporation still reaches its year '
        'end and still owes a T2. What makes the year genuinely nil is that '
        'nothing came in: no covers, no deposit held on a booking, no gift '
        'card sold, no equipment moved on for money. Any one of those is a '
        'receipt, and a year with a receipt in it is a full return rather '
        'than a nil one.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Restaurant Corporation',
    'notnil_boxes': [
        ('A Build-Out Year Still Ends',
         'The fiscal year end arrives whether or not the kitchen was ever '
         'commissioned, and the return is owed for that year.'),
        ('A Deposit Taken Is a Receipt',
         'Money held against a booking, a private event or a catering order '
         'reaches the corporation, and that makes the year a reporting year.'),
        ('Gift Cards Sold Before Opening Count',
         'Selling gift cards during a build-out brings money in before any '
         'food goes out, and the year it happened is not nil.'),
        ('Landlords and Lenders Read the Filings',
         'A second location, an equipment lease or a franchise agreement all '
         'begin with somebody asking for the corporation filing history.'),
    ],
    'notnil_text': [
        'The pre-opening year is the one most often missed, because it does '
        'not feel like a year of trading at all. Everybody involved is '
        'thinking about permits, trades and an opening date, and the '
        'corporation is treated as a vehicle for the lease rather than as a '
        'taxpayer with a deadline. The deadline is there regardless, six '
        'months after a year end that nobody marked.',
        'The same gap opens between locations. A restaurant that closes one '
        'address and spends a year finding another has a corporation in '
        'existence throughout, with a year end in the middle of it. Left '
        'unfiled, those years stay open, and they surface at the worst '
        'moment: when a landlord asks for financial statements, when an '
        'equipment lender runs a check, or when the Canada Revenue Agency '
        'issues a demand and assesses the corporation on its own figures.',
    ],
    'sched_h': 'Schedules a Restaurant Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'Leasehold improvements under construction, kitchen equipment on '
         'order or installed, the deposit paid to the landlord, any loan from '
         'the shareholder, and the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any deposit, gift card sale or equipment '
         'disposal entered against the year it actually happened.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and that no audit or review was '
         'performed, which is the usual position before a restaurant opens.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more, which '
         'covers most owner-operator and small partner restaurant '
         'structures.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which is exactly the '
         'build-out year for most new restaurants.'),
        ('Schedule 8', 'Capital cost allowance', 'Usually',
         'Filed where kitchen equipment and leasehold improvements are on the '
         'books, which they generally are well before opening day.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'restaurant corporation whose dining room has not opened or '
                  'has not reopened. ' + REVIEWED,
    'sched_boxes': [
        ('Fit-Out Spending Is Not a Loss to Deduct Here',
         'Leasehold improvements and equipment are capital, so they sit on '
         'the balance sheet rather than running through a nil income '
         'statement. They still have to be reported.'),
        ('A Gift Card Is Money Before Food',
         'A gift card sold is cash received against a future meal. It reaches '
         'the corporation in the year of sale, and that is what makes a '
         'pre-opening year non-nil more often than anything else.'),
        ('The Landlord Deposit Is an Asset',
         'A security deposit paid at lease signing belongs to the corporation '
         'until it is returned or applied, and it is reported at every year '
         'end until then.'),
    ],
    'chk_yes': [
        'No covers were served and no food or drink was sold',
        'No deposit was taken on a booking or an event',
        'No gift card or voucher was sold',
        'No equipment, fixture or licence was sold or transferred',
        'No sublease, insurance payout or rebate reached the corporation',
    ],
    'chk_no': [
        'The dining room served anyone, at any volume',
        'A deposit was taken on a booking, an event or a catering order',
        'Gift cards or vouchers were sold',
        'Equipment, fixtures or a licence were sold or transferred',
        'A sublease, insurance payout or supplier rebate was received',
    ],
    'chk_both': [
        'A year before opening still ends and still owes a return',
        'Leasehold improvements and equipment are reported at each year end',
        'The landlord deposit stays on the balance sheet until it is settled',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so balances carry forward correctly',
    ],
    'why_h': 'Why Restaurant Corporations Use This Before Opening',
    'why': [
        ('For the Year the Room Was Still a Site',
         'Lease signed, trades in, permits pending and nobody served. The '
         'year ends on its own date in the middle of the build.'),
        ('Spending Is Not Earning',
         'A year of fit-out costs with no revenue is still a nil year for '
         'this purpose. The costs sit on the balance sheet where they '
         'belong.'),
        ('One Price for the Gap Between Locations',
         'Two years between addresses cost two times ' +
         FEE.replace(' per tax year', '') + ' and nothing else.'),
        ('Tested Before It Is Charged',
         'Deposits, gift cards and disposals are checked first, because any '
         'one of them makes the year a full return instead.'),
    ],
    'strip': [
        ('No Covers, Still a Year',
         'The year end does not wait for an opening date.'),
        ('A Deposit Changes It',
         'Money held against a booking is money received.'),
        ('Each Year Signed Separately',
         'One T183CORP per tax year, signed on screen.'),
    ],
    'svc_h': 'What a Restaurant Corporation Commonly Needs Alongside',
    'proc_h': 'Filing a Year Before the Doors Opened',
    'proc_lede': 'Four steps. Everything that came in during the build is '
                 'identified before the year is called nil.',
    'proc_note': 'Money received, not money spent, is what ends a quiet '
                 'year:',
    'steps': [
        ('Account for Anything Received',
         'Deposits, gift card sales, event bookings, rebates and any '
         'equipment sold are listed against their year. One of them makes '
         'that year a revenue year.'),
        ('Place the Build on the Balance Sheet',
         'Leasehold improvements, kitchen equipment and the landlord deposit '
         'are recorded as assets, because they are reported at the year end '
         'whether or not the restaurant opened.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which on a first return is often set earlier than the owner '
         'assumes.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With No Covers',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which nothing was served is ' + FEE +
                  ', whatever the fit-out cost. That covers the T2, the GIFI '
                  'schedules, Schedule 50, Schedule 24 on a first return, '
                  'Schedule 8 for the equipment, CPA review and electronic '
                  'filing. A year with a deposit or a gift card sale in it is '
                  'not nil and moves to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Restaurant Corporations Filed Across Canada',
    'cta_h': 'File the Years Before the Doors Opened',
    'faq': [
        ('We incorporated last year but have not opened. Do we file?',
         'Yes. The corporation existed through that year and reached a year '
         'end, so a return is owed. It is also the year Schedule 24 is filed, '
         'because it is the first return after incorporation.'),
        ('We spent a fortune on the build-out. Is that year really nil?',
         'For this purpose, yes. A nil year is a year with no revenue, not a '
         'year with no spending. Leasehold improvements and equipment are '
         'capital and sit on the balance sheet rather than in a nil income '
         'statement.'),
        ('We sold gift cards before opening. Does that break it?',
         'Yes. A gift card sold is money received by the corporation in that '
         'year, so the year is not nil and the return is a full T2 handled at ' +
         OVER + '.'),
        ('A customer paid a deposit for a party we have not held. What then?',
         'That deposit reached the corporation, so the year it was taken is '
         'not a nil year, even though no food has been served against it.'),
        ('How is this different from a restaurant that closed?',
         'Only in where the quiet year sits. A closed restaurant has a year '
         'after service stopped; this is the year before it started, or the '
         'gap between one location and the next. The nil test is identical.'),
        ('Our liquor licence is still active. Does holding it count?',
         'No. Holding a licence is not a receipt. The year stops being nil '
         'only when money reaches the corporation, including money from '
         'transferring that licence to somebody else.'),
        ('We sublet the space for a few months. Is the year nil?',
         'No. Sublease income is income of the corporation, so the year it '
         'was received is a full return rather than a nil one.'),
        ('How many unfiled years can be caught up at once?',
         'All of them, however long the gap ran. Each outstanding year is '
         'its own return with its own signature, prepared in sequence so the '
         'equipment and leasehold figures roll forward from one year end to '
         'the next.'),
        ('What happens if we never file the pre-opening years?',
         'They remain outstanding until they are filed. A demand can be '
         'issued and an estimated assessment raised against the company, and '
         'a landlord or equipment lender assessing a second site reads the '
         'filing history before anything else.'),
        ('The project fell through. What order does closing it take?',
         'The lease is dealt with, equipment is sold or returned, every '
         'outstanding year is filed, and a clearance certificate is requested '
         'last.'),
    ],
}

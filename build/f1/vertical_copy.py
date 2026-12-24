"""Per-vertical copy for Family 1.

Section 6(k) sets a 0.60 similarity ceiling across a family. A name swap alone
is nowhere near it: the Family 3 experiment scored 0.976 when only the city
name changed. So every vertical supplies its own prose rather than its own
noun, exactly as build/f3/city_copy.py does for the cities.

Each entry carries the whole page's writing. The builder holds the structure
and nothing else.
"""

VERTICALS = {

 'numbered-holding-corporations': {
  'name':   'Numbered Holding Corporations',
  'short':  'numbered holding corporation',
  'plural': 'numbered holding corporations',
  'kw':     'nil t2 filing for holding company',
  'title':  'Nil T2 Filing for Holding Companies | Numbered Corporations',
  'desc':   'When a numbered holding corporation files a nil T2 and when its '
            'year is not nil, which schedules it files, and what it costs.',

  # Hero
  'h1':   'Nil T2 Filing for Holding Companies',
  'lede': 'A numbered holding corporation files a T2 for every tax year it '
          'exists, whether or not it did anything. Where the year is '
          'genuinely nil, that return is $300.00 plus HST per tax year.',

  # Section 1, the two-paragraph fact pattern the plan requires at line 1209
  'intro_h': 'Flat-Fee Nil T2 Filing for Numbered Holding Corporations',
  'intro': (
    'Filing for a numbered holding corporation can feel pointless, '
    'especially when the entity has a number instead of a name, holds '
    'something rather than trades, and did nothing at all last year. A '
    'holding or investment corporation is not nil in any year it earns, '
    'so the year is tested first. Where it genuinely earned nothing we '
    'file it at $300.00 plus HST per tax year, for owners who want the '
    'years closed off and the record clean.',
    'Whether the corporation holds shares in your operating company, a '
    'parcel of land, a portfolio, or nothing while you decide what comes '
    'next, we test the year against dividends, interest, rent and '
    'dispositions, prepare the T2 with its GIFI schedules and Schedule '
    '50, and transmit it as a registered EFILE electronic filer. The CRA '
    'confirmation reaches you within 3 business days.'),
  'notnil_h': 'What an Unfiled Year Costs a Numbered Holding Corporation',
  'notnil_boxes': [
    ('The Year Never Closes Itself',
     'Doing nothing does not end a tax year. Only the filed return ends '
     'it.'),
    ('A Demand Can Name Several Years',
     'The Agency can require them in writing, and a holdco with a long '
     'gap is usually asked for all of them at once.'),
    ('The Group Below It Is Affected',
     'A holdco with missing years complicates a sale, a refinancing or a '
     'reorganisation of the companies under it.'),
    ('Unwinding the Structure Waits',
     'No clearance certificate is issued while a year is outstanding, so '
     'the holdco cannot be collapsed.'),
  ],
  'notnil_text': (
    'A numbered holding corporation is the easiest entity in a group to '
    'forget, because nothing visibly happens inside it. It is also the '
    'first one a lender, a buyer or a new accountant pulls the filings '
    'for.',
    'Each quiet year is $300.00 plus HST per tax year, filed oldest first '
    'so the balance sheet carries forward, with one T183CORP signed '
    'online for each of them.'),
  'sched_h': 'Which T2 Schedules a Numbered Holding Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information',
     'Required',
     'A holding corporation holds something, so the balance sheet is never '
     'empty. Shares, a loan to a shareholder or share capital alone makes '
     'Schedule 100 required.'),
    ('Schedule 125', 'Income statement information',
     'Required',
     'Filed with Schedule 100. It reports nil revenue and nil expenses for '
     'the year rather than being left out.'),
    ('Schedule 141', 'Notes checklist',
     'Required',
     'Accompanies Schedules 100 and 125 and records who prepared the '
     'financial information and on what basis.'),
    ('Schedule 50', 'Shareholder information',
     'Required',
     'Every shareholder holding 10% or more of any class is listed. A '
     'single-shareholder numbered corporation still files it.'),
    ('Schedule 24', 'First-time filer information',
     'First return only',
     'Filed on the corporation&rsquo;s first T2 after incorporation, then not '
     'again.'),
    ('Schedule 8', 'Capital cost allowance',
     'Only with depreciable property',
     'A holding corporation that owns no depreciable property does not file '
     'it. One that holds a building does.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, read against the facts of a holding '
                'corporation with no activity in the year. Last reviewed '
                'November 19, 2026.',
  'sched_boxes': [
    ('The GIFI Trio Is Not Optional Here',
     'An operating corporation with truly nothing on its books may omit '
     'Schedules 100, 125 and 141. A holding corporation rarely can.'),
    ('Schedule 50 Lists One Name or Many',
     'The 10% test applies per class of share. A sole shareholder is still a '
     'shareholder and still appears.'),
    ('Schedule 24 Catches the First Year',
     'A corporation catching up several unfiled years files Schedule 24 with '
     'the earliest of them, not with the most recent.'),
  ],

  # Original checklist, the plan's second unique-data option at line 1209.
  'chk_yes': [
    'No dividend was received from any corporation it holds shares in',
    'No interest was posted on any account, deposit or inter-company loan',
    'No rent was collected on property it owns',
    'Nothing was sold, transferred or otherwise disposed of',
    'No expense was claimed, including management or accounting fees',
  ],
  'chk_no': [
    'A dividend arrived, even one reinvested or left on account',
    'A bank or investment account paid interest of any amount',
    'Property it holds produced rent for any part of the year',
    'Shares, land or equipment changed hands, at a gain, a loss or neither',
    'The corporation paid anything it intends to deduct',
  ],
  'chk_both': [
    'The T2 return itself, for every year the corporation exists',
    'A T183CORP signed by an authorised signing officer, one per tax year',
    'Schedule 50 listing every shareholder at 10% or more',
    'The federal or provincial annual return, which is a separate filing',
    'Dissolution, before the obligation to file finally ends',
  ],

  'why_h': 'Why Numbered Holding Corporations Use This Service',
  'why': [
    ('Built for the Quiet Year',
     'The whole service assumes a year with nothing in it. There is no '
     'discovery call and no engagement letter for a return that reports nil.'),
    ('One Price, Every Year',
     'Six unfiled years cost six times $300.00 plus HST and nothing else. No '
     'hourly billing, no schedule surcharge.'),
    ('The Nil Test Happens First',
     'The year is checked against the not-nil list above before anything is '
     'charged. A year with a dividend in it is sent to the right service.'),
    ('Filed, Not Advised',
     'The return is prepared, reviewed by a CPA Ontario member, signed on a '
     'T183CORP and transmitted. That is the whole engagement.'),
  ],
  'strip': [
    ('Each Year Is Its Own Return',
     'A holding corporation with four unfiled years files four T2 returns and '
     'signs four T183CORP forms.'),
    ('Oldest Year First',
     'Returns are filed in order so the balance sheet carries forward '
     'correctly from year to year.'),
    ('Nothing to Print',
     'Every T183CORP is signed electronically through an access-controlled '
     'secure portal.'),
  ],

  'svc_h': 'What a Numbered Holding Corporation Usually Needs Next',
  'proc_h': 'How a Holding Corporation&rsquo;s Nil T2 Gets Filed',
  'proc_lede': 'Four steps, no meeting, and no document to post. The whole '
               'engagement runs from the filing form.',
  'proc_note': 'The sequence is the same whether the corporation has one '
               'unfiled year or eight:',
  'steps': [
    ('Confirm the Year Was Nil',
     'The year is tested against dividends, interest, rent and dispositions '
     'before anything is charged.'),
    ('Match the Year-End to the CRA Record',
     'The fiscal year-end on the return has to match the one the Agency '
     'holds, or the transmission is rejected.'),
    ('Prepare the Return and Its Schedules',
     'The T2 with Schedules 100, 125, 141 and 50, plus Schedule 24 where it '
     'is the first return.'),
    ('Sign and Transmit',
     'You sign one T183CORP for each tax year. The CRA confirmation is '
     'emailed within 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Numbered Holding Corporation',
  'price_eyebrow': 'One Price Per Tax Year',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year. That covers the T2, the '
    'GIFI schedules where they are required, Schedule 50, Schedule 24 on a '
    'first return, the T183CORP package with secure e-signing, CPA review '
    'before transmission, electronic transmission by a registered EFILE '
    'electronic filer, one corrected transmission where the Agency rejects '
    'the first, and the CRA confirmation emailed within 3 business days. '
    'A holding corporation year that is not nil is $350.00 plus HST per year '
    'at gondaliyacpa.ca.'),

  'geo_h': 'Nil T2 Filing for Holding Corporations Across Canada',
  'cta_h': 'File the Quiet Years and Close the Gap',

  'faq': [
   ('Does a numbered holding corporation with no activity still file a T2?',
    'Yes. Paragraph 150(1)(a) makes the return due for every tax year the '
    'corporation exists, and a holding corporation exists until it is '
    'dissolved. Holding nothing, trading nothing and banking nothing changes '
    'what goes in the return, not whether it is due.'),
   ('Is a holding company that receives dividends nil?',
    'No. A dividend received is income to the holding corporation, so the '
    'year is not nil and the return is a full T2 with income to report. That '
    'is handled by Gondaliya CPA Professional Corporation at gondaliyacpa.ca '
    'for $350.00 plus HST per year.'),
   ('My holding corporation only holds shares in my operating company. Is '
    'that year nil?',
    'It can be, where the shares paid nothing. Holding an asset is not income '
    'by itself. The year stops being nil the moment the operating company '
    'pays a dividend, the holding corporation earns interest, or anything is '
    'sold.'),
   ('Which schedules does a nil holding corporation file?',
    'Schedules 100, 125, 141 and 50 in almost every case, plus Schedule 24 on '
    'the first return after incorporation. Schedule 8 is filed only where the '
    'corporation owns depreciable property. The table above sets out each one '
    'and when it applies.'),
   ('Can a holding corporation skip the GIFI schedules?',
    'Rarely. The exemption is for a corporation with genuinely nothing to '
    'report, and a holding corporation has a balance sheet by definition. '
    'Share capital, a shareholder loan or the shares it holds all put figures '
    'on Schedule 100, which makes Schedules 125 and 141 required with it.'),
   ('How many unfiled years can be filed at once?',
    'There is no cap. Each year is a separate T2 at $300.00 plus HST per tax '
    'year with its own T183CORP, and they are filed oldest first so the '
    'balance sheet carries forward correctly.'),
   ('Does a numbered corporation need a name before it can file?',
    'No. The number is the legal name. The return carries the corporation '
    'name exactly as the registry holds it, which for a numbered corporation '
    'is the number followed by the legislation it was incorporated under.'),
   ('What happens to a holding corporation that never filed?',
    'The year stays open indefinitely. The Canada Revenue Agency can issue a '
    'demand to file and then assess the corporation arbitrarily, and an '
    'unfiled year blocks the clearance certificate needed to dissolve. '
    'Filing the outstanding returns is what closes it.'),
   ('Is the T183CORP signed once or once per year?',
    'Once per tax year. Each year is a separate return with its own '
    'transmission, so a corporation filing five unfiled years signs five '
    'T183CORP forms. All of them can be signed electronically in one sitting.'),
   ('What if the holding corporation is being wound up?',
    'The final T2 is due within six months of the date of dissolution, and '
    'every earlier year has to be filed before a clearance certificate will '
    'be issued. Nil years in that run are filed at the same $300.00 plus HST '
    'per tax year.'),
  ],
 },


 'dormant-consulting-corporations': {
  'name':   'Dormant Consulting Corporations',
  'short':  'dormant consulting corporation',
  'plural': 'dormant consulting corporations',
  'kw':     'inactive consulting corporation t2',
  'title':  'Inactive Consulting Corporation T2 | Nil Filing',
  'desc':   'A consulting corporation that stopped taking work still files a '
            'T2 every year. What makes the year nil, which accounts keep '
            'filing, and what it costs.',

  'h1':   'Nil T2 Filing for Dormant Consulting Corporations',
  'lede': 'The contracts stopped, the invoicing stopped, and the corporation '
          'stayed registered. That year is still a filing year, and where it '
          'is genuinely nil the return is $300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Dormant Consulting Corporations',
  'intro': (
    'Filing for a consulting corporation you stopped using can feel like '
    'paperwork for nothing, especially when no invoices went out, the '
    'business number is still open, and the obligation did not stop when '
    'the engagements did. We file nil T2 returns made for quiet years, '
    'for consultants who want the backlog cleared without an engagement '
    'letter or an hourly bill, at $300.00 plus HST per tax year.',
    'Whether you took a salaried job, went on leave, moved abroad, or '
    'stopped looking for the next contract, we check the year '
    'against invoices raised, expenses claimed and retainers held, '
    'prepare the return with its schedules, and have you sign one '
    'T183CORP for each year online. Nothing is printed and nothing is '
    'posted.'),
  'notnil_h': 'What an Unfiled Year Costs a Dormant Consulting Corporation',
  'notnil_boxes': [
    ('The Year Stays Open',
     'Nothing closes an unfiled year except the return. It is still '
     'outstanding years later.'),
    ('A Letter Can Land Instead',
     'The Agency can write and require the return, which turns a quiet '
     'obligation into a dated one.'),
    ('The Figures Can Be Invented',
     'Where no return arrives the Agency can assess on numbers of its '
     'own, and only the real return replaces them.'),
    ('Winding Up Is Blocked',
     'No clearance certificate is issued while a year is missing, so the '
     'corporation cannot be dissolved.'),
  ],
  'notnil_text': (
    'The usual reason a consulting corporation goes unfiled is that '
    'nothing happened in it, which feels like nothing is owed. The return '
    'is owed anyway, and the gap is what a future accountant, buyer or '
    'registrar sees first.',
    'Catching up is ordinary work here rather than an exception. Each '
    'quiet year is $300.00 plus HST per tax year, filed oldest first, '
    'with one T183CORP signed online for each of them.'),
  'sched_h': 'Which T2 Schedules a Dormant Consulting Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Usually required',
     'A consulting corporation that still holds a bank balance, a shareholder '
     'loan or issued share capital has a balance sheet to report.'),
    ('Schedule 125', 'Income statement information', 'Usually required',
     'Filed alongside Schedule 100, reporting nil revenue and nil expenses '
     'for the year.'),
    ('Schedule 141', 'Notes checklist', 'Usually required',
     'Records who prepared the financial information and on what basis. It '
     'accompanies Schedules 100 and 125.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Most consulting corporations have one or two shareholders. Each holding '
     '10% or more of any class is listed by name.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Filed with the first T2 after incorporation. A consultant catching up '
     'several years files it with the earliest one.'),
    ('Schedule 8', 'Capital cost allowance', 'Only with depreciable property',
     'A laptop or office furniture still on the books is depreciable '
     'property. Claiming no capital cost allowance in a nil year is normal.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, applied to a consulting corporation '
                'with no billings in the year. Last reviewed November 19, '
                '2026.',
  'sched_boxes': [
    ('The Empty-Books Exemption Is Narrow',
     'Schedules 100, 125 and 141 can be omitted only where there is literally '
     'nothing to report. A bank balance alone rules that out.'),
    ('One Shareholder Still Means Schedule 50',
     'A single-director, single-shareholder consulting corporation files it '
     'with one name on it.'),
    ('Capital Cost Allowance Is Optional',
     'Claiming none in a dormant year keeps the undepreciated balance intact '
     'for a year when the corporation earns again.'),
  ],
  'chk_yes': [
    'No work was invoiced and no fee was earned in the tax year',
    'No subscription, phone, insurance or accounting fee was charged to the corporation',
    'No salary, dividend or management fee was paid out',
    'No equipment was bought, sold or written down',
    'The bank account sat still, or was closed before the year began',
  ],
  'chk_no': [
    'An invoice was raised, even one that went unpaid',
    'A recurring subscription or phone line kept billing the corporation',
    'The corporation paid the owner anything at all',
    'A client retainer was taken in or released',
    'Interest was credited on a business account',
  ],
  'chk_both': [
    'The T2 return, every year until the corporation is dissolved',
    'A T183CORP signed by an authorised signing officer, one per tax year',
    'Any open GST/HST account, which files on its own schedule',
    'Any open payroll account, which files even at nil',
    'The provincial or federal annual return, a separate filing entirely',
  ],

  'why_h': 'Why Dormant Consulting Corporations Use This Service',
  'why': [
    ('No Engagement Overhead',
     'There is no discovery call, no proposal and no engagement letter for a '
     'return that reports nothing.'),
    ('Catch-Up Is the Normal Case',
     'Consultants usually arrive with three or four years outstanding. Each '
     'is $300.00 plus HST per tax year, filed oldest first.'),
    ('The Expense Check Happens First',
     'The year is tested against subscriptions and fees before anything is '
     'charged, because that is what usually breaks a nil year.'),
    ('Filed by a CPA, Not Software',
     'A CPA Ontario member reviews the return before it is transmitted '
     'electronically.'),
  ],
  'strip': [
    ('Each Year Files Separately',
     'Four quiet years means four T2 returns and four T183CORP signatures.'),
    ('Filed Oldest First',
     'Returns go in order so balances and any loss carry forward correctly.'),
    ('No Paper Anywhere',
     'The T183CORP is signed electronically through a secure portal.'),
  ],

  'svc_h': 'What a Dormant Consulting Corporation Usually Needs Next',
  'proc_h': 'How a Dormant Consulting Corporation Files',
  'proc_lede': 'Four steps, no meeting, and no paperwork to post. Everything '
               'runs from the filing form.',
  'proc_note': 'The same sequence whether one year is outstanding or six:',
  'steps': [
    ('Test the Year Against Expenses',
     'Subscriptions, phone, insurance and accounting fees are checked before '
     'the year is treated as nil.'),
    ('Confirm the Year-End on Record',
     'The fiscal year-end has to match the one the Canada Revenue Agency '
     'holds or the transmission is rejected.'),
    ('Prepare the Return',
     'The T2 with its schedules, and Schedule 24 where it is the first return '
     'after incorporation.'),
    ('Sign and Transmit',
     'One T183CORP per tax year, signed electronically. The CRA confirmation '
     'is emailed within 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Dormant Consulting Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year. That covers the T2, the '
    'GIFI schedules where they are required, Schedule 50, Schedule 24 on a '
    'first return, the T183CORP package with secure e-signing, CPA review '
    'before transmission, electronic transmission by a registered EFILE '
    'electronic filer, one corrected transmission where the Agency rejects '
    'the first, and the CRA confirmation emailed within 3 business days. A '
    'consulting year with billings or expenses in it is $350.00 plus HST per '
    'year at gondaliyacpa.ca.'),

  'geo_h': 'Nil T2 Filing for Consulting Corporations Across Canada',
  'cta_h': 'Bring the Quiet Years Current',

  'faq': [
   ('I stopped consulting two years ago. Do I still have to file?',
    'Yes. The obligation runs until the corporation is dissolved, not until '
    'the work stops. Both years are due, each as a separate T2, and each is '
    '$300.00 plus HST per tax year.'),
   ('I had no income but I paid for software. Is that year nil?',
    'No. A claimed expense makes the year active, with a loss to report '
    'rather than nil amounts. It is worth filing properly, because a '
    'non-capital loss carries forward against future consulting income.'),
   ('Should I dissolve the corporation instead?',
    'That is often the right answer, but dissolution does not skip the '
    'filings. Every outstanding year has to be filed before a clearance '
    'certificate is issued, and a final T2 is due within six months of '
    'dissolution.'),
   ('What about my GST/HST number?',
    'It files on its own schedule, separately from the T2, and keeps filing '
    'at nil until the account is closed on Form RC145. An open GST/HST '
    'account with no returns filed draws its own follow-up.'),
   ('I had a payroll account for myself. Does that matter?',
    'It matters for payroll, not for the T2. A payroll account stays open '
    'until it is closed and expects filings even where no wages were paid. '
    'The nil T2 does not close it.'),
   ('Can I file four years at once?',
    'Yes, and most consultants do. They are filed oldest first so balances '
    'carry forward correctly, with a separate T183CORP for each year.'),
   ('My laptop is still on the books. Does that stop the year being nil?',
    'No, as long as nothing was bought, sold or written down. Owning an asset '
    'is not activity. Claiming capital cost allowance on it would be, so none '
    'is claimed in a nil year.'),
   ('I invoiced in December and got paid in February. Which year is it?',
    'The year it was earned, which for most consulting corporations is the '
    'year the work was done and invoiced. That year is not nil, and the one '
    'the money landed in may well be.'),
   ('Does the CRA treat a dormant corporation differently?',
    'Only in what the return contains. The deadline, the schedules and the '
    'electronic filing requirement are the same as for any other corporation.'),
   ('What happens if I keep ignoring it?',
    'The years stay open indefinitely. The Canada Revenue Agency can issue a '
    'demand to file and then assess the corporation arbitrarily on figures of '
    'its own, which then has to be undone with the real return.'),
  ],
 },


 'shelf-corporations': {
  'name':   'Shelf Corporations',
  'short':  'shelf corporation',
  'plural': 'shelf corporations',
  'kw':     'shelf corporation tax return canada',
  'title':  'Shelf Corporation Tax Return Canada | Nil T2 Filing',
  'desc':   'A shelf corporation that has never traded still owes a T2 for '
            'every year since incorporation. What it files, and what the '
            'catch-up costs.',

  'h1':   'Nil T2 Filing for Shelf Corporations',
  'lede': 'A corporation that was incorporated and then left on the shelf '
          'owes a return for every year since. Each of those years is '
          '$300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Shelf Corporations',
  'intro': (
    'A corporation that has never traded still owes returns, especially '
    'one incorporated years ago with no first transaction to point at. '
    'The obligation starts at incorporation rather than at first revenue, '
    'so a company registered in 2019 and never used owes seven returns. '
    'We file the whole run at $300.00 plus HST per tax year, with no '
    'surcharge for how far back it goes.',
    'Whether the articles were filed to reserve a name, to hold an '
    'incorporation date ready for a bank or a tender, to carry a plan '
    'that changed, or because the company was bought ready-made, we file '
    'oldest first, attach Schedule 24 to the earliest return, and sign '
    'one T183CORP per year. You get the CRA confirmation for each.'),
  'notnil_h': 'What the Unfiled Years Cost a Shelf Corporation',
  'notnil_boxes': [
    ('The Years Do Not Age Out',
     'An unfiled year stays outstanding indefinitely. A 2019 '
     'incorporation still owes its 2019 return today.'),
    ('A Demand to File Can Arrive',
     'The Canada Revenue Agency can require the return in writing, with a '
     'deadline of its own attached.'),
    ('Banks and Tenders Ask',
     'An incorporation date is only worth holding with the filing history '
     'behind it, and that is what gets requested.'),
    ('Nothing Can Be Done With It',
     'Selling the shell, using it for a tender and dissolving it all wait '
     'on the outstanding returns.'),
  ],
  'notnil_text': (
    'A shelf corporation is the easiest kind of filing to postpone, '
    'because nothing is happening and nothing is owed in cash. What '
    'accumulates instead is the count of years, and that count only '
    'grows.',
    'Clearing it is the whole point of this service. The run is filed '
    'oldest first at $300.00 plus HST per tax year, Schedule 24 goes with '
    'the earliest return, and the corporation comes out of it with an '
    'unbroken record ready for whatever it was incorporated for.'),
  'sched_h': 'Which T2 Schedules a Shelf Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Depends on share capital',
     'A corporation with issued shares has share capital to report even where '
     'nothing was paid for them. A nominal balance still puts figures on the '
     'schedule.'),
    ('Schedule 125', 'Income statement information', 'With Schedule 100',
     'Reports nil revenue and nil expenses. Filed whenever Schedule 100 is.'),
    ('Schedule 141', 'Notes checklist', 'With Schedule 100',
     'Accompanies the other two and records who prepared the figures.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'The subscriber who took the first share is a shareholder from day one '
     'and is listed, even on a corporation that never traded.'),
    ('Schedule 24', 'First-time filer information', 'Required, once',
     'This is the schedule that matters most for a shelf corporation. It goes '
     'with the earliest outstanding year, not the most recent.'),
    ('Schedule 8', 'Capital cost allowance', 'Almost never',
     'A corporation that never started owns no depreciable property, so '
     'Schedule 8 does not arise.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, applied to a corporation with no '
                'transactions since incorporation. Last reviewed November 19, '
                '2026.',
  'sched_boxes': [
    ('Schedule 24 Goes on the Oldest Year',
     'Filing the recent years first and the oldest last puts Schedule 24 in '
     'the wrong return. Order matters here more than anywhere.'),
    ('Share Capital Is Still a Balance',
     'One share issued for one dollar is a balance sheet. That is usually '
     'what makes the GIFI schedules required.'),
    ('The Count Starts at Incorporation',
     'Not at first revenue, and not at the date the owner meant to start. '
     'The registry date sets the first tax year.'),
  ],
  'chk_yes': [
    'No invoice has ever been raised in the corporation name',
    'No bank account was opened, or one was opened and never used',
    'No asset was transferred into the corporation',
    'Incorporation costs were paid personally and never claimed',
    'No director or shareholder was paid anything',
  ],
  'chk_no': [
    'A business account paid interest, however little',
    'A first invoice was issued, even if it was never paid',
    'Registration or legal costs were claimed by the corporation',
    'Property was rolled in, on a section 85 transfer or otherwise',
    'A government rebate or credit was received',
  ],
  'chk_both': [
    'A T2 for every year since the incorporation date',
    'Schedule 24 with the earliest outstanding return',
    'Schedule 50 naming the subscriber who holds the shares',
    'The annual return to the registry, which is not the T2',
    'Dissolution, if the corporation is never going to be used',
  ],

  'why_h': 'Why Shelf Corporations Use This Service',
  'why': [
    ('Built for Long Catch-Ups',
     'Six or eight outstanding years is the normal case here, not the '
     'exception, and the price is the same for each one.'),
    ('Nothing to Reconstruct',
     'A corporation that never traded has no books to rebuild, so the '
     'catch-up is paperwork rather than forensics.'),
    ('Schedule 24 in the Right Year',
     'The first return is identified from the registry date, so the '
     'first-time filer schedule lands where it belongs.'),
    ('Dissolution-Ready at the End',
     'Once the years are filed the corporation can be dissolved without an '
     'unfiled year blocking the clearance certificate.'),
  ],
  'strip': [
    ('Count From the Registry Date',
     'The first tax year starts at incorporation, whatever the owner '
     'intended.'),
    ('Oldest Year First, Always',
     'Schedule 24 belongs with the earliest return, so the order is not '
     'optional.'),
    ('One Signature Per Year',
     'Eight outstanding years means eight T183CORP forms, all signable in '
     'one sitting.'),
  ],

  'svc_h': 'What a Shelf Corporation Usually Needs Next',
  'proc_h': 'How a Shelf Corporation Catches Up',
  'proc_lede': 'Four steps from the filing form, however many years are '
               'outstanding.',
  'proc_note': 'A shelf corporation almost always runs the full sequence:',
  'steps': [
    ('Fix the Incorporation Date',
     'The registry date sets the first tax year and therefore how many '
     'returns are owed.'),
    ('Confirm the Year-End',
     'The fiscal year-end the Canada Revenue Agency holds has to match the '
     'return, or the transmission is rejected.'),
    ('Prepare Every Year in Order',
     'Oldest first, with Schedule 24 on the earliest and the GIFI schedules '
     'where share capital requires them.'),
    ('Sign and Transmit Each One',
     'One T183CORP per tax year. Each CRA confirmation is emailed within 3 '
     'business days.'),
  ],

  'price_h': 'What Catching Up a Shelf Corporation Costs',
  'price_eyebrow': 'Per Tax Year, However Many',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year, so six outstanding '
    'years is six times that and nothing else. The fee covers the T2, the '
    'GIFI schedules where required, Schedule 50, Schedule 24 on the first '
    'return, the T183CORP package with secure e-signing, CPA review before '
    'transmission, electronic transmission by a registered EFILE electronic '
    'filer, one corrected transmission where the Agency rejects the first, '
    'and the CRA confirmation emailed within 3 business days. A year in '
    'which the corporation started trading is $350.00 plus HST per year at '
    'gondaliyacpa.ca.'),

  'geo_h': 'Shelf Corporation Filing Across Canada',
  'cta_h': 'File Every Year Since Incorporation',

  'faq': [
   ('My corporation has never done anything. Do I owe returns?',
    'Yes, one for every tax year since the incorporation date. The obligation '
    'starts when the corporation comes into existence, not when it first '
    'earns anything.'),
   ('How many years back do I have to go?',
    'All of them. An unfiled year does not expire, so a corporation '
    'incorporated in 2019 and never used owes every year from its first tax '
    'year to the most recent one.'),
   ('What is Schedule 24 and why does it matter here?',
    'It is the first-time filer schedule, and it goes with the first T2 after '
    'incorporation. For a shelf corporation that is the oldest outstanding '
    'year, which is why the returns are filed in order rather than newest '
    'first.'),
   ('I never opened a bank account. Does that simplify it?',
    'It helps. With no account there is no interest and no movement, which is '
    'the cleanest nil year there is. Share capital on the books may still put '
    'figures on the GIFI schedules.'),
   ('Who paid the incorporation fee changes things?',
    'It can. Where the corporation claimed the registration and legal costs, '
    'that year has expenses and is not nil. Where the owner paid personally '
    'and never charged them through, the year stays nil.'),
   ('Can I dissolve it and forget the returns?',
    'No. A clearance certificate will not be issued while a year is unfiled, '
    'and dissolution adds a final T2 due within six months. Filing first is '
    'what makes dissolution possible.'),
   ('Does an unused corporation still need an annual return?',
    'Yes, and it is a different filing from the T2. The federal annual return '
    'and the provincial equivalents are registry filings and are not included '
    'in this fee.'),
   ('What if I want to start using the corporation now?',
    'Then the shelf years are filed as nil and the year trading begins is an '
    'ordinary T2. Bringing the back years current first is what keeps the '
    'account clean.'),
   ('Will the CRA have assessed it already?',
    'It may have. A demand to file followed by an arbitrary assessment is '
    'common on long-unfiled corporations, and the real return is what '
    'replaces the figures the Agency invented.'),
   ('Is a numbered corporation the same thing?',
    'Often, since many shelf corporations are never named. The number is the '
    'legal name and the return carries it exactly as the registry holds it.'),
  ],
 },


 'inactive-trucking-corporations': {
  'name':   'Inactive Trucking Corporations',
  'short':  'inactive trucking corporation',
  'plural': 'inactive trucking corporations',
  'kw':     'inactive trucking corporation t2 filing',
  'title':  'Inactive Trucking Corporation T2 Filing | Nil Returns',
  'desc':   'An owner-operator corporation that parked the truck still files '
            'a T2. Why selling the truck ends the nil year, and what the '
            'filing costs.',

  'h1':   'Nil T2 Filing for Inactive Trucking Corporations',
  'lede': 'The truck is parked, the authority is dormant and the corporation '
          'is still registered. A year with no loads and no disposals is nil, '
          'at $300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Inactive Trucking Corporations',
  'intro': (
    'Keeping an owner-operator corporation filed while you are off the '
    'road can feel like money for nothing, especially with a business '
    'number still open, often a fuel tax account beside it, and a truck '
    'that may or may not still be in the yard. We file nil T2 returns for '
    'exactly those years at $300.00 plus HST per tax year, so the entity '
    'stays clean for whenever you go back.',
    'Whether you are off with a back injury, held up by a licence issue, '
    'driving for a carrier on payroll, or waiting out a market that '
    'turned, we test the year against loads hauled, equipment sold and '
    'plate, insurance or storage costs, then prepare and transmit the '
    'return. Any year with a disposal in it is sent to the right service '
    'instead.'),
  'notnil_h': 'What an Unfiled Year Costs an Owner-Operator Corporation',
  'notnil_boxes': [
    ('The Year Does Not Close Itself',
     'Parking the truck does not end the tax year. Only the filed return '
     'does.'),
    ('The Agency Can Ask In Writing',
     'A written requirement to file turns an open year into one with a '
     'date attached to it.'),
    ('The Truck Sale Gets Messy',
     'Capital cost allowance that never carried forward is harder to '
     'compute on the day the rig finally goes.'),
    ('Going Back to Hauling Gets Harder',
     'Carriers and brokers want a corporation in good standing before '
     'they put you back on the board.'),
  ],
  'notnil_text': (
    'Most owner-operators mean to go back to it, and the corporation is '
    'kept for exactly that reason. A filing gap is the thing that makes '
    'going back awkward later.',
    'Each year off the road is $300.00 plus HST per tax year. Filing them '
    'in order keeps the capital cost allowance on the truck carrying '
    'forward, which is what matters on the day it is finally sold.'),
  'sched_h': 'Which T2 Schedules an Inactive Trucking Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'A truck on the books is an asset, and any loan against it is a '
     'liability. There is always a balance sheet to report.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Reports nil revenue and nil expenses for a year with no hauling and '
     'nothing claimed.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Accompanies Schedules 100 and 125 and records who prepared the '
     'financial information.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Owner-operator corporations are usually held by one person, sometimes '
     'with a spouse. Anyone at 10% or more is listed.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Filed with the first T2 after incorporation and not again.'),
    ('Schedule 8', 'Capital cost allowance', 'Required while the truck is owned',
     'This is the schedule that matters here. It carries the undepreciated '
     'balance forward year to year, which is what the eventual sale is '
     'measured against.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, applied to an owner-operator '
                'corporation holding depreciable property and hauling '
                'nothing. Last reviewed November 19, 2026.',
  'sched_boxes': [
    ('Schedule 8 Runs Even at Nil',
     'The undepreciated balance has to keep moving forward correctly, or the '
     'gain or loss on the eventual sale is wrong.'),
    ('Claiming No Capital Cost Allowance Is Deliberate',
     'A dormant year usually claims none, which keeps the balance intact for '
     'the year the truck is sold or the hauling resumes.'),
    ('Fuel Tax Accounts Are Separate',
     'An IFTA or provincial fuel tax account files on its own schedule and is '
     'not closed by the T2.'),
  ],
  'chk_yes': [
    'No load was hauled and no settlement was received in the tax year',
    'The truck and any trailer stayed on the books, unsold',
    'No plates, insurance, storage or repair cost was claimed',
    'No capital cost allowance was claimed for the year',
    'No driver or owner was paid out of the corporation',
  ],
  'chk_no': [
    'The tractor, a trailer or any equipment was sold or traded',
    'Any carrier settlement arrived, even for a part year',
    'Insurance, storage or plate costs were charged to the corporation',
    'A fuel tax refund or insurance rebate was received',
    'The corporation paid a wage, a dividend or a draw',
  ],
  'chk_both': [
    'The T2 return, for every year until dissolution',
    'A T183CORP signed by an authorised signing officer, per tax year',
    'Schedule 8, carrying the undepreciated balance on the truck forward',
    'Any open fuel tax or GST/HST account, on its own schedule',
    'The provincial or federal annual return, a separate registry filing',
  ],

  'why_h': 'Why Inactive Trucking Corporations Use This Service',
  'why': [
    ('The Disposal Test Comes First',
     'The year is checked for a sale or trade before anything is charged, '
     'because that is what usually takes a trucking year out of nil.'),
    ('Schedule 8 Kept Straight',
     'The undepreciated balance carries forward correctly, so the figures are '
     'right when the truck is eventually sold.'),
    ('One Price While the Truck Sits',
     'Every year the equipment sits unused is $300.00 plus HST per tax '
     'year, with no hourly billing.'),
    ('Reviewed by a CPA',
     'A CPA Ontario member reviews the return before it is transmitted '
     'electronically.'),
  ],
  'strip': [
    ('A Parked Truck Is Not a Disposal',
     'Owning equipment is not activity. Selling it is.'),
    ('Years Go in Order',
     'Oldest first, so the undepreciated balance carries forward correctly.'),
    ('Signed Online',
     'One T183CORP per tax year, signed through a secure portal.'),
  ],

  'svc_h': 'What an Inactive Trucking Corporation Usually Needs Next',
  'proc_h': 'How an Inactive Trucking Corporation Files',
  'proc_lede': 'Four steps from the filing form, with the disposal check '
               'first.',
  'proc_note': 'The sequence holds whether one year is open or five:',
  'steps': [
    ('Check for a Disposal',
     'A truck, trailer or piece of equipment sold in the year takes it out of '
     'nil and into an ordinary return.'),
    ('Match the Year-End to the CRA Record',
     'A year-end that differs from the one the Agency holds rejects the '
     'transmission.'),
    ('Prepare the Return and Schedule 8',
     'The T2 with its schedules, carrying the undepreciated capital cost '
     'forward unchanged where no allowance is claimed.'),
    ('Sign and Transmit',
     'One T183CORP per tax year. The CRA confirmation is emailed within 3 '
     'business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for an Inactive Trucking Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year. The fee covers the T2, '
    'the GIFI schedules, Schedule 50, Schedule 8 carrying the undepreciated '
    'balance forward, Schedule 24 on a first return, the T183CORP package '
    'with secure e-signing, CPA review before transmission, electronic '
    'transmission by a registered EFILE electronic filer, one corrected '
    'transmission where the Agency rejects the first, and the CRA '
    'confirmation emailed within 3 business days. The year the truck is sold '
    'is $350.00 plus HST per year at gondaliyacpa.ca.'),

  'geo_h': 'Trucking Corporation Filing Across Canada',
  'cta_h': 'File the Years the Truck Sat Still',

  'faq': [
   ('My truck has been parked for two years. Are those years nil?',
    'They can be. A parked truck is not a transaction. What breaks the nil '
    'year is a sale, a load hauled, or a cost like insurance or storage '
    'claimed through the corporation.'),
   ('I sold the truck last year. Is that year nil?',
    'No. A disposal is measured against the undepreciated capital cost and '
    'produces recapture or a terminal loss, both of which have to be '
    'reported. That year is an ordinary T2.'),
   ('Do I claim capital cost allowance in a dormant year?',
    'Usually not. Claiming none keeps the undepreciated balance intact, which '
    'matters when the truck is eventually sold or the hauling starts again.'),
   ('What happens to my IFTA or fuel tax account?',
    'It is separate from the T2 and files on its own schedule. A nil T2 does '
    'not close it, and leaving it open with no filings draws its own '
    'follow-up.'),
   ('I kept the insurance running. Does that matter?',
    'If the corporation paid it and claimed it, yes, and the year is a loss '
    'year rather than nil. If the premium was paid personally and never '
    'charged through, the year can still be nil.'),
   ('Can I file three parked years at once?',
    'Yes. Three parked years mean three returns and three T183CORP forms, '
    'prepared in date order, because the undepreciated cost of the truck at '
    'one year end is the starting point for the next.'),
   ('I drove for a carrier as an employee instead. Does the corporation care?',
    'No. Personal employment income is yours, not the corporation’s. The '
    'corporation files its own nil return for the years it did nothing.'),
   ('The truck is financed and I still make payments. Is the year nil?',
    'The loan balance sits on the balance sheet, which is reported. Principal '
    'payments are not an expense. Interest claimed through the corporation '
    'would make the year active.'),
   ('What if the CRA already assessed me?',
    'An arbitrary assessment after a demand to file is common. The real '
    'return is what replaces it, and the outstanding years still have to be '
    'filed to clear the account.'),
   ('I want to close the corporation. What comes first?',
    'Every outstanding year, then the final T2 within six months of '
    'dissolution. An unfiled year blocks the clearance certificate that '
    'dissolution needs.'),
  ],
 },


 'closed-restaurant-corporations': {
  'name':   'Closed Restaurant Corporations',
  'short':  'closed restaurant corporation',
  'plural': 'closed restaurant corporations',
  'kw':     'closed restaurant corporation tax return',
  'title':  'Closed Restaurant Corporation Tax Return | Nil T2',
  'desc':   'The restaurant shut but the corporation did not. Which years are '
            'nil, which are not, and how the filings clear the way to '
            'dissolve.',

  'h1':   'Nil T2 Filing for Closed Restaurant Corporations',
  'lede': 'Closing the doors does not close the corporation. The years after '
          'the last service still need returns, and a year with nothing left '
          'moving is $300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Closed Restaurant Corporations',
  'intro': (
    'Closing a restaurant rarely ends tidily. The lease is assigned or '
    'run out, the equipment goes to an auctioneer or sits in a unit '
    'nobody has emptied, and the corporation stays on the registry '
    'collecting filing years nobody is watching. We file those years at '
    '$300.00 plus HST per tax year so the entity can finally be wound up.',
    'Whether the space was handed back, sold to the next tenant, closed '
    'after a partnership split, or shut when the lease ran out, we '
    'separate the closing year from the quiet ones, prepare the nil years '
    'with Schedules 100, 125, 141 and 50, and sign a T183CORP for each. '
    'Dissolution needs every one of them filed first.'),
  'notnil_h': 'What an Unfiled Year Costs a Closed Restaurant Corporation',
  'notnil_boxes': [
    ('The Year Stays Outstanding',
     'Closing the doors does not close the tax year. The return is still '
     'owed for it.'),
    ('A Written Requirement Can Follow',
     'The Agency can demand the return, and a demand carries a date the '
     'quiet years never had.'),
    ('The Clearance Certificate Is Blocked',
     'None is issued while a year is missing, so the corporation cannot '
     'be dissolved.'),
    ('The Registry Keeps the Entity',
     'It stays listed, with its filings outstanding, until the returns '
     'are in and it is formally wound up.'),
  ],
  'notnil_text': (
    'A closed restaurant is usually meant to be finished with, and '
    'dissolution is what finishes it. Every outstanding year sits between '
    'the owner and that.',
    'The quiet years after the closure are $300.00 plus HST per tax year. '
    'Filed oldest first, with the closing year sent to the right service, '
    'they clear the way for a clearance certificate and a wind-up.'),
  'sched_h': 'Which T2 Schedules a Closed Restaurant Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'A closed restaurant usually still has something on the books: a '
     'shareholder loan, an unpaid supplier, or share capital.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Reports nil revenue and nil expenses for a year after everything has '
     'been wound down.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Accompanies Schedules 100 and 125 and records who prepared the '
     'figures.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Restaurant corporations often have two or three shareholders. Each at '
     '10% or more is listed, including silent partners.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Filed with the first T2 after incorporation, which for most closed '
     'restaurants is years in the past.'),
    ('Schedule 8', 'Capital cost allowance', 'Until the equipment is gone',
     'Kitchen equipment and leaseholds are depreciable property. Once '
     'everything is disposed of there is nothing left to carry.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, applied to a corporation whose '
                'restaurant has closed and whose assets have been disposed '
                'of. Last reviewed November 19, 2026.',
  'sched_boxes': [
    ('A Terminal Loss Is Worth Claiming',
     'Kitchen equipment usually sells below its depreciated value. That '
     'difference is a deduction in the closing year.'),
    ('Shareholder Loans Outlive the Restaurant',
     'A loan owed to or from an owner stays on the balance sheet until it is '
     'repaid or written off.'),
    ('GST/HST and Payroll Close Separately',
     'Both accounts stay open until they are closed on their own forms. The '
     'T2 does not touch either.'),
  ],
  'chk_yes': [
    'No sales were made and no service was run in the tax year',
    'No equipment, fixtures or leaseholds were sold or transferred',
    'No lease deposit, licence refund or rebate was received',
    'No supplier, staff or rent cost was claimed by the corporation',
    'No shareholder loan was repaid or written off in the year',
  ],
  'chk_no': [
    'Kitchen equipment or fixtures were auctioned, sold or handed over',
    'The lease was assigned, surrendered or settled with the landlord',
    'A liquor, food premises or municipal licence fee was refunded',
    'Outstanding gift cards were redeemed or written off',
    'Any staff payment or final payroll ran in the year',
  ],
  'chk_both': [
    'A T2 for every year until the corporation is dissolved',
    'A T183CORP signed by an authorised signing officer, per tax year',
    'The GST/HST account, closed on Form RC145 rather than abandoned',
    'The payroll account, which expects filings until it is closed',
    'The clearance certificate, which no unfiled year will allow',
  ],

  'why_h': 'Why Closed Restaurant Corporations Use This Service',
  'why': [
    ('Aimed at the Years After Closing',
     'The quiet years between the last service and dissolution are exactly '
     'what this service is for.'),
    ('Dissolution Is the Point',
     'Filing the outstanding years is what clears the way for a clearance '
     'certificate and a wind-up.'),
    ('One Price Per Year',
     'Three years sitting empty is three times $300.00 plus HST per tax '
     'year, with no hourly billing.'),
    ('The Closing Year Goes Elsewhere',
     'A year with an equipment sale in it is sent to the right service '
     'rather than filed as nil.'),
  ],
  'strip': [
    ('Closed Is Not Dissolved',
     'The obligation runs until the registry says the corporation is gone.'),
    ('Oldest Year First',
     'Returns are filed in order so balances carry forward correctly.'),
    ('Nothing to Post',
     'Each T183CORP is signed electronically through a secure portal.'),
  ],

  'svc_h': 'What a Closed Restaurant Corporation Usually Needs Next',
  'proc_h': 'How a Closed Restaurant Corporation Files',
  'proc_lede': 'Four steps from the filing form, with the closing year '
               'identified first.',
  'proc_note': 'Most closed restaurants run this in one sitting:',
  'steps': [
    ('Separate the Closing Year',
     'The year the equipment went and the lease ended is an ordinary return, '
     'not a nil one.'),
    ('Confirm the Year-End',
     'The fiscal year-end on record with the Canada Revenue Agency has to '
     'match, or the transmission is rejected.'),
    ('Prepare the Quiet Years',
     'The T2 with its schedules for each year after the unit was emptied.'),
    ('Sign and Transmit',
     'One T183CORP per tax year, signed online. The CRA confirmation is '
     'emailed within 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Closed Restaurant Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year. The fee covers the T2, '
    'the GIFI schedules where required, Schedule 50, Schedule 24 on a first '
    'return, the T183CORP package with secure e-signing, CPA review before '
    'transmission, electronic transmission by a registered EFILE electronic '
    'filer, one corrected transmission where the Agency rejects the first, '
    'and the CRA confirmation emailed within 3 business days. The closing '
    'year, with its equipment sale and lease settlement, is $350.00 plus HST '
    'per year at gondaliyacpa.ca.'),

  'geo_h': 'Closed Restaurant Filing Across Canada',
  'cta_h': 'Clear the Years and Close the Corporation',

  'faq': [
   ('The restaurant closed three years ago. What do I owe?',
    'A T2 for each of those three years and for every year since, until the '
    'corporation is dissolved. The closing year itself is usually an ordinary '
    'return rather than a nil one.'),
   ('We sold the kitchen equipment at auction. Is that year nil?',
    'No. A disposal produces a gain or, far more often with restaurant '
    'equipment, a terminal loss. That is a deduction worth claiming, and it '
    'makes the year an ordinary T2.'),
   ('Can I dissolve without filing the back years?',
    'No. A clearance certificate will not be issued while a year is '
    'outstanding, and dissolution adds a final T2 due within six months of '
    'the dissolution date.'),
   ('What happens to the GST/HST number?',
    'It stays open and expects returns until it is closed on Form RC145. '
    'Closing the restaurant does not close the account, and the T2 does not '
    'either.'),
   ('We still have a payroll account. Does it matter?',
    'Yes, separately. A payroll account expects filings until it is closed, '
    'even where no wages were paid after the closure.'),
   ('There is still a shareholder loan on the books. Is the year nil?',
    'It can be, as long as nothing was repaid or written off during the year. '
    'The balance is reported on Schedule 100, and a balance sitting still is '
    'not activity.'),
   ('The landlord returned our deposit. Which year does that hit?',
    'The year it was received. A returned deposit is money moving through the '
    'corporation, so that year is not nil.'),
   ('What about gift cards people never used?',
    'The outstanding balance is a liability. Writing it off or honouring it '
    'changes the books and takes that year out of nil.'),
   ('Can several partners sign, or only one?',
    'One authorised signing officer signs the T183CORP for each tax year. '
    'Every shareholder at 10% or more is still listed on Schedule 50.'),
   ('The CRA sent a demand to file. What now?',
    'File the outstanding years. A demand is usually followed by an arbitrary '
    'assessment on figures the Agency invents, and the real returns are what '
    'replace them.'),
  ],
 },



'medicine-professional-corporations': {
  'name':   'Medicine Professional Corporations',
  'short':  'medicine professional corporation',
  'plural': 'medicine professional corporations',
  'kw':     'nil t2 for medicine professional corporation',
  'title':  'Medicine Professional Corporation Nil T2 | Inactive Years',
  'desc':   'A physician professional corporation files for every year it '
            'exists. When a year with no billings is nil, and when a portfolio '
            'inside it is not.',

  'h1':   'Nil T2 Filing for Medicine Professional Corporations',
  'lede': 'A year with nothing billed through the corporation is still a tax '
          'year. Where nothing was earned and nothing was held, the return is '
          '$300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Medicine Professional Corporations',
  'intro': (
    'A professional corporation you are not billing through still files, '
    'especially while the certificate of authorization is held, the '
    'fiscal year end keeps running, and the entity stays on the college '
    'register. We file those years at $300.00 plus HST per tax year, for '
    'physicians who want the corporation current without a full '
    'engagement.',
    'Whether you are on parental leave, away on a fellowship, moved to a '
    'salaried hospital appointment, or winding a locum practice down, we '
    'measure the year against billings and any investment income inside '
    'the corporation, prepare the return with Schedule 50 naming every '
    'shareholder at 10% or more, and transmit it electronically. A year '
    'the portfolio paid in goes to the full service.'),
  'notnil_h': 'What an Unfiled Year Costs a Medicine Professional Corporation',
  'notnil_boxes': [
    ('The Year Remains Due',
     'Not billing through the corporation does not end its tax year. Only '
     'the return does.'),
    ('The Agency Can Require It',
     'A written demand replaces an open-ended obligation with one that '
     'has a date on it.'),
    ('Restarting Practice Gets Complicated',
     'A corporation with missing years is awkward to bill through again.'),
    ('A Buy-In or Sale Looks At It',
     'Partners, lenders and purchasers read the corporate filings before '
     'anything is signed.'),
  ],
  'notnil_text': (
    'Most physicians keep the corporation because the plan is to use it '
    'again, whether after a leave, a fellowship or a move. A gap in the '
    'filings is what gets raised later, by an accountant, a lender or a '
    'purchaser.',
    'Each year the corporation billed nothing is $300.00 plus HST per tax '
    'year, filed in order, with Schedule 50 naming every shareholder at '
    '10% or more and one T183CORP signed for each.'),
  'sched_h': 'Which T2 Schedules a Medicine Professional Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Share capital and retained earnings from practising years stay on the '
     'balance sheet whether or not the year was active.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Reports nil professional income and nil expenses where no clinical '
     'work was billed through the corporation.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Travels with Schedules 100 and 125 and names whoever compiled them.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Medicine professional corporations commonly issue non-voting shares to '
     'a spouse or adult children. Every holder at 10% or more appears here.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Attached to the very first T2, filed after incorporation and the issue '
     'of the certificate of authorization.'),
    ('Schedule 8', 'Capital cost allowance', 'While equipment remains',
     'Examination equipment, office furniture and leasehold improvements are '
     'depreciable property until disposed of.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, applied to a professional corporation '
                'that billed nothing through itself in the tax year. Last '
                'reviewed November 19, 2026.',
  'sched_boxes': [
    ('Investment Income Ends a Nil Year',
     'One dividend or interest credit inside the corporation puts a figure on '
     'Schedule 125 and makes the year an ordinary return.'),
    ('The College Certificate Is Separate',
     'A certificate of authorization renews on the college cycle. The T2 does '
     'not renew it and the college does not file it.'),
    ('Retained Earnings Are Not Activity',
     'A balance carried forward from practising years sits on Schedule 100 '
     'without making the year active, provided it earned nothing.'),
  ],
  'chk_yes': [
    'Nothing was billed to the provincial plan through the corporation',
    'No private, insurance or third-party fee was invoiced by it',
    'No investment it owns paid interest, a dividend or a gain',
    'No salary or dividend went to any shareholder',
    'No equipment, goodwill or patient list was sold or transferred',
  ],
  'chk_no': [
    'A reconciliation or shadow billing payment arrived from the plan',
    'A portfolio inside the corporation paid interest, dividends or a gain',
    'A spouse or adult child shareholder drew salary or a dividend',
    'The practice, its goodwill or its patient list was sold',
    'The corporation paid rent, staff or an association fee',
  ],
  'chk_both': [
    'A T2 for every tax year the corporation exists',
    'A T183CORP signed by an authorised signing officer, per tax year',
    'Schedule 50, naming every shareholder at 10% or more',
    'The certificate of authorization, renewed with the college separately',
    'A record of what was billed, which decides the year either way',
  ],

  'why_h': 'Why Medicine Professional Corporations Use This Service',
  'why': [
    ('Built for the Years Off',
     'Leave, a fellowship or a salaried appointment leaves the corporation '
     'intact and owing returns. Those are the years this service covers.'),
    ('The Portfolio Test Comes First',
     'Every year is measured against investment income before anything is '
     'charged, since that is what usually ends a nil year here.'),
    ('A Flat Fee Per Year',
     'Each quiet year is $300.00 plus HST per tax year. No retainer, no '
     'hourly billing, no minimum engagement.'),
    ('Earning Years Are Referred On',
     'Where billings or portfolio income appear, the year goes to the full '
     'corporate service.'),
  ],
  'strip': [
    ('A Quiet Year Still Files',
     'The obligation follows the corporation, not the practice.'),
    ('Filed in Sequence',
     'Earlier years are transmitted before later ones so retained earnings '
     'reconcile.'),
    ('No Paper, No Courier',
     'T183CORP signatures are captured online through an access-controlled '
     'portal.'),
  ],

  'svc_h': 'What a Medicine Professional Corporation Usually Needs Next',
  'proc_h': 'How a Medicine Professional Corporation Files',
  'proc_lede': 'Four steps, taken from the filing form, with the investment '
               'test first.',
  'proc_note': 'Most physicians complete this between clinics:',
  'steps': [
    ('Test the Year for Income',
     'Billings, private fees and anything a portfolio inside the corporation '
     'paid are measured before the year is treated as nil.'),
    ('Agree the Fiscal Year End',
     'Professional corporations frequently run a non-calendar year end. It '
     'has to agree with the Agency record or the return will not transmit.'),
    ('Assemble the Return',
     'Schedules 100, 125, 141 and 50 go on the T2, with Schedule 24 added '
     'where this is the first one.'),
    ('Sign and File',
     'A T183CORP is signed for each year, the returns go across, and the CRA '
     'confirmation reaches you within 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Medicine Professional Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year. The fee covers the T2, '
    'the GIFI schedules where required, Schedule 50, Schedule 24 on a first '
    'return, the T183CORP package with secure e-signing, CPA review before '
    'transmission, electronic transmission by a registered EFILE electronic '
    'filer, one corrected transmission where the Agency rejects the first, '
    'and the CRA confirmation emailed within 3 business days. A year with '
    'billings or investment income inside the corporation is $350.00 plus HST '
    'per year at gondaliyacpa.ca.'),

  'geo_h': 'Professional Corporation Filing Across Canada',
  'cta_h': 'File the Quiet Years and Keep the Corporation Current',

  'faq': [
   ('I was on parental leave all year. Is the corporation nil?',
    'It can be, provided nothing was billed through it and nothing it owns '
    'earned. Leave interrupts the practice, not the filing obligation, so the '
    'T2 is still due.'),
   ('My corporation holds investments. Does that end the nil year?',
    'Yes, as soon as they pay. Interest, a dividend or a realised gain is '
    'income to the corporation, which makes the year a full T2 at $350.00 '
    'plus HST per year at gondaliyacpa.ca.'),
   ('I took a salaried hospital job. Do I still file?',
    'Yes, every year the corporation exists. Employment income is yours '
    'personally and has no bearing on the corporate return, which runs until '
    'the corporation is dissolved.'),
   ('Does the college certificate of authorization affect the T2?',
    'No. The certificate renews on the college cycle and the T2 runs on the '
    'fiscal year. Neither filing substitutes for the other.'),
   ('My spouse holds non-voting shares. Does that change anything?',
    'Only on Schedule 50, which names every shareholder at 10% or more. '
    'Holding shares is not activity. Being paid during the year is.'),
   ('What if I only did a few locum shifts, billed personally?',
    'Where the billings went to you rather than through the corporation, the '
    'corporate year can still be nil. What decides it is which entity earned, '
    'not which person worked.'),
   ('A plan reconciliation arrived two years after I stopped. Which year?',
    'The year of receipt. That year becomes an ordinary return, and the years '
    'on either side of it can still be nil.'),
   ('How many quiet years can be filed at once?',
    'As many as are outstanding. One T2 and one T183CORP per year, each at '
    '$300.00 plus HST per tax year, sent in date order from the oldest.'),
   ('Can I wind the corporation up instead of filing?',
    'Winding up does not replace the outstanding years. No clearance '
    'certificate is issued while a year is missing, and the wind-up itself '
    'adds a final T2 due six months after the dissolution date.'),
   ('Who signs when I am the only physician and shareholder?',
    'You do, as authorised signing officer, once per tax year. Several years '
    'can be signed in a single sitting.'),
  ],
 },

 'dormant-construction-corporations': {
  'name':   'Dormant Construction Corporations',
  'short':  'dormant construction corporation',
  'plural': 'dormant construction corporations',
  'kw':     'dormant construction corporation t2 return',
  'title':  'Dormant Construction Corporation T2 Return | Nil Filing',
  'desc':   'A trades corporation with no jobs in the year still files a T2. '
            'Which years are nil, why a released holdback is not, and what '
            'filing costs.',

  'h1':   'Nil T2 Filing for Dormant Construction Corporations',
  'lede': 'A season with no contracts is still a tax year. Where no work was '
          'invoiced and no holdback was released, the return is $300.00 plus '
          'HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Dormant Construction Corporations',
  'intro': (
    'A trades corporation between phases still owes a return each year, '
    'with tools and a trailer that may still be owned, a workers '
    'compensation account still open, and the entity sitting on the '
    'registry waiting for the next job. We file those seasons at $300.00 '
    'plus HST per tax year so the company stays ready to bid.',
    'Whether you took a payroll job with a larger builder, split a '
    'partnership and stopped bidding, sold the trailer, or are '
    'between contracts, we test the season against released holdback, '
    'subcontractor payments and equipment disposals, then prepare and '
    'transmit the return. An unbroken filing history is what bonding and '
    'prequalification ask for later.'),
  'notnil_h': (
    'What an Unfiled Season Costs a Dormant Construction Corporation'),
  'notnil_boxes': [
    ('The Season Stays Open',
     'No work does not mean no return. The year is outstanding until it '
     'is filed.'),
    ('A Written Demand Can Come',
     'The Agency can require the season be filed, on a timetable that it '
     'sets rather than you.'),
    ('Bonding and Prequalification Ask',
     'Sureties and general contractors want filing history before they '
     'take a trade on.'),
    ('Closing the Company Waits',
     'Dissolution needs every season filed first, so the entity cannot '
     'be abandoned.'),
  ],
  'notnil_text': (
    'A dormant trades corporation is almost always kept on purpose, '
    'because the next job might need it. What makes it usable is the '
    'record behind it, and a gap is what damages the record.',
    'Each empty season is $300.00 plus HST per tax year. Filing them in '
    'order keeps the capital cost allowance on the trucks and tools '
    'carrying forward, and leaves the company ready to bid.'),
  'sched_h': 'Which T2 Schedules a Dormant Construction Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'A dormant trades corporation usually still shows equipment, a '
     'shareholder loan or an unpaid supplier on its books.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Reports nil contract revenue and nil job costs across a season with no '
     'work invoiced.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Accompanies Schedules 100 and 125 and records who compiled the '
     'figures.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Trades corporations are often held by two or three partners, and each '
     'at 10% or more appears here.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Goes with the first T2 after incorporation, which for a long-dormant '
     'contractor is well in the past.'),
    ('Schedule 8', 'Capital cost allowance', 'While equipment is owned',
     'Trucks, excavators, trailers and tools stay depreciable property until '
     'sold or scrapped.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, applied to a construction corporation '
                'that invoiced no contracts in the tax year. Last reviewed '
                'November 19, 2026.',
  'sched_boxes': [
    ('A Released Holdback Is Revenue',
     'It belongs to the year of receipt, not the year the work finished, and '
     'it takes that year out of nil.'),
    ('T5018 Follows Subcontractor Payments',
     'Paying a subcontractor brings an information return of its own, due six '
     'months after the reporting period ends.'),
    ('Workers Compensation Reports Separately',
     'A provincial board account expects its own reporting until closed with '
     'the board. The T2 does not close it.'),
  ],
  'chk_yes': [
    'No contract, progress draw or change order was invoiced',
    'No holdback from any earlier project was released to the corporation',
    'No subcontractor, labourer or supplier was paid by it',
    'No truck, machine, trailer or tool was sold, traded or scrapped',
    'No warranty or deficiency claim was settled either way',
  ],
  'chk_no': [
    'A statutory holdback was released, however old the project',
    'Any subcontractor payment was made, which also brings a T5018',
    'Equipment or a vehicle was sold, traded in or written off',
    'A progress draw or final invoice went out on an old job',
    'A deficiency or warranty settlement moved money',
  ],
  'chk_both': [
    'A T2 for every tax year until the corporation is dissolved',
    'A T183CORP signed by an authorised signing officer, per tax year',
    'The GST/HST account, which expects returns until it is closed',
    'The workers compensation account, closed with the provincial board',
    'Schedule 8, for as long as any equipment is still owned',
  ],

  'why_h': 'Why Dormant Construction Corporations Use This Service',
  'why': [
    ('Built for Seasons With No Work',
     'A year between contracts is the kind of year this service files, and it '
     'keeps the entity ready to bid again.'),
    ('Holdbacks Are Settled First',
     'Every season is measured against released holdback before it is treated '
     'as nil, because that is the usual surprise.'),
    ('A Flat Fee Per Season',
     'Each dormant year is $300.00 plus HST per tax year. Four of them is '
     'four fees, with nothing billed by the hour.'),
    ('Working Years Are Referred On',
     'Invoicing, a disposal or subcontractor payments route the year to the '
     'full corporate service.'),
  ],
  'strip': [
    ('Dormant Is Not Closed',
     'The filing obligation runs until the registry says the corporation is '
     'gone.'),
    ('Earliest Season First',
     'Years are transmitted in sequence so capital cost allowance carries '
     'forward intact.'),
    ('Signed From the Truck',
     'T183CORP signatures are captured online, with no printing and no office '
     'visit.'),
  ],

  'svc_h': 'What a Dormant Construction Corporation Usually Needs Next',
  'proc_h': 'How a Dormant Construction Corporation Files',
  'proc_lede': 'Four steps from the filing form. The holdback question is '
               'settled before anything else.',
  'proc_note': 'Most contractors finish this from a phone on a lunch break:',
  'steps': [
    ('Check for Released Holdback',
     'Holdback paid out during the year, from any project however old, takes '
     'that year out of nil.'),
    ('Match the Year-End on File',
     'The fiscal year-end the Agency holds has to agree with the return, or '
     'the transmission comes back rejected.'),
    ('Prepare the Return and Schedules',
     'The T2 with Schedules 100, 125, 141 and 50, plus Schedule 8 while '
     'equipment is still owned.'),
    ('Sign Each Year and File',
     'A T183CORP goes with every year. Once transmitted, the CRA confirmation '
     'arrives by email inside 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Dormant Construction Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year. The fee covers the T2, '
    'the GIFI schedules where required, Schedule 50, Schedule 24 on a first '
    'return, the T183CORP package with secure e-signing, CPA review before '
    'transmission, electronic transmission by a registered EFILE electronic '
    'filer, one corrected transmission where the Agency rejects the first, '
    'and the CRA confirmation emailed within 3 business days. A year with a '
    'released holdback, an equipment sale or subcontractor payments is '
    '$350.00 plus HST per year at gondaliyacpa.ca.'),

  'geo_h': 'Construction Corporation Filing Across Canada',
  'cta_h': 'File the Dormant Seasons and Keep the Corporation Bid-Ready',

  'faq': [
   ('I took a payroll job and parked the company. Does it still file?',
    'Yes, every year it exists. Your T4 income is personal. The corporation '
    'owes its own T2 until dissolution, and a season with no contracts in it '
    'is nil.'),
   ('A holdback from an old job was finally released. Is that year nil?',
    'No. Released holdback is contract revenue in the year of receipt, '
    'whatever year the work was done, which makes that one an ordinary '
    'return.'),
   ('I sold the truck and the trailer. What does that do?',
    'It is a disposal. Against the depreciated value it produces either a '
    'recapture or a terminal loss, the year stops being nil, and the figures '
    'belong on Schedule 8.'),
   ('I paid one subcontractor for a small favour. Does that matter?',
    'Twice over. The payment is activity, so the year is not nil, and it also '
    'brings a T5018 contract payment information return of its own.'),
   ('Does my workers compensation account close with the T2?',
    'No. A provincial board account keeps expecting its own reporting until '
    'you close it with the board. The corporate return has no effect on it.'),
   ('What about the GST/HST number on a dormant company?',
    'That account is separate and keeps expecting returns until it is closed '
    'on Form RC145. A dormant corporation with an open number still has '
    'obligations of its own.'),
   ('There is still a shareholder loan on the books. Is the year nil?',
    'Usually yes. A loan balance that neither grew nor shrank is a balance '
    'sheet figure on Schedule 100, not activity. An advance or a repayment '
    'during the year is.'),
   ('My partner and I each own half. Who signs?',
    'One authorised signing officer signs per tax year. Both of you still '
    'appear on Schedule 50 at 50% each.'),
   ('Can I keep the company dormant and bid again in a few years?',
    'Yes, and that is the usual reason to file rather than dissolve. An '
    'unbroken filing history is what keeps the entity usable for bonding and '
    'prequalification later.'),
   ('How far back can unfiled seasons be filed?',
    'As far back as they go. Each is its own T2 at $300.00 plus HST per tax '
    'year with its own T183CORP, transmitted earliest first so equipment '
    'balances reconcile.'),
  ],
 },

 'e-commerce-corporations': {
  'name':   'E-Commerce Corporations',
  'short':  'e-commerce corporation',
  'plural': 'e-commerce corporations',
  'kw':     'nil t2 for e-commerce corporation',
  'title':  'E-Commerce Corporation Nil T2 | Closed Online Stores',
  'desc':   'The store is switched off but the corporation is not. Which years '
            'are nil, why a processor payout is not, and what each year costs '
            'to file.',

  'h1':   'Nil T2 Filing for E-Commerce Corporations',
  'lede': 'Switching off a storefront does not end the corporation behind it. '
          'A year with nothing sold and nothing paid out is $300.00 plus HST '
          'per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for E-Commerce Corporations',
  'intro': (
    'Switching off a storefront does not switch off the corporation '
    'behind it. The seller account is deactivated, the last stock is '
    'cleared at cost or left in a spare room, and the domain renews on '
    'its own while the entity stays registered. We file the dark years at '
    '$300.00 plus HST per tax year.',
    'Whether you sold on a marketplace, ran a direct-to-consumer brand, '
    'dropshipped, or printed on demand, we read every payout channel '
    'before treating a year as nil, carry any remaining stock or held '
    'processor balance on Schedule 100, and sign one T183CORP per year. A '
    'released balance makes that year a full return instead.'),
  'notnil_h': 'What an Unfiled Year Costs an E-Commerce Corporation',
  'notnil_boxes': [
    ('A Dark Year Is Still a Tax Year',
     'Switching the store off ends the trading, not the filing. The '
     'return is what ends that.'),
    ('A Notice Can Arrive Instead',
     'The Agency can require the return in writing, and the notice sets a '
     'date of its own.'),
    ('Selling the Brand Gets Harder',
     'A buyer looking at the store, the domain or the customer list will '
     'want clean corporate filings.'),
    ('Dissolution Waits on the Run',
     'Every dark year goes in before the entity can be formally closed.'),
  ],
  'notnil_text': (
    'Most sellers either come back to it or sell what is left of it. Both '
    'depend on a corporation whose filings are current, and neither is '
    'helped by a run of dark years nobody dealt with.',
    'Each dark year is $300.00 plus HST per tax year, filed oldest first, '
    'with any remaining stock or held processor balance carried on '
    'Schedule 100 so the figures reconcile across the run.'),
  'sched_h': 'Which T2 Schedules an E-Commerce Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Remaining stock, a processor balance or a shareholder loan sits on the '
     'balance sheet after the store closes.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Reports nil sales and nil cost of goods across a year in which no order '
     'shipped.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Sits alongside Schedules 100 and 125 and identifies the preparer.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'An online store often has two or three founders. Anyone holding 10% or '
     'more of the shares is named on it.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Attached to the very first T2 the corporation ever files, usually the '
     'year the seller account opened.'),
    ('Schedule 8', 'Capital cost allowance', 'While assets remain',
     'Photography gear, packing equipment and a purchased platform licence '
     'stay depreciable property until disposed of.'),
  ],
  'sched_note': 'Source: what the Canada Revenue Agency requires on a T2, '
                'read against a seller account that shipped nothing all '
                'year. Last reviewed November 19, 2026.',
  'sched_boxes': [
    ('A Processor Balance Is Still Money',
     'Funds held by a processor belong to the corporation and show on '
     'Schedule 100 until released.'),
    ('Unsold Stock Stays on the Books',
     'Inventory nobody has cleared is an asset. Holding it is not activity. '
     'Selling or writing it off is.'),
    ('Foreign Sales Do Not Change the T2',
     'Where the buyers were does not decide the return. What the corporation '
     'earned decides it.'),
  ],
  'chk_yes': [
    'No order was sold, shipped or fulfilled',
    'No payment processor or marketplace released funds to the corporation',
    'No remaining stock was sold, liquidated or written off',
    'No refund, chargeback or dispute was settled',
    'The store, domain, brand or seller account was not sold',
  ],
  'chk_no': [
    'A processor or marketplace transferred a residual balance out',
    'Leftover inventory was cleared, sold on or written down',
    'A customer refund or a chargeback was settled either way',
    'The domain, brand or customer list changed hands',
    'An advertising rebate or platform credit reached the corporation',
  ],
  'chk_both': [
    'One T2 per tax year, right up to the day the corporation is struck',
    'A signed T183CORP covering each of those years',
    'A closed GST/HST number, which shutting the storefront did not close',
    'Any processor balance, shown on Schedule 100 until it is released',
    'Proof of the last shipped order, which fixes the first dark year',
  ],

  'why_h': 'Why E-Commerce Corporations Use This Service',
  'why': [
    ('Built for Stores That Stopped',
     'The years between the last order and dissolution are what this service '
     'covers.'),
    ('Payout Channels Are Read First',
     'Every year is measured against marketplace and processor transfers '
     'before it is treated as nil.'),
    ('A Flat Fee Per Year',
     'Each dark year costs $300.00 plus HST per tax year. Nothing is billed '
     'by the hour and nothing is held on retainer.'),
    ('Trading Years Are Referred On',
     'Sales, a payout or a stock clearance route the year to the full '
     'corporate service.'),
  ],
  'strip': [
    ('Dark Is Not Dissolved',
     'Until the registry removes the corporation, the returns keep coming '
     'due.'),
    ('Oldest Dark Year Leads',
     'Filing in date order keeps stock and held balances reconciling across '
     'the run.'),
    ('Filed From Anywhere',
     'T183CORP signatures are captured online, wherever the seller happens to '
     'be.'),
  ],

  'svc_h': 'What an E-Commerce Corporation Usually Needs Next',
  'proc_h': 'How an E-Commerce Corporation Files',
  'proc_lede': 'The filing form runs in four steps, and reading the payout '
               'channels is the first of them.',
  'proc_note': 'Most sellers finish this in a single sitting:',
  'steps': [
    ('Read Every Payout Channel',
     'Processor, marketplace and advertising accounts are read for transfers '
     'before the year is treated as nil.'),
    ('Match the Fiscal Year End',
     'A year end that disagrees with the Agency record will bounce the '
     'transmission straight back.'),
    ('Build the Return',
     'A T2 carrying Schedules 100, 125, 141 and 50, together with any stock '
     'or processor balance still outstanding.'),
    ('Sign and Send',
     'One signature per year on the T183CORP. Confirmation from the Agency '
     'reaches your inbox inside 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for an E-Commerce Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year. The fee covers the T2, '
    'the GIFI schedules where required, Schedule 50, Schedule 24 on a first '
    'return, the T183CORP package with secure e-signing, CPA review before '
    'transmission, electronic transmission by a registered EFILE electronic '
    'filer, one corrected transmission where the Agency rejects the first, '
    'and the CRA confirmation emailed within 3 business days. A year with '
    'sales, a processor payout or a stock clearance is $350.00 plus HST per '
    'year at gondaliyacpa.ca.'),

  'geo_h': 'Online Store Corporation Filing Across Canada',
  'cta_h': 'File the Dark Years and Close the Store Properly',

  'faq': [
   ('My Shopify store closed two years ago. What do I owe?',
    'A T2 for each of those years and for every year since, until the '
    'corporation is dissolved. A year with nothing sold and nothing paid out '
    'is nil at $300.00 plus HST per tax year.'),
   ('Stripe released a held balance last year. Is that year nil?',
    'No. A released balance is the corporation receiving its own money as '
    'revenue in that year, which makes it an ordinary return.'),
   ('I still have stock in a spare room. Does that stop a nil year?',
    'No. Holding inventory is not activity. It sits on Schedule 100 as an '
    'asset. Selling it, clearing it or writing it off is what ends the nil '
    'year.'),
   ('All my customers were in the United States. Does that change the T2?',
    'No. Where the buyers were does not decide the corporate return. A '
    'Canadian corporation files a T2 on what it earned, wherever it earned '
    'it.'),
   ('The domain renews automatically. Does that count as activity?',
    'A cost the corporation pays is activity and takes the year out of nil. A '
    'renewal a shareholder pays personally does not.'),
   ('What happens to the GST/HST number?',
    'It is a separate account with obligations of its own, and Form RC145 '
    'is what closes it. Taking the storefront offline does nothing to it.'),
   ('I sold the brand and the customer list. Which year is that?',
    'The year of the sale, which is a disposal and so a full return. The '
    'years on either side of it can still be nil.'),
   ('There are two of us who founded it. Who signs?',
    'One authorised signing officer signs per tax year. Both founders still '
    'appear on Schedule 50 where each holds 10% or more.'),
   ('Can I dissolve without filing the dark years?',
    'Dissolution does not clear them. No clearance certificate is issued '
    'while a year is missing, and winding up adds one more T2, due six months '
    'after the dissolution date.'),
   ('How many unfiled years can go in at once?',
    'There is no limit. Every outstanding year gets a T2 of its own and a '
    'T183CORP of its own, priced at $300.00 plus HST per tax year, and they '
    'go across oldest to newest.'),
  ],
 },


 'real-estate-holding-corporations': {
  'name':   'Real Estate Holding Corporations',
  'short':  'real estate holding corporation',
  'plural': 'real estate holding corporations',
  'kw':     'nil t2 for real estate holding corporation',
  'title':  'Real Estate Holding Corporation Nil T2 | Unrented Years',
  'desc':   'A corporation that collects rent is not nil. Where it holds land '
            'that earned nothing and cost it nothing, the year can be. What '
            'that costs to file.',

  'h1':   'Nil T2 Filing for Real Estate Holding Corporations',
  'lede': 'A corporation that collected rent in the year is not nil. Where it '
          'held property that earned nothing and cost it nothing, the return '
          'is $300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Real Estate Holding Corporations',
  'intro': (
    'Property sitting in a corporation still generates a filing '
    'obligation every year: title in the corporation name, a property tax '
    'bill whether or not anything is built, and a return owed for as long '
    'as the entity exists. A holding, rental or investment corporation is '
    'not nil in any year it earns, so we test each year before charging '
    'for it, and the idle ones are $300.00 plus HST per tax year.',
    'Whether the corporation holds land banked against a build that has '
    'not started, a parcel rolled in before a plan changed, a future '
    'cottage, or a development site left untouched for years, we check '
    'rent and carrying costs first, add Schedule 8 where a building '
    'stands on the land, and transmit the return electronically. Any year '
    'with rent in it goes to the full service.'),
  'notnil_h': (
    'What an Unfiled Year Costs a Real Estate Holding Corporation'),
  'notnil_boxes': [
    ('The Year Runs With the Title',
     'Holding the property through a year does not file for it. Only the '
     'return does that.'),
    ('A Demand Can Reach the Corporation',
     'The Agency can require the outstanding returns in writing, on dates '
     'it chooses.'),
    ('A Sale or Refinancing Stalls',
     'A lender or a buyer looking at the property wants the corporate '
     'filings current before closing.'),
    ('The Property Cannot Be Moved Out',
     'Without a clearance certificate the land cannot be distributed out '
     'and the entity wound up.'),
  ],
  'notnil_text': (
    'A property corporation is almost always holding for a reason, '
    'whether that is a build, a sale or a transfer to the next '
    'generation. All three run through the corporation, and all three get '
    'held up by filings that are not current.',
    'Each idle year is $300.00 plus HST per tax year, filed oldest first '
    'so the property cost base carries forward, with Schedule 8 added '
    'where a building stands on the land.'),
  'sched_h': 'Which T2 Schedules a Real Estate Holding Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Land and buildings sit on the balance sheet at cost, with any mortgage '
     'against them, so it is never an empty schedule.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Reports nil rental revenue and nil carrying costs for a year the '
     'corporation neither collected nor paid.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Goes with Schedules 100 and 125 and names whoever compiled them.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Property is often held by two or more family members or partners. '
     'Anyone at 10% or more of a class is named.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Filed with the first T2 after incorporation, which is often the year '
     'the property was bought.'),
    ('Schedule 8', 'Capital cost allowance', 'Only with a building',
     'Land is not depreciable property. A building standing on it is, in '
     'Class 1, so Schedule 8 can apply in a year with no rent at all.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, applied to a corporation holding real '
                'property that produced no income in the tax year. Last '
                'reviewed November 19, 2026.',
  'sched_boxes': [
    ('Land Is Not Depreciable',
     'Land carries no capital cost allowance. A building on it does, which is '
     'why Schedule 8 can apply to a corporation with no tenant.'),
    ('Rent Makes It a Rental Corporation',
     'One month of rent on one unit is enough. That year is a full return '
     'rather than a nil one.'),
    ('Carrying Costs Count as Activity',
     'Property tax or insurance paid by the corporation is an expense on '
     'Schedule 125, and that ends the nil year.'),
  ],
  'chk_yes': [
    'No rent, lease payment or licence fee reached the corporation',
    'No property tax, insurance or mortgage payment was made by it',
    'No property, lot or interest in one was sold or transferred',
    'No deposit, option fee or holding payment was received',
    'No interest was credited on any account it holds',
  ],
  'chk_no': [
    'Rent was collected for any part of the year, from any tenant',
    'The corporation paid property tax, insurance or mortgage interest',
    'Land, a building or part of one was sold or transferred out',
    'An option fee or a deposit on a future sale was taken in',
    'A development, servicing or survey cost was paid by the corporation',
  ],
  'chk_both': [
    'A T2 for every tax year the corporation exists',
    'A T183CORP signed by an authorised signing officer, per tax year',
    'Schedule 8, for as long as a building stands on the land',
    'The provincial land registry record, which the T2 does not touch',
    'A clearance certificate, before the property can be distributed out',
  ],

  'why_h': 'Why Real Estate Holding Corporations Use This Service',
  'why': [
    ('For the Years Before It Earns',
     'Land held and not yet built on or rented is the case this service was '
     'written for.'),
    ('The Rent Question Is Settled First',
     'Any rent at all makes the year a full return, so that is tested before '
     'anything is charged.'),
    ('A Flat Fee Per Idle Year',
     'Each year the property sat still is $300.00 plus HST per tax year, with '
     'nothing billed by the hour.'),
    ('Earning Years Are Referred On',
     'A year with rent, a disposition or carrying costs goes to the full '
     'corporate service.'),
  ],
  'strip': [
    ('Owning Is Not Earning',
     'Title in the corporation name does not by itself make a year active.'),
    ('In Date Order',
     'Years go across earliest first so the property cost base carries '
     'forward.'),
    ('Signed Online',
     'Each T183CORP is signed through a secure portal, with no appointment.'),
  ],

  'svc_h': 'What a Real Estate Holding Corporation Usually Needs Next',
  'proc_h': 'How a Real Estate Holding Corporation Files',
  'proc_lede': 'Four steps through the filing form, beginning with rent and '
               'carrying costs.',
  'proc_note': 'Most owners work through this in one sitting:',
  'steps': [
    ('Test for Rent and Carrying Costs',
     'Rent received, and property tax, insurance or mortgage interest paid by '
     'the corporation, each take the year out of nil.'),
    ('Confirm the Year-End on Record',
     'The fiscal year-end the Agency holds has to agree with the return, or '
     'the transmission is refused.'),
    ('Prepare the Return and Schedules',
     'The T2 with Schedules 100, 125, 141 and 50, plus Schedule 8 where a '
     'building stands on the land.'),
    ('Sign Each Year, Then File',
     'One T183CORP per year, signed online, and the Agency confirmation lands '
     'by email within 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Real Estate Holding Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year. The fee covers the T2, '
    'the GIFI schedules where required, Schedule 50, Schedule 24 on a first '
    'return, the T183CORP package with secure e-signing, CPA review before '
    'transmission, electronic transmission by a registered EFILE electronic '
    'filer, one corrected transmission where the Agency rejects the first, '
    'and the CRA confirmation emailed within 3 business days. A year with '
    'rent, carrying costs or a disposition is $350.00 plus HST per year at '
    'gondaliyacpa.ca.'),

  'geo_h': 'Property Holding Corporation Filing Across Canada',
  'cta_h': 'File the Idle Years Before the Property Moves',

  'faq': [
   ('My corporation owns a rental property. Is any year nil?',
    'Not a year it collected rent. A corporation receiving rent is a rental '
    'corporation for that year and files a full T2. A year before the first '
    'tenant, or after the last one left with nothing paid or received, can '
    'be nil.'),
   ('We bought a lot and have not built on it. Is that nil?',
    'It can be, provided the corporation itself neither received nor paid '
    'anything during the year. Land sitting still earns nothing, so the usual '
    'obstacle is property tax rather than income.'),
   ('I pay the property tax personally. Does that help?',
    'It can. A cost a shareholder pays personally is not the corporation’s '
    'expense. What decides it is which entity paid, and the bank record is '
    'what shows that.'),
   ('Does the corporation file Schedule 8 with no rent?',
    'Where a building stands on the land, yes. A building is depreciable '
    'property in Class 1 whether or not it earned. Bare land is not '
    'depreciable and carries no Schedule 8.'),
   ('We sold the property last year. What does that year look like?',
    'A full return. A disposition puts a capital gain or loss in the year, '
    'and any recapture on a building goes with it, so that year is not nil.'),
   ('A buyer paid a deposit we later returned. Is the year nil?',
    'No. The deposit moving in and out is money through the corporation, so '
    'the year is active even though nothing was kept.'),
   ('My spouse and I hold it together. Who is listed?',
    'Each shareholder at 10% or more of a class is named on Schedule 50, '
    'whatever the split, and one authorised signing officer signs the '
    'T183CORP.'),
   ('Can I transfer the property out and then dissolve?',
    'The transfer is a disposition in its own year, and a clearance '
    'certificate will not be issued while any year is unfiled. The '
    'outstanding returns come first.'),
   ('Does the land registry filing count as the corporate return?',
    'No. The registry records title and the T2 reports the tax year. Neither '
    'one does the other’s job.'),
   ('How many idle years can be filed together?',
    'All of them. One T2 and one T183CORP per year, each at $300.00 plus HST '
    'per tax year, sent earliest first so the property cost base carries '
    'forward.'),
  ],
 },

 'dormant-it-consulting-corporations': {
  'name':   'Dormant IT Consulting Corporations',
  'short':  'dormant IT consulting corporation',
  'plural': 'dormant IT consulting corporations',
  'kw':     'dormant it consulting corporation t2',
  'title':  'Dormant IT Consulting Corporation T2 | Between Contracts',
  'desc':   'The contract ended and the corporation stayed on the register. '
            'Which bench years are nil, what a cloud charge does to one, and '
            'what each costs.',

  'h1':   'Nil T2 Filing for Dormant IT Consulting Corporations',
  'lede': 'A year on the bench between contracts is still a tax year. Where '
          'the corporation neither billed nor paid, the return is $300.00 '
          'plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Dormant IT Consulting Corporations',
  'intro': (
    'An IT corporation between contracts still files, with a closed '
    'statement of work behind it, a workstation still on the books, and a '
    'business number that stays open until somebody closes it. We file '
    'bench years at $300.00 plus HST per tax year, so the entity is ready '
    'when the next contract needs it.',
    'Whether you incorporated because a client or an agency required it, '
    'moved to agency payroll when the project closed, took ordinary '
    'employment, or are waiting for the next statement of work, we '
    'read the corporate card before treating a year as nil, keep '
    'equipment on Schedule 8 while it is owned, and sign one T183CORP per '
    'year online. Agencies ask for the filing history at onboarding.'),
  'notnil_h': 'What an Unfiled Bench Year Costs an IT Corporation',
  'notnil_boxes': [
    ('The Year Does Not Lapse',
     'Being between contracts does not end the tax year. Only the filed '
     'return does.'),
    ('The Agency Can Put a Date On It',
     'A written requirement to file converts an open-ended obligation '
     'into a deadline.'),
    ('Supplier Onboarding Checks It',
     'Agencies and enterprise clients ask for corporate filing history '
     'before putting you on a contract.'),
    ('Closing It Down Waits',
     'Winding the corporation up needs the bench years filed first.'),
  ],
  'notnil_text': (
    'The corporation is usually kept for the next engagement. What gets '
    'looked at when that engagement arrives is whether the entity is '
    'current, and a filing gap is an awkward thing to explain '
    'mid-onboarding.',
    'Each bench year is $300.00 plus HST per tax year. There is no '
    'engagement letter, no discovery call and nothing to post, and '
    'several years can be signed off in one sitting.'),
  'sched_h': 'Which T2 Schedules a Dormant IT Consulting Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'A bank balance, a shareholder loan or equipment at written-down value '
     'keeps the balance sheet populated between contracts.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Reports nil professional fees and nil costs across a year with no '
     'statement of work billed.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Filed beside Schedules 100 and 125, recording who compiled them.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Most IT corporations have one shareholder, sometimes two. Anyone at '
     '10% or more of a class is named.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Filed with the first T2 after incorporation, usually the year the first '
     'contract started.'),
    ('Schedule 8', 'Capital cost allowance', 'While equipment is held',
     'Workstations, servers, monitors and test devices carry capital cost '
     'allowance for as long as the corporation owns them.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, applied to an IT corporation that '
                'billed no statement of work in the tax year. Last reviewed '
                'November 19, 2026.',
  'sched_boxes': [
    ('A Small Charge Is Still a Charge',
     'A few dollars of cloud compute on the corporate card puts a figure on '
     'Schedule 125 and ends the nil year.'),
    ('Agency Payroll Is Personal',
     'Income earned through an agency or as an employee is yours, not the '
     'corporation’s, and does not make its year active.'),
    ('Equipment Keeps Depreciating',
     'A workstation stays on Schedule 8 while it is owned, whether or not it '
     'was used for any work.'),
  ],
  'chk_yes': [
    'No statement of work, milestone or change request was billed',
    'No cloud, hosting, domain or certificate charge hit the corporation',
    'No equipment or licence was bought, sold or written off by it',
    'No referral, affiliate or vendor commission was received',
    'It paid no salary, dividend or management fee to anyone',
  ],
  'chk_no': [
    'A closing milestone or holdback on an old contract was billed',
    'A compute, hosting or domain account charged the corporate card',
    'A workstation, server or device was sold, traded or written off',
    'A vendor or partner programme paid a commission or a rebate',
    'The corporation reimbursed the owner for anything at all',
  ],
  'chk_both': [
    'A T2 for every tax year the corporation exists',
    'One signed T183CORP covering each of those years',
    'An equipment list, because what is on the books decides Schedule 8',
    'The business number, which stays open until it is closed',
    'A clean filing record, which agencies ask for at onboarding',
  ],

  'why_h': 'Why Dormant IT Consulting Corporations Use This Service',
  'why': [
    ('Built for Bench Years',
     'The stretch between one engagement ending and the next beginning is '
     'precisely what gets filed here.'),
    ('The Card Is Read First',
     'Each year is read against cloud, domain and subscription charges before '
     'it is treated as nil.'),
    ('A Flat Fee Per Bench Year',
     'Every bench year is priced the same, $300.00 plus HST per tax year, '
     'with no retainer and nothing on the clock.'),
    ('Billing Years Are Referred On',
     'A year with a milestone, a commission or a disposal goes to the full '
     'corporate service.'),
  ],
  'strip': [
    ('The Entity Outlives the Contract',
     'A closed statement of work does not close the corporation or its '
     'filings.'),
    ('Earliest Year Leads',
     'Returns go across in date order so the equipment schedule carries '
     'forward.'),
    ('No Printer Needed',
     'Each T183CORP is signed in the browser through a secure portal.'),
  ],

  'svc_h': 'What a Dormant IT Consulting Corporation Usually Needs Next',
  'proc_h': 'How a Dormant IT Consulting Corporation Files',
  'proc_lede': 'Four steps through the filing form, starting with what the '
               'corporate card did.',
  'proc_note': 'Most contractors get through it between standups:',
  'steps': [
    ('Read the Corporate Card',
     'Cloud, hosting, domain and subscription charges are read before the '
     'year is treated as nil.'),
    ('Check the Year-End on File',
     'The fiscal year end on the Agency record has to match the return, or '
     'the transmission is refused.'),
    ('Assemble the Filing',
     'The T2 plus its GIFI schedules and Schedule 50, with Schedule 8 for any '
     'equipment still on the books.'),
    ('Sign, Then Transmit',
     'One T183CORP signed in the browser per year. Confirmation from the '
     'Agency lands by email inside 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Dormant IT Consulting Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year. The fee covers the T2, '
    'the GIFI schedules where required, Schedule 50, Schedule 24 on a first '
    'return, the T183CORP package with secure e-signing, CPA review before '
    'transmission, electronic transmission by a registered EFILE electronic '
    'filer, one corrected transmission where the Agency rejects the first, '
    'and the CRA confirmation emailed within 3 business days. A year with a '
    'milestone, a commission or cloud charges on the books is $350.00 plus '
    'HST per year at gondaliyacpa.ca.'),

  'geo_h': 'IT Corporation Filing Across Canada',
  'cta_h': 'File the Bench Years and Keep the Entity Contract-Ready',

  'faq': [
   ('My contract ended and I joined an agency payroll. Does it still file?',
    'Yes, every year it exists. Agency or employment income is yours '
    'personally. The corporation owes its own T2 until it is dissolved, and a '
    'year with nothing billed through it is nil.'),
   ('I left a cloud account running for about six dollars a month. Nil?',
    'No. An expense the corporation incurred is activity whatever its size, '
    'so that year is a full return. The amount changes the figures, not the '
    'test.'),
   ('Can I keep the corporation dormant and use it for the next contract?',
    'Yes. That is usually why a contractor files instead of dissolving: '
    'agencies and enterprise clients want corporate filing history at '
    'supplier onboarding, and a gap in it takes explaining.'),
   ('I had a single client for three years. Does that change anything?',
    'Not the nil years. A single-client arrangement raises questions about '
    'how the income is taxed in the years it was earned, and those belong to '
    'the active returns rather than to a year with no billing in it.'),
   ('My workstation is still on the books. Does that stop a nil year?',
    'No. Owning equipment is not activity. It sits on Schedule 8 at its '
    'written-down value. Selling it or writing it off is what makes the year '
    'active.'),
   ('A final milestone was invoiced after the project closed. Which year?',
    'The year it was billed rather than the year it was paid. That one is a '
    'full return, and the years after it can still be nil.'),
   ('Do I need to close the business number before filing?',
    'No. It stays open and expects whatever it is registered for until you '
    'close it, and the T2 neither opens nor closes it.'),
   ('What if I am working abroad while the corporation sits here?',
    'The corporation is Canadian and files where it is resident. Where you '
    'are working changes your own position, not its filing obligation.'),
   ('Who signs if I am the only shareholder?',
    'You do, as authorised signing officer, once per tax year. Several years '
    'can be signed in one go.'),
   ('How far back can bench years be filed?',
    'As far back as they run. One return and one signature per year, each '
    'priced at $300.00 plus HST per tax year, and they go in date order.'),
  ],
 },

 'inactive-law-professional-corporations': {
  'name':   'Inactive Law Professional Corporations',
  'short':  'inactive law professional corporation',
  'plural': 'inactive law professional corporations',
  'kw':     'inactive law professional corporation t2',
  'title':  'Inactive Law Professional Corporation T2 | Nil Returns',
  'desc':   'A law corporation owes a T2 for every year it stays in '
            'existence. When a year with no account issued is nil, and why '
            'trust money does not change that.',

  'h1':   'Nil T2 Filing for Inactive Law Professional Corporations',
  'lede': 'A year in which the corporation issued no account is still a tax '
          'year on the Agency record. Where no fee was billed through it and '
          'nothing it owns paid out, the return is $300.00 plus HST per tax '
          'year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Inactive Law Professional '
             'Corporations',
  'intro': (
    'A law corporation that has stopped issuing accounts is still an existing '
    'corporation. The certificate of authorization sits with the law society, '
    'the fiscal year end keeps turning over, and the Agency expects a return '
    'for each period whether a docket was opened in it or not. Those years '
    'are $300.00 plus HST per tax year.',
    'Whether you moved in-house, took a government or tribunal appointment, '
    'went to non-practising status, or stopped accepting new retainers '
    'altogether, the year is measured against accounts actually issued by the '
    'corporation and against anything its own accounts or investments paid. '
    'The return is prepared with Schedules 100, 125, 141 and 50 and '
    'transmitted electronically. A year in which a settlement or a referral '
    'fee reached the corporation goes to the full service instead.'),

  'notnil_h': 'What an Unfiled Year Costs an Inactive Law Professional '
              'Corporation',
  'notnil_boxes': [
    ('The Fiscal Year Turns Over Anyway',
     'Closing a practice does not close the corporation. It keeps producing '
     'tax years until it is dissolved.'),
    ('The Agency Can Set the Clock',
     'An obligation with no date on it becomes one with a deadline the moment '
     'a written demand is issued.'),
    ('Going Back Into Practice Means Catching Up',
     'Accounts cannot sensibly be issued again through a corporation whose '
     'filing record has holes in it.'),
    ('A Merger or Retirement Deal Reads the Record',
     'Firms absorbing a practice, and the insurers behind them, look at the '
     'corporate filings before terms are settled.'),
  ],
  'notnil_text': (
    'Counsel usually keep the corporation because they may practise through '
    'it again, or because files remain open under its name. The gap in the '
    'filings is what surfaces later, when a firm, an insurer or a purchaser '
    'asks for the corporate record.',
    'A year in which the corporation issued no account is $300.00 plus HST '
    'per tax year. Outstanding years are worked oldest first so that every '
    'opening balance agrees with the year that closed before it.'),

  'sched_h': 'Which T2 Schedules an Inactive Law Professional Corporation '
             'Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Share capital, retained earnings and any amount still owing to a '
     'shareholder stay on the balance sheet through the quiet years.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Carries nil fee income and nil disbursements where no account went out '
     'in the period.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Accompanies the two GIFI schedules and records who compiled them and on '
     'what basis.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Lists every holder of 10% or more of the shares, whoever the law '
     'society share-ownership rules permit those holders to be.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Goes on the first T2 only, covering the period that begins the day the '
     'corporation came into existence.'),
    ('Schedule 8', 'Capital cost allowance', 'While depreciable property '
     'remains',
     'A library, office furniture and leasehold improvements stay depreciable '
     'property until they are sold, scrapped or taken out of the '
     'corporation.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, read against a law corporation that '
                'issued no account in the tax year. Last reviewed '
                'November 20, 2026.',
  'sched_boxes': [
    ('Trust Money Is Not Corporate Income',
     'Funds held for a client in a mixed trust account are the client’s. '
     'The corporation holds them rather than earning them, so they put no '
     'figure on Schedule 125.'),
    ('The Law Society Filing Is a Different One',
     'The annual report and the annual fee go to the law society on its own '
     'cycle. Neither is a T2, and a T2 does not answer either.'),
    ('Interest on the General Account Does Count',
     'Where the corporation’s own account or a portfolio it holds is '
     'credited with interest or a dividend, that is income to it and the year '
     'becomes an ordinary return.'),
  ],
  'chk_yes': [
    'No account for fees was issued by the corporation during the year',
    'No contingency file in its name settled or was paid out',
    'No referral fee or fee split was received by it',
    'No interest or dividend was credited to anything it owns',
    'Nothing left it as salary, dividend or shareholder draw',
  ],
  'chk_no': [
    'An account went out, even for work docketed in an earlier year',
    'A fee was drawn from trust into the general account',
    'A referral fee arrived from another firm',
    'Interest was credited on the corporation’s own general account',
    'The practice, its open files or its goodwill changed hands for value',
  ],
  'chk_both': [
    'One T2 for every tax year that ends while the corporation exists',
    'A separate T183CORP authorisation for each of those years',
    'Schedule 50, wherever a 10% holding exists',
    'The law society annual report and fee, dealt with on their own cycle',
    'Trust records and client files kept for as long as the law society '
    'requires',
  ],

  'why_h': 'Why Inactive Law Professional Corporations Use This Service',
  'why': [
    ('Written for the Years Off the Roll',
     'In-house, on an appointment, non-practising, or no longer taking '
     'retainers. Those are the years this fee is for.'),
    ('The Fee Test Runs Before the Charge',
     'Each year is checked against accounts issued and against interest or '
     'dividends inside the corporation before it is treated as nil.'),
    ('One Price, One Year',
     'A year with no account issued costs $300.00 plus HST per tax year, '
     'whether it is the only outstanding one or the fourth in a row.'),
    ('Years With Fees Are Handled Elsewhere',
     'Where a settlement, a referral fee or an account appears, that year is '
     'prepared as an ordinary corporate return at the higher fee.'),
  ],
  'strip': [
    ('The Duty Follows the Entity',
     'It attaches to the corporation on the register, not to whether anyone '
     'is practising through it.'),
    ('Earliest Year First',
     'Returns go across in date order so every opening balance matches the '
     'year that closed before it.'),
    ('Nothing Goes in the Post',
     'The signing package opens in an access-controlled portal, so no part of '
     'this needs printing, scanning or a courier.'),
  ],

  'svc_h': 'What an Inactive Law Professional Corporation Usually Needs Next',
  'proc_h': 'How an Inactive Law Professional Corporation Files',
  'proc_lede': 'Four steps, taken from the filing form, starting with the '
               'test that decides the year.',
  'proc_note': 'Counsel generally finish this in one sitting:',
  'steps': [
    ('Check What the Corporation Billed',
     'Accounts issued, contingency fees received, referral fees and interest '
     'credited to its accounts are all measured before a year is called '
     'nil.'),
    ('Match the Year End to the Agency Record',
     'A law corporation often runs a year end that is not December 31. It has '
     'to agree with what the Agency holds or the transmission is rejected.'),
    ('Build the Return',
     'Schedules 100, 125, 141 and 50 are prepared for the year, with '
     'Schedule 24 added where this is the corporation’s first T2.'),
    ('Authorise Each Year and Transmit',
     'One T183CORP covers one year, so the whole set is authorised in a '
     'single sitting. The returns are then transmitted and the Agency '
     'confirmation follows by email inside 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for an Inactive Law Professional '
             'Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Nil T2 filing is $300.00 plus HST per tax year. That covers the T2 '
    'itself, the GIFI schedules where they are required, Schedule 50, '
    'Schedule 24 on a first return, the T183CORP package with secure '
    'e-signing, CPA review before anything is sent, electronic transmission '
    'by a registered EFILE electronic filer, one corrected transmission where '
    'the Agency rejects the first, and the CRA confirmation emailed within 3 '
    'business days. A year in which the corporation billed a fee or earned '
    'investment income is $350.00 plus HST per year at gondaliyacpa.ca.'),

  'geo_h': 'Law Corporation Filing Across Canada',
  'cta_h': 'File the Years Off the Roll and Keep the Entity in Order',

  'faq': [
   ('I moved in-house and stopped billing. Does the corporation still file?',
    'Yes. It is a separate taxpayer and keeps producing tax years for as long '
    'as it is in existence. What an employer pays you is yours rather than '
    'the corporation’s, so it neither makes the corporate year active '
    'nor excuses the return.'),
   ('Does money in my trust account make the year active?',
    'No. Trust funds are the clients’ and the corporation only holds '
    'them. What would make the year active is a fee drawn out of trust into '
    'the general account, because at that point the corporation has billed.'),
   ('A contingency file settled three years after I closed. Which year?',
    'The year the fee was received by the corporation. That year is prepared '
    'as an ordinary return at $350.00 plus HST per year at gondaliyacpa.ca, '
    'and the years on either side of it can still be nil.'),
   ('I am on non-practising status. Is the corporation nil?',
    'It can be, provided it issued no account and nothing it owns was '
    'credited with interest or a dividend. Your status governs practice; the '
    'corporation’s filing duty runs on its own.'),
   ('Can the law society annual report stand in for the T2?',
    'No. They go to different bodies on different cycles, and neither is '
    'accepted in place of the other.'),
   ('A referral fee came in from another firm. Does that end the nil year?',
    'For that year, yes. A referral fee received by the corporation is income '
    'to it, which puts a figure on Schedule 125 and makes the return an '
    'ordinary one.'),
   ('I still practise, but as an employee of a firm. Is my corporation nil?',
    'It can be. Where the firm paid you personally and the corporation issued '
    'no account, nothing was earned inside it. The test is whose name the '
    'account went out under.'),
   ('Can several outstanding years be filed together?',
    'Yes. Each is its own T2 with its own T183CORP at $300.00 plus HST per '
    'tax year, and the set goes across from the earliest year forward.'),
   ('I want to dissolve the corporation. Can the missing years be skipped?',
    'No. They still have to be filed, and a final return falls due six months '
    'after the dissolution date. No clearance certificate is issued while a '
    'year is outstanding.'),
   ('Who signs the T183CORP when I am the only shareholder and director?',
    'You sign it in that capacity, once for each tax year in the set. No '
    'second signatory is needed where you are the only officer.'),
  ],
 },

 'dental-professional-corporations': {
  'name':   'Dental Professional Corporations',
  'short':  'dental professional corporation',
  'plural': 'dental professional corporations',
  'kw':     'nil t2 for dentistry professional corporation',
  'title':  'Dental Professional Corporation Nil T2 | Quiet Years',
  'desc':   'A dental professional corporation files for every tax year it '
            'exists, including a year it treated nobody. What makes such a '
            'year nil, and what ends it.',

  'h1':   'Nil T2 Filing for Dental Professional Corporations',
  'lede': 'A year in which the corporation treated nobody is still a tax '
          'year. Where nothing was billed through it and nothing it holds '
          'earned, the return is $300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Dental Professional Corporations',
  'intro': (
    'A dental corporation can stop treating and carry on existing. The '
    'certificate of authorization is held, the operatory may be packed up or '
    'standing idle, and the fiscal year end keeps arriving with a return '
    'behind it. Those years are $300.00 plus HST per tax year.',
    'Whether you took a year out, moved to associating at someone else’s '
    'clinic, closed on retirement, or sold the practice and kept the '
    'corporation, the year is tested against treatment billed through it, '
    'instalments still arriving on long treatment plans, plan and insurer '
    'payments, and anything the corporation holds that earns. The return is '
    'prepared with Schedules 100, 125, 141 and 50 and transmitted '
    'electronically. A year with any of those in it goes to the full '
    'service.'),

  'notnil_h': 'What an Unfiled Year Costs a Dental Professional Corporation',
  'notnil_boxes': [
  ('A Chair That Does Not Turn Still Files',
     'Treating nobody changes what the return says. It does not remove the '
     'return or stop the tax years arriving.'),
    ('Whatever Is Held Inside Is Exposed',
     'A corporation holding retained earnings or sale money is the one '
     'nobody wants questions about years later.'),
    ('The Agency Can Put a Date On It',
     'A written demand converts an open obligation into one with a stated '
     'deadline.'),
    ('The Wind-Up Stalls Without Them',
     'No clearance certificate is issued while a year is missing, so the '
     'money cannot be taken out and the corporation closed.'),
  ],
  'notnil_text': (
    'The corporation is normally kept on purpose: to hold what is in it, to '
    'keep the option of practising through it again, or because dissolving it '
    'was never got round to. Each of those reasons produces tax years, and '
    'each of those years is owed a return.',
    'A year the corporation treated nobody and earned nothing is $300.00 plus '
    'HST per tax year. Where several are outstanding they are prepared '
    'together and filed in the order they arose.'),

  'sched_h': 'Which T2 Schedules a Dental Professional Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Retained earnings from practising years, share capital and any balance '
     'owing to a shareholder keep the balance sheet populated long after the '
     'last appointment.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Shows nil treatment income and nil practice expenses for a year in '
     'which nothing was billed.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Filed alongside the two GIFI schedules and states on what basis the '
     'figures were put together.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Each holder of 10% or more appears, including a spouse or adult child '
     'holding non-voting shares issued while the practice was running.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Filed with the corporation’s very first T2 and not again '
     'afterwards.'),
    ('Schedule 8', 'Capital cost allowance', 'While equipment is still owned',
     'Chairs, an imaging unit, sterilisation equipment and leasehold '
     'improvements stay on the schedule until they are sold with the practice '
     'or written off.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, read against a dental corporation '
                'that treated nobody during the year. Reviewed '
                '20 November 2026.',
  'sched_boxes': [
    ('A Long Treatment Plan Can Pay Late',
     'Orthodontic and implant cases are often paid by instalment. An '
     'instalment arriving after the practice closed is income in the year it '
     'is received.'),
    ('Proceeds That Earn End the Nil Year',
     'Sale money left in a corporate account or investment pays interest or '
     'dividends, and either one puts a figure on Schedule 125.'),
    ('The College Registration Is Its Own Matter',
     'Registration and the certificate of authorization renew with the '
     'regulator on its own cycle. The T2 has no bearing on either.'),
  ],
  'chk_yes': [
    'No treatment was billed through the corporation in the year',
    'No instalment on an earlier treatment plan was received by it',
    'No payment arrived from a public or insurance plan',
    'Nothing it holds paid interest, dividends or a gain',
    'No part of the practice or its equipment was sold during the year',
  ],
  'chk_no': [
    'An instalment on an orthodontic or implant case came in',
    'A plan or insurer paid for treatment delivered earlier',
    'The proceeds of sale earned interest or dividends inside it',
    'Equipment, goodwill or the patient records were sold or transferred',
    'A shareholder was paid salary or a dividend out of it',
  ],
  'chk_both': [
    'A return for each year end that falls while the corporation exists',
    'A signing officer’s authorisation attached to each one',
    'Shareholder details wherever a tenth of the shares is held',
    'Regulator registration, renewed quite separately from any of this',
    'Clearance, which is what finally lets the corporation close',
  ],

  'why_h': 'Why Dental Professional Corporations Use This Service',
  'why': [
    ('Built for the Years Without Patients',
     'A year out, a year associating elsewhere, or the years after the '
     'practice closed. Those are the ones this fee is written for.'),
    ('What the Corporation Holds Is Checked First',
     'Interest or dividends on money kept inside it is the usual reason one '
     'of these years turns out not to be nil, so it is tested before '
     'anything is charged.'),
    ('A Fixed Amount Per Year',
     'Each quiet year is $300.00 plus HST per tax year, however far back the '
     'chairs stopped turning.'),
    ('Earning Years Go to the Full Return',
     'A year with an instalment or investment income in it is prepared as an '
     'ordinary corporate return at the higher fee.'),
  ],
  'strip': [
    ('Quiet Is Not Closed',
     'A corporation that treats nobody is still a corporation with a year '
     'end.'),
    ('Earliest Year Leads the Set',
     'Balances only line up down the run if the returns go in that way.'),
    ('No Chair Time Lost',
     'The filing form and the signing portal between them are the whole '
     'engagement.'),
  ],

  'svc_h': 'What a Dental Professional Corporation Usually Needs Next',
  'proc_h': 'How a Dental Professional Corporation Files',
  'proc_lede': 'Four steps from the filing form, with the income test ahead '
               'of everything else.',
  'proc_note': 'Most of this is answered from one set of statements:',
  'steps': [
    ('Put the Year Through the Income Test',
     'Treatment billed, late instalments, plan and insurer payments and '
     'whatever the corporation holds are each checked before the year is '
     'called nil.'),
    ('Settle the Fiscal Year End',
     'Dental corporations often keep a year end set years ago. It must agree '
     'with the Agency record for the return to go through.'),
    ('Prepare the Return',
     'The T2 carries Schedules 100, 125, 141 and 50, with Schedule 24 where '
     'it is the first one and Schedule 8 while equipment is still owned.'),
    ('Authorise Each One, Then File',
     'Every year in the set carries its own T183CORP. The returns go across '
     'together and the Agency confirms by email inside 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Dental Professional Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Every quiet year is charged the same: $300.00 plus HST per tax year. '
    'Sitting behind that are the T2, the GIFI schedules where required, '
    'Schedule 50, Schedule 24 on a first '
    'return, the T183CORP package with secure e-signing, CPA review before '
    'transmission, electronic transmission by a registered EFILE electronic '
    'filer, one corrected transmission where the Agency rejects the first, '
    'and the CRA confirmation emailed within 3 business days. A year with '
    'treatment income, a late instalment or investment income in it is '
    '$350.00 plus HST per year at gondaliyacpa.ca.'),

  'geo_h': 'Dental Corporation Filing Across Canada',
  'cta_h': 'File the Years the Chairs Stood Still',

  'faq': [
   ('I treated nobody through the corporation last year. Does it still file?',
    'Yes, for every year it continues to exist. Stopping treatment changes '
    'what the return reports, and the returns run until the corporation is '
    'dissolved and a clearance certificate is issued.'),
   ('There is money sitting in the corporation. Is the year nil?',
    'Only if it earned nothing. Cash in a chequing account that pays no '
    'interest leaves the year nil. The moment it is in anything paying '
    'interest or dividends, the year is an ordinary return at $350.00 plus '
    'HST per year at gondaliyacpa.ca.'),
   ('An orthodontic instalment arrived after I closed. Which year does it hit?',
    'The year it was received. That one year becomes an ordinary return and '
    'the quiet years around it are unaffected.'),
   ('I work as an associate now and bill through the clinic. Am I nil?',
    'The corporation can be, where the clinic pays you personally and nothing '
    'goes through it. What matters is which entity was paid for the '
    'treatment.'),
   ('Does my college registration have anything to do with the T2?',
    'No. Registration and the certificate of authorization are handled by the '
    'regulator on its own cycle, and neither replaces a corporate return.'),
   ('My spouse holds non-voting shares from when the practice ran. Does that matter?',
    'It matters on Schedule 50, where every holding of 10% or more is listed. '
    'Holding the shares is not activity; being paid during the year would be.'),
   ('The buyer still owes me on a promissory note. Is that income?',
    'The principal repayments are not. Interest charged on the note is, and '
    'interest received in a year makes that year an ordinary return.'),
   ('Can the equipment stay on the books if the practice is gone?',
    'It can, and Schedule 8 keeps reporting it until it is sold or written '
    'off. Owning it does not make the year active; selling it does.'),
   ('How far back can the outstanding years be filed?',
    'As far back as they go. Each is its own T2 and T183CORP at $300.00 plus '
    'HST per tax year, prepared together and filed from the earliest.'),
   ('I want to take what is in it out and close the corporation. What first?',
    'The outstanding returns. A clearance certificate will not be issued '
    'while a year is unfiled, and the final T2 is due six months after the '
    'dissolution date.'),
  ],
 },

 'landscaping-corporations': {
  'name':   'Landscaping Corporations',
  'short':  'landscaping corporation',
  'plural': 'landscaping corporations',
  'kw':     'nil t2 for landscaping corporation',
  'title':  'Landscaping Corporation Nil T2 | Years With No Contracts',
  'desc':   'A landscaping corporation with no contracts in a year still '
            'files a T2. Why selling the mowers or the trailer ends the nil '
            'year, and what the filing costs.',

  'h1':   'Nil T2 Filing for Landscaping Corporations',
  'lede': 'Mowers in a locked trailer earn nothing, and the corporation that '
          'owns them keeps reaching year ends anyway. Where no job was '
          'invoiced and nothing was sold, that year costs $300.00 plus HST '
          'per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Landscaping Corporations',
  'intro': (
    'A landscaping corporation that stops taking work does not stop having '
    'tax years. The trailer is parked, the maintenance contracts were not '
    'renewed, nobody was invoiced, and the fiscal year end still arrives with '
    'a return behind it. Those years are $300.00 plus HST per tax year.',
    'Whether the crew was let go, the condo and municipal contracts went to '
    'someone else, the work moved to a new corporation, or you are doing the '
    'odd job in your own name instead, the year is tested against what the '
    'corporation invoiced and against any equipment it sold. The return is '
    'prepared with Schedules 100, 125, 141 and 50 and transmitted '
    'electronically. A year with an invoice or a sale in it goes to the full '
    'service.'),

  'notnil_h': 'What an Unfiled Year Costs a Landscaping Corporation',
  'notnil_boxes': [
    ('An Empty Order Book Is Still a Year',
     'What the return reports changes. That one is owed does not.'),
    ('A Demand Brings a Deadline With It',
     'Until one is issued the filing has no date attached. Afterwards it '
     'does, and the date is the Agency’s to pick.'),
    ('Bidding Again Needs a Clean Record',
     'Property managers and municipalities ask for the corporate standing '
     'before awarding work, and a filing gap shows up there.'),
    ('The Equipment Is Still on the Books',
     'A trailer, a mower fleet and a truck sit on the schedule whether or not '
     'they were used, and they have to be accounted for eventually.'),
  ],
  'notnil_text': (
    'The corporation is usually kept because the equipment is in it, or '
    'because the plan is to take work again when it suits. Both of those '
    'produce tax years, and the gap is what surfaces when the equipment is '
    'finally sold or the corporation wound up.',
    'Each of those years costs $300.00 plus HST per tax year. They are worked '
    'from the oldest forward, because the equipment values closing one return '
    'are the values that open the next.'),

  'sched_h': 'Which T2 Schedules a Landscaping Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'The truck, trailer, mowers and any amount still owing to a shareholder '
     'keep the balance sheet occupied through a year with no work.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Zero on both sides for a year in which no contract was billed and '
     'nothing was claimed against one.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Sits with Schedules 100 and 125 and sets out how the figures were '
     'arrived at and by whom.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Names anyone at 10% or more, usually the one or two owners who were on '
     'the crew themselves.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Goes in with the very first T2 and never afterwards.'),
    ('Schedule 8', 'Capital cost allowance', 'While the equipment is owned',
     'Mowers, blowers, a trailer and a truck remain depreciable property '
     'until they are sold or taken out, used or not.'),
  ],
  'sched_note': 'Source: the Canada Revenue Agency’s schedule '
                'requirements for a T2 return, applied here to a landscaping '
                'corporation that raised no invoice during the year. '
                'Reviewed 20 November 2026.',
  'sched_boxes': [
    ('Selling the Equipment Ends the Nil Year',
     'A trailer or a mower sold is a disposition, reported whether it made '
     'money or lost it, and that puts the year into an ordinary return.'),
    ('Work Done in Your Own Name Is Personal',
     'Where a customer paid you rather than the corporation, the income is '
     'yours to report and the corporate year can still be nil.'),
    ('Plant Stock on Hand Is Not Revenue',
     'Nursery material and materials left in the yard sit on Schedule 100 '
     'until they are used on a job or sold.'),
  ],
  'chk_yes': [
    'No contract or job was invoiced by the corporation in the year',
    'No maintenance or seasonal retainer was billed by it',
    'No piece of equipment or vehicle of its was sold',
    'No account of the corporation was credited with interest',
    'No money left it for an owner, as pay or as a dividend',
  ],
  'chk_no': [
    'An invoice went out, even for a job finished the year before',
    'A mower, trailer or truck was sold or traded in',
    'A retainer or deposit was applied to work in the year',
    'Interest was credited on an account the corporation holds',
    'A customer paid the corporation for materials it had bought',
  ],
  'chk_both': [
    'The return itself, once for every year end the corporation reaches',
    'Authorisation to transmit it, on its own T183CORP',
    'A shareholder listing wherever someone holds a tenth of the shares',
    'The registry filing, which runs on its own calendar',
    'A clearance certificate, before the trailer and mowers come out',
  ],

  'why_h': 'Why Landscaping Corporations Use This Service',
  'why': [
    ('Written for the Year the Trailer Stayed Parked',
     'A year with no contracts, a year the work moved elsewhere, or a year '
     'you worked in your own name. Those are what this fee covers.'),
    ('Dispositions Come Up First',
     'More of these years fail on a mower or a trailer having been sold than '
     'on anything else, which is why that question is asked before a price '
     'is quoted.'),
    ('The Same Price Each Quiet Year',
     'A year with no invoices is $300.00 plus HST per tax year, whether one '
     'year is outstanding or five.'),
    ('Invoicing Years Are Quoted Properly',
     'A year with contract revenue in it is prepared as an ordinary '
     'corporate return rather than squeezed into a nil filing.'),
  ],
  'strip': [
    ('Parked Equipment, Live Obligation',
     'The trailer sitting still has no bearing on the year end arriving.'),
    ('In Date Order, Always',
     'Each return opens on the balances the one before it closed with.'),
    ('From the Truck, If Need Be',
     'Authorising a year takes a phone and a portal, not an office.'),
  ],

  'svc_h': 'What a Landscaping Corporation Usually Needs Next',
  'proc_h': 'How a Landscaping Corporation Files a Nil Year',
  'proc_lede': 'The filing form asks four things, and the first one decides '
               'whether the year qualifies at all.',
  'proc_note': 'One year of bank statements usually settles it:',
  'steps': [
    ('Check What Was Invoiced and What Was Sold',
     'Contracts billed, deposits applied and any equipment disposed of are '
     'all measured before the year is treated as nil.'),
    ('Separate the Corporation From the Person',
     'Jobs paid to you personally are reported on your own return, which can '
     'leave the corporate year with nothing in it.'),
    ('Build Out the T2',
     'Schedules 100, 125 and 141 carry the figures, Schedule 50 the '
     'ownership, Schedule 24 if this is the first return, and Schedule 8 for '
     'as long as the equipment is on the books.'),
    ('Get It Authorised and Away',
     'Nothing transmits without a T183CORP behind it. Once the run is '
     'signed off the returns go together, and confirmation lands by email '
     'inside 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Landscaping Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Charged by the year end rather than the hour: $300.00 plus HST per tax '
    'year, for a year holding neither an invoice nor a disposition. Included '
    'are the T2, the GIFI schedules where required, '
    'Schedule 50, Schedule 24 on a first return, the T183CORP package with '
    'secure e-signing, CPA review before transmission, electronic '
    'transmission by a registered EFILE electronic filer, one corrected '
    'transmission where the Agency rejects the first, and the CRA '
    'confirmation emailed within 3 business days. Where contract revenue or '
    'a disposition turns up, that year is an ordinary corporate return '
    'instead, at $350.00 plus HST per year at gondaliyacpa.ca.'),

  'geo_h': 'Landscaping Corporation Filing Across Canada',
  'cta_h': 'File the Years With No Contracts in Them',

  'faq': [
   ('No contracts came in all year. Is a return still due?',
    'It is. A corporation produces a tax year for as long as it stays '
    'registered, and a year with no work goes in showing no revenue rather '
    'than being left out.'),
   ('I sold the trailer during the year. Is it still nil?',
    'No. A sale is a disposition and goes on the return whether it produced '
    'a gain or a loss, which makes that year an ordinary T2 at $350.00 plus '
    'HST per year at gondaliyacpa.ca.'),
   ('I did a few jobs for cash in my own name. Does that affect the corporation?',
    'Not the corporate year, where the customers paid you rather than the '
    'corporation. That income belongs on your personal return instead.'),
   ('An invoice for last autumn’s work was paid in the new year. Which year?',
    'The year the corporation invoiced and earned it is normally the year it '
    'belongs to. Either way, a year with that invoice in it is not nil.'),
   ('Does idle machinery have to come out of the corporation?',
    'Not at all. It carries on down Schedule 8 at its existing cost for as '
    'long as the corporation owns it, with no effect on whether the year was '
    'nil. Moving it out is what has an effect.'),
   ('The crew was laid off but the payroll account is still open. Does that matter?',
    'Not for whether the T2 is nil, but an open payroll account keeps '
    'producing its own filing obligations alongside the corporate return.'),
   ('We moved the work into a new corporation. Does the old one still file?',
    'Yes, until it is dissolved. Moving the business does not end the old '
    'corporation’s tax years, and anything transferred between them is '
    'reportable in the year it moved.'),
   ('Four years were never filed. Can they go in together?',
    'Yes. Each is its own T2 with its own T183CORP at $300.00 plus HST per '
    'tax year, prepared as a set and transmitted from the oldest.'),
   ('Is the registry annual return the same thing as the T2?',
    'No. The registry filing keeps the corporation in good standing and the '
    'T2 reports its tax year. Both are owed and neither covers the other.'),
   ('What has to happen before the corporation can be wound up?',
    'Every outstanding year goes in, and a final return follows six months '
    'after the dissolution date. Any machinery still owned is treated as '
    'disposed of on the way out, which lands in the year it leaves.'),
  ],
 },

 'staffing-agency-corporations': {
  'name':   'Staffing Agency Corporations',
  'short':  'staffing agency corporation',
  'plural': 'staffing agency corporations',
  'kw':     'nil t2 for staffing agency corporation',
  'title':  'Staffing Agency Corporation Nil T2 | No-Placement Years',
  'desc':   'A staffing corporation with no placements in a year still files '
            'a T2. Why an open payroll account is a separate problem, and '
            'what the nil filing costs.',

  'h1':   'Nil T2 Filing for Staffing Agency Corporations',
  'lede': 'There are no assets to prompt anyone and no crew to pay, but the '
          'year end still arrives. Where no client was invoiced and nothing '
          'inside the corporation earned, the return is $300.00 plus HST per '
          'tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Staffing Agency Corporations',
  'intro': (
    'A staffing corporation has almost nothing in it once the placements '
    'stop. No crew, no equipment, no inventory, and a margin business with '
    'nobody on assignment produces no revenue at all. The tax year still '
    'arrives, and the return behind it is $300.00 plus HST per tax year.',
    'Whether the client list went quiet, the contract-staffing book was wound '
    'down, the recruiters left, or you moved to working as an employee '
    'yourself, the year is tested against client invoices, permanent '
    'placement fees arriving late, and anything retained profit inside the '
    'corporation earned. The return is prepared with Schedules 100, 125, 141 '
    'and 50 and transmitted electronically. A year with a fee in it goes to '
    'the full service.'),

  'notnil_h': 'What an Unfiled Year Costs a Staffing Agency Corporation',
  'notnil_boxes': [
    ('Nobody Placed, Return Still Owed',
     'An empty desk decides the figures in the return. It does not decide '
     'whether there is one.'),
    ('The Payroll Account Is a Separate Trail',
     'An agency that ran payroll usually left the account open, and that '
     'account keeps generating obligations of its own next to the T2.'),
    ('A Demand Names the Day',
     'Left alone the filing has no date on it. A written demand supplies '
     'one, chosen by the Agency rather than by you.'),
    ('Clients Check Standing Before Signing',
     'A master services agreement or a vendor onboarding pack asks for '
     'corporate standing, and an unfiled year shows there.'),
  ],
  'notnil_text': (
    'These corporations are cheap to keep and easy to forget, because there '
    'are no assets to prompt anyone. That is exactly why the unfiled years '
    'accumulate, and why they are usually found during a vendor onboarding '
    'or a wind-up rather than at filing time.',
    'Put a figure on it and each of those years is $300.00 plus HST per tax '
    'year. The retained earnings only reconcile if the set is transmitted '
    'oldest first, so that is how it is done.'),

  'sched_h': 'Which T2 Schedules a Staffing Agency Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Retained profit from the trading years, share capital and any balance '
     'owing to a shareholder keep the balance sheet populated even with no '
     'assets to speak of.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Reports nil placement revenue and nil wage cost for a year in which '
     'nobody was on assignment.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Goes with the two GIFI schedules and states who assembled the figures '
     'and on what basis.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Every holding of 10% or more appears, including a co-founder who has '
     'long since stopped working in the business.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Filed with the corporation’s first T2, covering the stub period '
     'from incorporation to its first year end.'),
    ('Schedule 8', 'Capital cost allowance', 'Only where assets are held',
     'An agency with nothing but laptops and a subscription stack may have '
     'no depreciable property left to report at all.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, read against a staffing corporation '
                'that placed nobody during the year. Reviewed '
                '20 November 2026.',
  'sched_boxes': [
    ('A Late Placement Fee Lands in Its Own Year',
     'A permanent placement invoiced last year and paid this year still makes '
     'a year active. Which year depends on when the corporation earned it.'),
    ('Nil Payroll Remittances Are Not the T2',
     'An open payroll account can owe nil remittances and information returns '
     'in a year the corporation itself has no income. Those are separate '
     'filings from the T2.'),
    ('A Credited-Back Placement Reduces Revenue',
     'A hire that did not stick and was credited back comes off revenue in '
     'the year of the credit. It does not turn that year into a nil one.'),
  ],
  'chk_yes': [
    'Not one client invoice was raised by the corporation all year',
    'No permanent placement fee came in, for this year or an earlier one',
    'Nobody drew wages or assignment pay through its payroll',
    'Retained profit inside it was credited with neither interest nor a '
    'dividend',
    'Not a dollar went out to an owner, as pay or as a dividend',
  ],
  'chk_no': [
    'A client paid a placement or margin invoice in the year',
    'A permanent placement fee arrived for a hire made earlier',
    'Wages or assignment pay went out through its payroll',
    'Interest was credited on retained profit held inside it',
    'A client list, contract or goodwill was sold or transferred',
  ],
  'chk_both': [
    'Every year end the corporation reaches produces a return to file',
    'Each of those returns waits on a T183CORP before it can go',
    'Anyone at a tenth of the shares or more is named on Schedule 50',
    'Payroll and sales tax accounts keep their own obligations running',
    'Dissolution waits on a clearance certificate, which waits on the years',
  ],

  'why_h': 'Why Staffing Agency Corporations Use This Service',
  'why': [
    ('Built for the Year With Nobody on Assignment',
     'A quiet client list, a wound-down contract book, or a year you worked '
     'as an employee instead. Those are the years this fee covers.'),
    ('Late Placement Fees Are Checked First',
     'A fee arriving after the work stopped is the usual reason one of these '
     'years is not nil, so it is tested before anything is charged.'),
    ('One Amount Per Quiet Year',
     'A year with no client invoices is $300.00 plus HST per tax year, '
     'however long the run of unfiled years.'),
    ('Trading Years Go to the Full Return',
     'A year with placement revenue in it is prepared as an ordinary '
     'corporate return at the higher fee.'),
  ],
  'strip': [
    ('A Margin Business Owns Nothing',
     'Which is no help at all: the filing follows the entity, not its '
     'assets.'),
    ('Oldest to Newest',
     'Retained earnings only reconcile if the years go in the order they '
     'happened.'),
    ('One Sitting, Every Year',
     'The whole run of authorisations can be dealt with in a single '
     'session.'),
  ],

  'svc_h': 'What a Staffing Agency Corporation Usually Needs Next',
  'proc_h': 'How a Staffing Agency Corporation Files',
  'proc_lede': 'Four steps from the filing form, starting with what the '
               'clients paid.',
  'proc_note': 'The first step is usually answered from one bank feed:',
  'steps': [
    ('Check What Clients Paid It',
     'Margin invoices, permanent placement fees, credits and anything '
     'retained profit earned are all measured before the year is called '
     'nil.'),
    ('Deal With the Payroll Account Separately',
     'An open payroll account is noted so its own obligations are not '
     'mistaken for the corporate return, which stays nil either way.'),
    ('Prepare the Return',
     'Schedules 100, 125, 141 and 50 for the year, with Schedule 24 where '
     'this is the first return.'),
    ('Authorise the Run and Send It',
     'Each year gets its own T183CORP, the set is transmitted, and the '
     'Agency confirms by email inside 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Staffing Agency Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'One year end, one fee: $300.00 plus HST per tax year for a year with no '
    'client invoice in it. What that buys is the T2, the GIFI schedules '
    'where required, Schedule 50, '
    'Schedule 24 on a first return, the T183CORP package with secure '
    'e-signing, CPA review before transmission, electronic transmission by a '
    'registered EFILE electronic filer, one corrected transmission where the '
    'Agency rejects the first, and the CRA confirmation emailed within 3 '
    'business days. A year with placement revenue or investment income in it '
    'is $350.00 plus HST per year at gondaliyacpa.ca.'),

  'geo_h': 'Staffing Corporation Filing Across Canada',
  'cta_h': 'File the Years With Nobody Placed',

  'faq': [
   ('Nobody was placed in the whole year. Is there still a return?',
    'There is. The corporation keeps reaching year ends while it stays in '
    'existence, and the return for an empty year reports no revenue rather '
    'than being left out.'),
   ('A placement fee was invoiced last year and paid this year. Which year?',
    'The year the corporation earned it is normally the year it belongs in. '
    'What is certain is that a year carrying that fee is not nil.'),
   ('Our payroll account is still open. Does that stop the T2 being nil?',
    'No. The corporate return can still be nil while the payroll account '
    'owes nil remittances or information returns. They are separate filings '
    'to separate programs.'),
   ('I took a salaried recruiting job. Does the corporation keep filing?',
    'Yes, until it is dissolved. Your employment income is personal and has '
    'no effect on whether the corporate year is nil.'),
   ('There is retained profit in the corporation. Is the year still nil?',
    'Only where it earned nothing. Cash that pays no interest leaves the '
    'year nil; interest or dividends on it make the year an ordinary return '
    'at $350.00 plus HST per year at gondaliyacpa.ca.'),
   ('A client credited back a placement that did not work out. What happens?',
    'The credit reduces revenue in the year it was given. It does not turn '
    'that year into a nil year, because there was revenue to reduce.'),
   ('We sold the client list to another agency. Is that year nil?',
    'No. Selling a client list or goodwill is a disposition and is reported '
    'in the year it happened, which makes that year a full return.'),
   ('Nobody is left in the company but me. Who signs?',
    'You do, as the authorised signing officer, once for each tax year. '
    'Several years can be signed in one sitting.'),
   ('Five years were never filed. Can they all go in now?',
    'Yes. Each is a separate T2 with its own T183CORP at $300.00 plus HST '
    'per tax year, prepared together and filed from the earliest forward.'),
   ('We want to close the corporation. What has to happen first?',
    'The outstanding returns, then the final T2 within six months of the '
    'dissolution date. No clearance certificate is issued while a year '
    'remains unfiled.'),
  ],
 },

 'hair-salon-corporations': {
  'name':   'Hair Salon Corporations',
  'short':  'hair salon corporation',
  'plural': 'hair salon corporations',
  'kw':     'nil t2 for hair salon corporation',
  'title':  'Hair Salon Corporation Nil T2 | Years After Closing',
  'desc':   'A salon corporation files for every tax year it exists. Why '
            'chair rent ends the nil year, where outstanding gift '
            'certificates sit, and what the filing costs.',

  'h1':   'Nil T2 Filing for Hair Salon Corporations',
  'lede': 'A year with the doors shut is still a tax year. Where no service '
          'was rung through and no chair was rented out, the return is '
          '$300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Hair Salon Corporations',
  'intro': (
    'A salon closes faster than its corporation does. The lease ends or is '
    'assigned, the stylists move on, the chairs and basins go into storage or '
    'to a buyer, and the corporation stays on the register with a year end '
    'that keeps arriving. Those years are $300.00 plus HST per tax year.',
    'Whether the shop closed for good, the lease was given up, the business '
    'moved into a new corporation, or you now rent a chair somewhere else in '
    'your own name, the year is tested against services rung through the '
    'corporation, retail product sold, rent collected from stylists, and any '
    'equipment disposed of. The return carries Schedules 100, 125, 141 and 50 '
    'and is transmitted electronically. A year with any of those goes to the '
    'full service.'),

  'notnil_h': 'What an Unfiled Year Costs a Hair Salon Corporation',
  'notnil_boxes': [
    ('Doors Shut, Year Ends Anyway',
     'Closing decides what goes in the return. Dissolving is what stops '
     'there being one.'),
    ('A Demand Supplies the Deadline',
     'Before one arrives the filing is overdue with no date attached. After '
     'it, there is a date, and it is not yours to choose.'),
    ('The Sales Tax Account Is Its Own Thread',
     'A salon that charged sales tax usually left that account open, and it '
     'keeps asking for returns beside the T2.'),
    ('Gift Certificates Were Never Settled',
     'Certificates sold and never redeemed sit as a liability, and nobody '
     'wants to work that out years later with no filings to read.'),
  ],
  'notnil_text': (
    'The corporation tends to be kept because the equipment is in it, because '
    'there may be another shop one day, or because closing it properly never '
    'reached the top of the list. Each year it is kept is a tax year.',
    'Those years run at $300.00 plus HST per tax year. A whole run of them '
    'can be dealt with at once, provided they go across in the order the '
    'shop lived through them.'),

  'sched_h': 'Which T2 Schedules a Hair Salon Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Chairs, basins and dryers, retail stock still in boxes, unredeemed gift '
     'certificates and any shareholder balance all sit on the balance sheet.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Reports nil service revenue and nil expenses for a year in which the '
     'till never opened.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Rides along with the two GIFI schedules, naming whoever put the '
     'figures together.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Names every holder of 10% or more, which for a salon is often two '
     'partners who opened it together.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Filed with the first T2 after incorporation and not again.'),
    ('Schedule 8', 'Capital cost allowance', 'While the fit-out is owned',
     'Styling chairs, wash units, dryers and the leasehold improvements stay '
     'depreciable property until they are sold, scrapped or left behind.'),
  ],
  'sched_note': 'Source: the schedule requirements the Canada Revenue Agency '
                'sets for a T2 return, read against a salon corporation '
                'whose till stayed shut for the year. Reviewed '
                '20 November 2026.',
  'sched_boxes': [
    ('Renting Chairs Out Is Income',
     'Where stylists pay the corporation for a chair, that is rent received '
     'and the corporation is not nil for that year. A corporation collecting '
     'chair rent files a full return.'),
    ('Renting a Chair Yourself Is Personal',
     'Where you pay another salon for a chair and are paid directly, the '
     'money is yours to report and the corporate year can be nil.'),
    ('Unredeemed Certificates Are a Liability',
     'A gift certificate sold in an earlier year sits on Schedule 100 until '
     'it is redeemed or written off. Carrying it does not make the year '
     'active.'),
  ],
  'chk_yes': [
    'No service was rung through the corporation during the year',
    'No retail product was sold by it',
    'No stylist or tenant paid it for the use of a chair or room',
    'No chair, dryer or fixture of its was sold',
    'Nothing it holds was credited with interest or a dividend',
  ],
  'chk_no': [
    'A stylist paid the corporation chair rent for any part of the year',
    'A gift certificate was redeemed for a service in the year',
    'Retail stock was sold off, in the shop or online',
    'The fit-out, the equipment or the client list was sold',
    'The lease was assigned for a payment to the corporation',
  ],
  'chk_both': [
    'One return per year end, for as long as the corporation is on the '
    'register',
    'A signature authorising each return before it can be transmitted',
    'A listing of anyone holding a tenth of the shares or more',
    'The sales tax account either filed or properly closed',
    'Clearance first, then the chairs come out and the corporation goes',
  ],

  'why_h': 'Why Hair Salon Corporations Use This Service',
  'why': [
    ('Written for the Years After the Doors Shut',
     'A closed shop, an assigned lease, or a year you worked out of someone '
     'else’s chair. Those are the years this fee covers.'),
    ('Chair Rent Is the First Thing Checked',
     'Rent from a stylist is the most common reason a quiet salon year turns '
     'out not to be nil, so it is tested before anything is charged.'),
    ('One Amount, Each Quiet Year',
     'A year with nothing rung through is $300.00 plus HST per tax year, '
     'however far back the shop closed.'),
    ('Trading Years Are Quoted as Trading Years',
     'A year with service revenue, retail sales or chair rent in it is '
     'prepared as an ordinary corporate return at the higher fee.'),
  ],
  'strip': [
    ('Shut Is Not Struck Off',
     'The doors closing and the corporation ending are different days.'),
    ('In the Order They Happened',
     'Stock and fit-out values only carry through if the years do.'),
    ('No Envelope, No Stamp',
     'Authorising a year happens in a browser.'),
  ],

  'svc_h': 'What a Hair Salon Corporation Usually Needs Next',
  'proc_h': 'How a Hair Salon Corporation Files a Nil Year',
  'proc_lede': 'Four steps from the filing form, with the chair rent and '
               'takings test first.',
  'proc_note': 'The first step rules out most of the doubt:',
  'steps': [
    ('Check the Takings and Any Chair Rent',
     'Service revenue, retail sales, chair or room rent and any equipment '
     'sold are measured before the year is treated as nil.'),
    ('Separate What Was Yours From the Corporation’s',
     'Where you were paid directly for working elsewhere, that is personal '
     'income and the corporate year can still be nil.'),
    ('Prepare the Return',
     'Schedules 100, 125, 141 and 50 for the year, with Schedule 24 on a '
     'first return and Schedule 8 while the fit-out is owned.'),
    ('Authorise and Send',
     'Each year is authorised on its own T183CORP, the returns are '
     'transmitted, and the Agency confirms by email inside 3 business '
     'days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Hair Salon Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Nothing rung through and no chair rent makes the year a $300.00 plus '
    'HST per tax year filing. Against that fee sit the T2, the GIFI '
    'schedules where required, '
    'Schedule 50, Schedule 24 on a first return, the T183CORP package with '
    'secure e-signing, CPA review before transmission, electronic '
    'transmission by a registered EFILE electronic filer, one corrected '
    'transmission where the Agency rejects the first, and the CRA '
    'confirmation emailed within 3 business days. A year with takings, retail '
    'sales or chair rent in it is $350.00 plus HST per year at '
    'gondaliyacpa.ca.'),

  'geo_h': 'Salon Corporation Filing Across Canada',
  'cta_h': 'File the Years Since the Shop Closed',

  'faq': [
   ('The salon closed two years ago. Does the corporation still file?',
    'Yes, for every tax year it continues to exist. Closing the shop ends the '
    'trading, not the corporation, and the returns run until it is '
    'dissolved.'),
   ('I rent chairs to two stylists. Is the corporation nil?',
    'No. Chair rent paid to the corporation is income to it, so it is a '
    'rental corporation for that year and files a full T2 at $350.00 plus '
    'HST per year at gondaliyacpa.ca.'),
   ('I rent a chair at someone else’s salon now. Is my corporation nil?',
    'It can be, where the clients pay you directly and nothing goes through '
    'the corporation. The test is which one was paid.'),
   ('We still have unredeemed gift certificates out there. Does that matter?',
    'Not for whether the year is nil. They sit as a liability on the balance '
    'sheet until redeemed or written off. A certificate redeemed for a '
    'service makes that year active.'),
   ('The chairs and dryers are in storage. Does holding them count?',
    'No. Schedule 8 keeps reporting them while they are owned, and holding '
    'them is not activity. Selling one is.'),
   ('We sold off the leftover retail stock online. Is the year nil?',
    'No. Those are sales by the corporation, however small, and they put a '
    'figure on Schedule 125.'),
   ('The landlord paid us to take the lease back. What is that?',
    'A payment received by the corporation for giving up the lease, which is '
    'reportable in the year it was received and makes that year a full '
    'return.'),
   ('Our sales tax account is still open. Does that make the T2 non-nil?',
    'No. The corporate return can be nil while the sales tax account owes '
    'its own returns. They are separate filings and both have to be dealt '
    'with.'),
   ('Three years were never filed. Can they all go in?',
    'Yes. Each is its own T2 and T183CORP at $300.00 plus HST per tax year, '
    'prepared as a set and filed from the earliest.'),
   ('We want the equipment out and the corporation closed. What order?',
    'Outstanding returns first. Taking the equipment out is a disposition to '
    'report, and no clearance certificate is issued while a year is '
    'missing.'),
  ],
 },

 'gym-corporations': {
  'name':   'Gym Corporations',
  'short':  'gym corporation',
  'plural': 'gym corporations',
  'kw':     'nil t2 for gym corporation',
  'title':  'Gym Corporation Nil T2 | Years After the Doors Closed',
  'desc':   'A gym corporation files for every tax year it exists. Why one '
            'membership still billing ends the nil year, and what the filing '
            'costs per year.',

  'h1':   'Nil T2 Filing for Gym Corporations',
  'lede': 'The thing that catches people out is the billing. One membership '
          'still renewing on its own is revenue, and the year is not nil. '
          'Where the billing truly stopped, the return is $300.00 plus HST '
          'per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Gym Corporations',
  'intro': (
    'A gym can be shut and the corporation still be collecting. Recurring '
    'membership billing has a habit of running on past the closing date, and '
    'any year it ran is a year with revenue in it. Where the billing was '
    'genuinely switched off and nothing else came in, the return is $300.00 '
    'plus HST per tax year.',
    'Whether the lease ended, the location was handed to a new operator, the '
    'business was moved into another corporation, or the equipment went into '
    'storage while you decide, the year is tested against membership and drop-'
    'in revenue, anything a trainer paid for use of the floor, and any '
    'equipment sold off. The return is prepared with Schedules 100, 125, 141 '
    'and 50 and transmitted electronically. A year with revenue in it goes to '
    'the full service.'),

  'notnil_h': 'What an Unfiled Year Costs a Gym Corporation',
  'notnil_boxes': [
    ('The Corporation Outlasts the Location',
     'Losing the premises ends the gym. The corporation goes on producing tax '
     'years until it is dissolved.'),
    ('The Longer the Gap, the Bigger the Catch-Up',
     'Nothing prompts a quiet corporation, so these gaps tend to be found at '
     'four or five years rather than one.'),
    ('Memberships May Still Be Running',
     'Billing that nobody switched off puts revenue in a year everyone '
     'assumed was empty, which is worse than a nil year filed late.'),
    ('Equipment Has to Be Accounted For',
     'Racks, treadmills and the fit-out sit on the schedules until they are '
     'sold or written off, and that reckoning needs the years filed.'),
  ],
  'notnil_text': (
    'Most of these corporations are kept because the equipment is in them, or '
    'because the plan is a second location one day. Either way the year ends '
    'arrive, and the catch-up is usually triggered by selling the racks or '
    'trying to close the company.',
    'Where the year holds nothing, it is $300.00 plus HST per tax year. '
    'Several years can be prepared at once, and they go across oldest first '
    'so each equipment balance opens where the last one closed.'),

  'sched_h': 'Which T2 Schedules a Gym Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Equipment, leasehold improvements, unused memberships still owed and '
     'any shareholder balance are all on the balance sheet in a quiet year.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Nil membership revenue and nil expenses, for a year in which nothing '
     'was billed and nothing claimed.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Attached to the two GIFI schedules; it says who put the figures '
     'together and how.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Anyone holding 10% or more of the shares, which in a gym is often two '
     'or three founding partners.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'On the very first T2 after incorporation, covering the period up to '
     'that first year end.'),
    ('Schedule 8', 'Capital cost allowance', 'While the equipment is held',
     'Racks, cardio machines, mats and the fit-out are depreciable property '
     'until they are sold, scrapped or taken out of the corporation.'),
  ],
  'sched_note': 'Source: the T2 schedule requirements set by the Canada '
                'Revenue Agency, applied to a gym corporation that billed no '
                'member during the tax year. Reviewed 23 November 2026.',
  'sched_boxes': [
    ('One Live Membership Ends It',
     'Recurring billing does not need a staffed gym to keep charging. A '
     'single membership collected in the year puts revenue on Schedule 125.'),
    ('Unused Memberships Are a Liability',
     'Months paid for and never used sit on Schedule 100 as something owed, '
     'not as income, until they are used or written off.'),
    ('Training Income May Be Personal',
     'Where a client paid you directly for a session, that is yours to '
     'report. The corporate year can still be nil.'),
  ],
  'chk_yes': [
    'No membership, drop-in or class fee reached the corporation',
    'No trainer or tenant paid it to use the floor or a room',
    'No merchandise, supplement or drink was sold through it',
    'No piece of equipment belonging to it was sold',
    'No interest or dividend was credited to anything it holds',
  ],
  'chk_no': [
    'A recurring membership charge went through in the year',
    'A trainer paid rent for use of the space',
    'Leftover stock or equipment was sold off',
    'A member was charged a cancellation or freeze fee',
    'The location, its lease or its member list changed hands for value',
  ],
  'chk_both': [
    'File one T2 for each year end that falls while the company exists',
    'Sign a T183CORP for every one of those returns',
    'Report any 10% shareholding on Schedule 50',
    'Keep the registry annual return going on its own schedule',
    'Obtain clearance before the equipment leaves and the company closes',
  ],

  'why_h': 'Why Gym Corporations Use This Service',
  'why': [
    ('Meant for the Post-Closure Years',
     'A shut location, a handed-over lease, equipment in storage: those years '
     'are what this fee is for.'),
    ('The Billing Is Checked Before the Price',
     'Whether any membership was still collecting is settled first, because '
     'it is the most common reason one of these years is not nil.'),
    ('A Set Amount, Year by Year',
     'Each empty year is $300.00 plus HST per tax year. Five of them cost '
     'five times that and nothing more.'),
    ('Collecting Years Are Priced as Such',
     'A year with membership revenue in it is prepared as an ordinary '
     'corporate return rather than filed as nil.'),
  ],
  'strip': [
    ('Closed Premises, Open Obligation',
     'The landlord has the keys. The Agency still expects the return.'),
    ('Sequence Matters',
     'Equipment values only reconcile if the years are filed in order.'),
    ('Signed From Anywhere',
     'The authorisation for each year is handled in a secure portal.'),
  ],

  'svc_h': 'What a Gym Corporation Usually Needs Next',
  'proc_h': 'How a Gym Corporation Files a Nil Year',
  'proc_lede': 'Four steps. The first is a question about the billing, and it '
               'decides everything after it.',
  'proc_note': 'A merchant statement usually answers step one:',
  'steps': [
    ('Confirm the Billing Was Off',
     'Membership runs, drop-in takings, cancellation fees and floor rent are '
     'all checked for the year before it is treated as nil.'),
    ('Account for Anything Sold',
     'Equipment sold or traded is a disposition and belongs in its year, '
     'which rules that year out of the nil price.'),
    ('Assemble the T2',
     'Schedules 100, 125, 141 and 50, plus Schedule 24 on a first return and '
     'Schedule 8 while the equipment is still owned.'),
    ('Authorise, Then Transmit',
     'A T183CORP covers one year. Once the set is authorised the returns go '
     'across and the Agency confirms by email inside 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Gym Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Where the billing was off and nothing was sold, the year costs $300.00 '
    'plus HST per tax year. That figure covers the T2, the GIFI schedules '
    'where required, Schedule 50, Schedule 24 on a first return, the '
    'T183CORP package with secure e-signing, CPA review before transmission, '
    'electronic transmission by a registered EFILE electronic filer, one '
    'corrected transmission where the Agency rejects the first, and the CRA '
    'confirmation emailed within 3 business days. Find a membership run or a '
    'sale in the year and it becomes an ordinary corporate return at $350.00 '
    'plus HST per year at gondaliyacpa.ca.'),

  'geo_h': 'Gym Corporation Filing Across Canada',
  'cta_h': 'File the Years the Lights Were Off',

  'faq': [
   ('The gym closed last year. Is the corporation finished with returns?',
    'Not until it is dissolved. Closing the location ends the business, and '
    'the corporation keeps reaching year ends and owing a return for each '
    'one.'),
   ('Two memberships were still being charged. Does that matter?',
    'It does. Any membership collected in the year is revenue to the '
    'corporation, so that year is an ordinary return at $350.00 plus HST per '
    'year at gondaliyacpa.ca rather than a nil filing.'),
   ('I train a few clients privately now. Does that affect the corporation?',
    'Not where the clients pay you rather than the corporation. That income '
    'is reported on your personal return and the corporate year can be nil.'),
   ('We sold the treadmills and racks. Which year does that land in?',
    'The year of the sale, as a disposition, whether it produced a gain or a '
    'loss. The years before and after can still be nil.'),
   ('People paid for a year of membership they never used. Is that income?',
    'It was income when it was earned, and what is left unused sits on the '
    'balance sheet as an amount owed. Carrying that balance does not make a '
    'later year active.'),
   ('A member was charged a cancellation fee after we closed. Nil or not?',
    'Not nil for that year. A cancellation or freeze fee collected by the '
    'corporation is its revenue, however small the amount.'),
   ('The equipment is in a storage unit we pay for personally. Does that count?',
    'A cost you carried yourself and the corporation did not claim leaves the '
    'corporate year with nothing in it either way.'),
   ('The lease was taken over by another operator. Is the year nil?',
    'Only if nothing was paid to the corporation for it. A payment to assume '
    'the lease, or for the equipment that came with it, is reportable in the '
    'year received.'),
   ('There are five unfiled years. How is that handled?',
    'As a set. Each year is its own T2 and T183CORP at $300.00 plus HST per '
    'tax year, transmitted from the earliest year forward.'),
   ('Can the corporation be dissolved with years outstanding?',
    'No. They go in first, a final return follows six months after the '
    'dissolution date, and no clearance certificate is issued while a year is '
    'missing.'),
  ],
 },

 'daycare-corporations': {
  'name':   'Daycare Corporations',
  'short':  'daycare corporation',
  'plural': 'daycare corporations',
  'kw':     'nil t2 for daycare corporation',
  'title':  'Daycare Corporation Nil T2 | Years With No Children',
  'desc':   'A daycare corporation owes a T2 for every year it exists, '
            'licence or no licence. When a year with no enrolment is nil, and '
            'what funding payments do to it.',

  'h1':   'Nil T2 Filing for Daycare Corporations',
  'lede': 'Holding the licence is not the same as running the centre. In a '
          'year with no children enrolled and no funding received, the '
          'return is $300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Daycare Corporations',
  'intro': (
    'A childcare corporation can sit between operating periods for a long '
    'while. The licence may be held or surrendered, the rooms may be leased '
    'or empty, and the corporation keeps arriving at year ends that each owe '
    'a return. Those years are $300.00 plus HST per tax year.',
    'Whether the centre closed, enrolment never restarted after a move, the '
    'operation was transferred to another corporation, or the licence lapsed '
    'while the premises sat, the year is tested against parent fees, any '
    'government childcare funding received, and anything sold out of the '
    'rooms. The return carries Schedules 100, 125, 141 and 50 and is '
    'transmitted electronically. A year with fees or funding in it goes to '
    'the full service.'),

  'notnil_h': 'What an Unfiled Year Costs a Daycare Corporation',
  'notnil_boxes': [
    ('The Licence and the Return Are Separate',
     'Surrendering a licence stops the childcare. It does nothing at all to '
     'the corporate tax years.'),
    ('A Demand Can Reach Back Years',
     'Where several years are outstanding the Agency can call for all of them '
     'in one written demand.'),
    ('Reopening Means Filing First',
     'A corporation with holes in its filing record is a poor vehicle for a '
     'new licence application or a new lease.'),
    ('Funding Bodies Read the Record',
     'Where public money was involved, the corporate filings tend to be '
     'looked at, and gaps draw questions.'),
  ],
  'notnil_text': (
    'These corporations are often kept deliberately, because the licence took '
    'years to obtain or because another site is being looked for. Each year '
    'of waiting is a tax year with a return behind it.',
    'A year with no enrolment and no funding is $300.00 plus HST per tax '
    'year. Outstanding years are worked as one job and sent from the oldest, '
    'so the balances follow through correctly.'),

  'sched_h': 'Which T2 Schedules a Daycare Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Classroom and playground equipment, leasehold improvements, deposits '
     'held and any shareholder balance stay on the balance sheet.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Nil fee income and nil wage cost, for a year in which no child was '
     'enrolled.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Goes in with the two GIFI schedules and records the basis the figures '
     'were prepared on.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Each holder of 10% or more, which for a centre is frequently a couple '
     'or two operating families.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'With the first T2 only, covering the stub period from incorporation.'),
    ('Schedule 8', 'Capital cost allowance', 'While the fit-out is owned',
     'Playground structures, cots, shelving and leasehold improvements are '
     'depreciable property until disposed of.'),
  ],
  'sched_note': 'Source: what the Canada Revenue Agency requires on a T2 '
                'return, taken here against a childcare corporation that '
                'enrolled nobody for the whole of the tax year. Reviewed '
                '23 November 2026.',
  'sched_boxes': [
    ('Funding Received Is Revenue',
     'A government childcare funding or wage-enhancement payment received by '
     'the corporation is its income for the year it arrives, and the year is '
     'not nil.'),
    ('A Held Licence Is Not Activity',
     'Keeping a licence while the rooms are empty puts nothing on Schedule '
     '125. Enrolling one child does.'),
    ('Subletting the Rooms Is Rent',
     'Where another operator pays the corporation for the space, that is '
     'rent received and the corporation is not nil for that year.'),
  ],
  'chk_yes': [
    'No parent fee was received by the corporation in the year',
    'No government childcare funding or subsidy reached it',
    'No other operator paid it for use of the rooms',
    'No equipment or furnishing of its was sold',
    'No interest or dividend was posted to an account in its name',
  ],
  'chk_no': [
    'A parent fee or deposit was applied to care given in the year',
    'A funding, subsidy or wage-enhancement payment arrived',
    'Rent was collected from another operator using the space',
    'Playground or classroom equipment was sold off',
    'The centre, its licence capacity or its goodwill changed hands',
  ],
  'chk_both': [
    'A T2 return for every tax year ending while the corporation lives',
    'One T183CORP authorisation per return, before it can be sent',
    'Schedule 50 disclosure at the 10% threshold',
    'The corporate registry filing, which is not the tax return',
    'A clearance certificate, as the last step before dissolution',
  ],

  'why_h': 'Why Daycare Corporations Use This Service',
  'why': [
    ('For the Years Between Centres',
     'A closed site, a lapsed licence, a search for new premises. Those are '
     'the years this fee covers.'),
    ('Funding Is the First Question Asked',
     'Public childcare money arriving in a quiet year is the usual reason one '
     'is not nil, so it is checked before a price is given.'),
    ('The Same Fee Each Empty Year',
     'A year with no enrolment and no funding is $300.00 plus HST per tax '
     'year, whatever the length of the run.'),
    ('Operating Years Leave This Page',
     'Find a fee or a funding payment and the year belongs to the full '
     'corporate service, priced on what it actually contains.'),
  ],
  'strip': [
    ('Licence Down, Returns Up',
     'Giving up the licence leaves the filing obligation exactly where it '
     'was.'),
    ('From the Oldest Forward',
     'The set is transmitted in date order so each opening balance agrees.'),
    ('Signed in a Browser',
     'Nothing in this needs an envelope or a scanner.'),
  ],

  'svc_h': 'What a Daycare Corporation Usually Needs Next',
  'proc_h': 'How a Daycare Corporation Files',
  'proc_lede': 'The filing form asks four things. Fees and funding are asked '
               'about first, because they settle the rest.',
  'proc_note': 'Step one is usually a short answer:',
  'steps': [
    ('Test for Fees and Funding',
     'Parent fees, subsidies, wage-enhancement money and rent from another '
     'operator are all measured before the year is called nil.'),
    ('Fix the Year End on Record',
     'A childcare corporation often runs a year end set around the programme '
     'year. It has to agree with the Agency record to transmit.'),
    ('Build the Return Out',
     'Two GIFI schedules and the notes checklist carry the figures. '
     'Schedule 50 carries the ownership, Schedule 24 joins a first filing, '
     'and Schedule 8 stays on while the rooms are still fitted out.'),
    ('Authorise, Then Let Them Go',
     'Nothing leaves without a signed T183CORP behind it. Once the run is '
     'authorised the Agency comes back by email, usually well inside 3 '
     'business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Daycare Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Count the programme years with nobody enrolled and multiply: each one '
    'is $300.00 plus HST per tax year. Each of those fees carries the T2, '
    'the GIFI schedules where required, Schedule 50, '
    'Schedule 24 on a first return, the T183CORP package with secure '
    'e-signing, CPA review before transmission, electronic transmission by a '
    'registered EFILE electronic filer, one corrected transmission where the '
    'Agency rejects the first, and the CRA confirmation emailed within 3 '
    'business days. Where parent fees, funding or rent turn up in the year, '
    'it is an ordinary corporate return at $350.00 plus HST per year at '
    'gondaliyacpa.ca.'),

  'geo_h': 'Childcare Corporation Filing Across Canada',
  'cta_h': 'File the Years the Rooms Were Empty',

  'faq': [
   ('We surrendered the licence. Does the corporation stop filing?',
    'No. The licence governs childcare and the T2 governs the corporation. '
    'Returns keep falling due until the corporation itself is dissolved.'),
   ('A funding payment came through after we closed. Is the year nil?',
    'No. Money received by the corporation is its income in the year it '
    'arrives, so that year is an ordinary return at $350.00 plus HST per year '
    'at gondaliyacpa.ca.'),
   ('Another operator rents the rooms from us now. What does that make us?',
    'A corporation collecting rent, which is not nil for any year it '
    'collected. That year is a full T2 with income to report.'),
   ('I now work as an employee at someone else’s centre. Does that change it?',
    'Not the corporate year. Your wages are personal income and have no '
    'bearing on whether the corporation had a nil year.'),
   ('The playground equipment is still in the yard. Does holding it count?',
    'No. It carries on down Schedule 8 while the corporation owns it. '
    'Selling it is what puts a figure in a year.'),
   ('Parents left deposits we never used. Where do those sit?',
    'On the balance sheet as an amount owed, until they are applied to care '
    'or refunded. Holding them is not activity.'),
   ('We transferred the operation to a new corporation. Does the old one file?',
    'Yes, for as long as it exists, and anything transferred between the two '
    'is reportable in the year it moved.'),
   ('Our fiscal year end is in August, not December. Is that a problem?',
    'Not if it matches what the Agency holds. A mismatch is the usual cause '
    'of a rejected transmission.'),
   ('Three years were missed. Can they be dealt with together?',
    'They can. Every year stands on its own at $300.00 plus HST per tax year '
    'with its own authorisation, and the set is worked from the oldest so the '
    'balances follow through.'),
   ('In what order does winding the corporation up happen?',
    'Returns, then dissolution, then a final T2 within six months of that '
    'date. The certificate that releases the corporation is withheld for as '
    'long as any year is still unfiled.'),
  ],
 },

 'amazon-fba-corporations': {
  'name':   'Amazon FBA Corporations',
  'short':  'Amazon FBA corporation',
  'plural': 'Amazon FBA corporations',
  'kw':     'nil t2 for amazon fba corporation',
  'title':  'Amazon FBA Corporation Nil T2 | Dormant Seller Years',
  'desc':   'An FBA corporation files a T2 for every year it exists. Why '
            'stock left in a fulfilment centre keeps selling, and what a nil '
            'year costs.',

  'h1':   'Nil T2 Filing for Amazon FBA Corporations',
  'lede': 'Stock left in a fulfilment centre does not stop selling because '
          'you stopped looking. Where nothing sold and nothing was '
          'disbursed, the year is $300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Amazon FBA Corporations',
  'intro': (
    'An FBA seller goes quiet differently from a shop. There is no lease to '
    'end and nobody to let go, so the corporation carries on with a '
    'marketplace account attached to it and a year end arriving every twelve '
    'months. Where the year holds nothing, it is $300.00 plus HST per tax '
    'year.',
    'Whether the listings were taken down, the account was deactivated, the '
    'remaining units were removed or disposed of, or the brand was moved into '
    'a different corporation, the year is tested against marketplace sales, '
    'disbursements received, reimbursements for lost units and anything the '
    'held funds earned. Schedules 100, 125, 141 and 50 are prepared and the '
    'return is transmitted electronically. A year with a disbursement in it '
    'goes to the full service.'),

  'notnil_h': 'What an Unfiled Year Costs an Amazon FBA Corporation',
  'notnil_boxes': [
    ('No Storefront, Same Obligation',
     'Nothing physical closes when an FBA business stops. The corporation '
     'keeps producing tax years regardless.'),
    ('An Unfiled Year Does Not Expire',
     'There is no point at which an outstanding return stops being '
     'outstanding. It waits, and a written demand puts a date on it.'),
    ('The Marketplace Keeps Its Own Records',
     'Sales and disbursements are documented by the platform whether or not '
     'the corporation reported them.'),
    ('Reopening or Selling Needs the Years',
     'Anyone buying a brand, or a lender behind them, reads the corporate '
     'filings before terms are agreed.'),
  ],
  'notnil_text': (
    'The pattern here is a seller who stopped paying attention rather than '
    'one who closed anything. The corporation stays, the account stays '
    'attached to it, and the unfiled years build up quietly.',
    'Each genuinely empty year is $300.00 plus HST per tax year. Where there '
    'are several, they are prepared together and transmitted oldest first so '
    'the inventory and retained earnings carry through.'),

  'sched_h': 'Which T2 Schedules an Amazon FBA Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Unsold units still at the fulfilment centre, any balance held by the '
     'marketplace, share capital and shareholder loans all appear here.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Nil sales and nil fees, for a year in which no order was fulfilled and '
     'nothing was claimed.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Filed with the two GIFI schedules; it names who compiled them and on '
     'what basis.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Any holder of 10% or more, which for a single-operator seller is one '
     'name.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Attached to the corporation’s first T2 and never repeated.'),
    ('Schedule 8', 'Capital cost allowance', 'Only where assets are held',
     'A photography setup, a laptop or packing equipment, where the '
     'corporation owns any. Many FBA sellers own none at all.'),
  ],
  'sched_note': 'Source: the Canada Revenue Agency’s T2 schedule '
                'requirements, read against a marketplace seller corporation '
                'that fulfilled no order in the tax year. Reviewed '
                '23 November 2026.',
  'sched_boxes': [
    ('Units in a Warehouse Still Sell',
     'An active listing against remaining stock can fulfil an order without '
     'anyone touching the account. One sale makes the year an ordinary '
     'return.'),
    ('Unsold Stock Is Not Income',
     'Inventory sitting at a fulfilment centre is an asset on Schedule 100. '
     'It produces nothing until it is sold or written off.'),
    ('A Reimbursement Is Still Receipt',
     'Money credited for units lost or damaged in the warehouse is received '
     'by the corporation, and it lands in the year it was credited.'),
  ],
  'chk_yes': [
    'No order was fulfilled for the corporation in the year',
    'No disbursement was paid out to it from the marketplace',
    'No reimbursement for lost or damaged units was credited',
    'No remaining stock was sold off or liquidated elsewhere',
    'Nothing the corporation holds was credited with interest',
  ],
  'chk_no': [
    'An order shipped from remaining stock, however few units',
    'A disbursement landed in the corporate bank account',
    'The platform credited a reimbursement or a refund adjustment',
    'Leftover inventory was sold in bulk to a liquidator',
    'The brand, the listings or the account itself was sold',
  ],
  'chk_both': [
    'One return per tax year, for as long as the corporation is registered',
    'A T183CORP signed off before each of those returns can be transmitted',
    'Schedule 50 wherever a shareholding reaches one tenth',
    'Any sales tax registration dealt with on its own cycle',
    'Clearance ahead of dissolving, which the unfiled years block',
  ],

  'why_h': 'Why Amazon FBA Corporations Use This Service',
  'why': [
    ('Written for the Dormant Seller',
     'Delisted, deactivated, or left running with nothing moving. Those are '
     'the years this fee is for.'),
    ('Disbursements Are Checked First',
     'A trickle of sales from leftover stock is the usual reason one of these '
     'years is not nil, so it is settled before a price is quoted.'),
    ('A Single Figure Per Year',
     'An empty year is $300.00 plus HST per tax year, with no hourly billing '
     'and no minimum number of years.'),
    ('Selling Years Are Routed On',
     'A year with disbursements in it is prepared as an ordinary corporate '
     'return at the higher fee.'),
  ],
  'strip': [
    ('Dormant Is Not Closed',
     'An account nobody logs into is still attached to a live corporation.'),
    ('Earliest First, Always',
     'Inventory values only reconcile when the years go in date order.'),
    ('Entirely Online',
     'Authorising each year takes a browser and nothing else.'),
  ],

  'svc_h': 'What an Amazon FBA Corporation Usually Needs Next',
  'proc_h': 'How an Amazon FBA Corporation Files',
  'proc_lede': 'Four steps from the filing form. The first one is a look at '
               'the payout history.',
  'proc_note': 'One year of settlement reports covers most of it:',
  'steps': [
    ('Pull the Disbursement History',
     'Sales, payouts, reimbursements and refund adjustments for the year are '
     'all measured before it is treated as nil.'),
    ('Value What Is Still in the Warehouse',
     'Remaining units are an asset rather than income, and they belong on the '
     'balance sheet at cost.'),
    ('Draft the Return',
     'Schedules 100, 125, 141 and 50, with Schedule 24 where it is the first '
     'return and Schedule 8 only if the corporation owns assets.'),
    ('Sign Off and Submit',
     'Each year carries its own T183CORP. The set is submitted '
     'electronically and the Agency confirms by email inside 3 business '
     'days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for an Amazon FBA Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'A year with no disbursement in it is $300.00 plus HST per tax year. '
    'Behind that figure sit the T2, the GIFI schedules where required, '
    'Schedule 50, Schedule 24 on a first return, the T183CORP package with '
    'secure e-signing, CPA review before transmission, electronic '
    'transmission by a registered EFILE electronic filer, one corrected '
    'transmission where the Agency rejects the first, and the CRA '
    'confirmation emailed within 3 business days. A year with marketplace '
    'sales or investment income in it is $350.00 plus HST per year at '
    'gondaliyacpa.ca.'),

  'geo_h': 'Marketplace Seller Corporation Filing Across Canada',
  'cta_h': 'File the Years Nothing Shipped',

  'faq': [
   ('I stopped selling two years ago but never closed the company. What now?',
    'The returns for those years are still due, and they can be prepared as a '
    'set. The corporation goes on producing tax years until it is dissolved.'),
   ('A few units sold from leftover stock. Is the year still nil?',
    'No. Any sale is revenue to the corporation, so that year is an ordinary '
    'return at $350.00 plus HST per year at gondaliyacpa.ca.'),
   ('There is stock sitting in a fulfilment centre. Does holding it count?',
    'Holding it does not. It is an asset on the balance sheet at cost until '
    'it is sold, written off or removed.'),
   ('The platform reimbursed us for units it lost. Where does that go?',
    'Into the year it was credited, as money received by the corporation. '
    'That year is not nil.'),
   ('Our account was deactivated. Does that end the obligation?',
    'No. A deactivated marketplace account has no effect on the corporate '
    'tax years, which keep arriving.'),
   ('I moved the brand into a new corporation. Does the old one still file?',
    'Yes, until it is dissolved, and the transfer itself is reportable in the '
    'year it happened.'),
   ('A storage fee was charged while nothing sold. Is the year nil?',
    'It can be, provided the corporation claimed nothing and received '
    'nothing. A fee charged against a zero balance does not create income.'),
   ('I sell on my own account now, not the corporation’s. Does that matter?',
    'Not to the corporate year. What the corporation did not receive is not '
    'its income, and the year can be nil.'),
   ('Four years were never filed. Is there a limit?',
    'No limit. Each is its own T2 with its own T183CORP at $300.00 plus HST '
    'per tax year, sent from the earliest forward.'),
   ('How do we close the corporation for good?',
    'File the outstanding years, then a final T2 within six months of '
    'dissolution. A clearance certificate is not issued while a year is '
    'outstanding.'),
  ],
 },

 'crypto-trading-corporations': {
  'name':   'Crypto Trading Corporations',
  'short':  'crypto trading corporation',
  'plural': 'crypto trading corporations',
  'kw':     'nil t2 for crypto trading corporation',
  'title':  'Crypto Trading Corporation T2 | When a Year Is Not Nil',
  'desc':   'A corporation that traded, swapped or staked crypto in a year is '
            'not nil. The narrow case where a holding year is, and what the '
            'return costs.',

  'h1':   'Nil T2 Filing for Crypto Trading Corporations',
  'lede': 'A corporation that traded, swapped or staked in the tax year is '
          'not nil for that year. Where the wallet only sat there, the '
          'return is $300.00 plus HST per tax year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Crypto Trading Corporations',
  'intro': (
    'The part that decides it comes first. A trading or investment '
    'corporation is not a nil corporation in any year it earned, and with '
    'crypto that bar is low: a swap of one coin for another is a disposition, '
    'and staking or lending pays without any trade at all. Any of those makes '
    'the year a full T2 with income to report, at $350.00 plus HST per year '
    'at gondaliyacpa.ca.',
    'The nil case is real but narrow. It is a complete tax year in which the '
    'corporation bought nothing, sold nothing, swapped nothing, staked '
    'nothing and was paid nothing, with the holdings sitting untouched in a '
    'wallet from one year end to the next. Where the year genuinely looks '
    'like that, it is $300.00 plus HST per tax year, prepared with Schedules '
    '100, 125, 141 and 50 and transmitted electronically.'),

  'notnil_h': 'What an Unfiled Year Costs a Crypto Trading Corporation',
  'notnil_boxes': [
    ('A Trading Year Is Never Nil',
     'One swap, one sale or one staking reward and the year is an ordinary '
     'return. This is tested first and it is not a matter of judgement.'),
    ('Every Disposition Is Reportable',
     'Crypto traded for crypto counts, as does crypto spent on goods. No cash '
     'has to be involved for a year to have a disposition in it.'),
    ('Records Get Harder With Time',
     'Exchange histories and wallet records are hard to reconstruct years '
     'later, and a run of unfiled years makes that worse.'),
    ('Cashing Out Draws the Questions',
     'A conversion to dollars through a regulated exchange is where an '
     'unfiled history tends to surface.'),
  ],
  'notnil_text': (
    'Most of these corporations were set up to trade, which means most of '
    'their years are ordinary returns rather than nil ones. What this page '
    'covers is the year in between: the one where a position was held and '
    'nothing was done with it.',
    'That year is $300.00 plus HST per tax year, and it is priced only after '
    'the trading test. A trading year is quoted as an ordinary corporate '
    'return rather than squeezed in here.'),

  'sched_h': 'Which T2 Schedules a Crypto Trading Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'The holdings themselves, at cost, plus share capital and any '
     'shareholder loan, keep the balance sheet occupied in every year.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Nil in a holding year. In any year with a trade, a swap or a reward it '
     'carries figures and the return is not nil.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Travels with the two GIFI schedules and states who prepared the '
     'figures.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Any holder of 10% or more of the shares is named.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Filed with the first T2 after incorporation, then not again.'),
    ('Schedule 8', 'Capital cost allowance', 'Rarely',
     'Crypto holdings are not depreciable property. A mining rig or hardware '
     'the corporation owns would be.'),
  ],
  'sched_note': 'Source: the T2 schedule requirements the Canada Revenue '
                'Agency sets, applied to a corporation holding crypto assets '
                'with no transactions in the tax year. Reviewed '
                '23 November 2026.',
  'sched_boxes': [
    ('A Swap Is a Disposition',
     'Exchanging one crypto asset for another is a disposition of the first, '
     'reportable in the year it happened, with no cash involved.'),
    ('Staking and Lending Pay Without a Trade',
     'Rewards or interest credited to the corporation are income to it, and '
     'they arrive in years when nothing was traded at all.'),
    ('Unrealised Movement Is Not Income',
     'Holdings rising or falling in value while untouched put nothing on '
     'Schedule 125. The position carries forward at cost.'),
  ],
  'chk_yes': [
    'Nothing was bought, sold or swapped by the corporation in the year',
    'No staking, lending or liquidity reward was credited to it',
    'No holding was spent on goods, services or fees',
    'No transfer out was made to anyone, including a shareholder',
    'No cash account of the corporation earned interest',
  ],
  'chk_no': [
    'One asset was exchanged for another, at any size',
    'A position was closed, in whole or in part',
    'A staking, lending or airdrop reward was received',
    'Crypto was used to pay for something',
    'Holdings were moved out to a shareholder or a related party',
  ],
  'chk_both': [
    'A return covering each tax year the corporation remains in existence',
    'An authorised T183CORP accompanying every return filed',
    'Shareholder disclosure on Schedule 50 at the 10% level',
    'A transaction record kept for each year, nil or otherwise',
    'Clearance before the corporation can be wound up',
  ],

  'why_h': 'Why Crypto Trading Corporations Use This Service',
  'why': [
    ('The Trading Test Comes Before the Fee',
     'Every year is checked for trades, swaps and rewards first. A year that '
     'fails is not taken at this price.'),
    ('For Holding Years Only',
     'A year in which a position was held and nothing done with it is what '
     'this fee is written for.'),
    ('One Price Where the Year Qualifies',
     'A clean holding year is $300.00 plus HST per tax year, however many are '
     'outstanding.'),
    ('Trading Years Are Quoted as Trading Years',
     'A year with dispositions in it is prepared as an ordinary corporate '
     'return, priced on what it actually involves.'),
  ],
  'strip': [
    ('Holding Can Be Nil, Trading Cannot',
     'The distinction is the whole of it.'),
    ('In Date Order',
     'Cost base only carries forward correctly if the years do.'),
    ('Authorised Electronically',
     'Each year is signed off in a secure portal.'),
  ],

  'svc_h': 'What a Crypto Trading Corporation Usually Needs Next',
  'proc_h': 'How a Crypto Trading Corporation Files a Holding Year',
  'proc_lede': 'Four steps. The first one rules out most years, which is the '
               'point of doing it first.',
  'proc_note': 'Expect the transaction check to disqualify some years:',
  'steps': [
    ('Run the Transaction Check',
     'Every buy, sell, swap, reward and transfer in the year is looked for. '
     'One of any of them and the year is not filed at the nil price.'),
    ('Carry the Cost Base Forward',
     'Holdings untouched through the year keep their existing cost, which '
     'becomes the opening figure for the next return.'),
    ('Prepare the Return',
     'Schedules 100, 125, 141 and 50 for the year, with Schedule 24 where '
     'this is the first return.'),
    ('Authorise and Transmit',
     'One T183CORP for each qualifying year, transmitted electronically, with '
     'the Agency confirmation emailed inside 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Crypto Trading Corporation',
  'price_eyebrow': 'One Fee Per Qualifying Year',
  'price_text': (
    'A year that passes the transaction check is $300.00 plus HST per tax '
    'year. That covers the T2, the GIFI schedules where required, Schedule '
    '50, Schedule 24 on a first return, the T183CORP package with secure '
    'e-signing, CPA review before transmission, electronic transmission by a '
    'registered EFILE electronic filer, one corrected transmission where the '
    'Agency rejects the first, and the CRA confirmation emailed within 3 '
    'business days. Any year with a trade, a swap, a reward or a disposal in '
    'it is a full T2 at $350.00 plus HST per year at gondaliyacpa.ca.'),

  'geo_h': 'Crypto Corporation Filing Across Canada',
  'cta_h': 'Test the Holding Years and File the Ones That Qualify',

  'faq': [
   ('Can a crypto corporation ever file a nil return?',
    'Only for a year in which it transacted nothing at all: no buy, no sale, '
    'no swap, no reward and no transfer out, with the holdings untouched. Any '
    'year with one of those is a full T2 with income to report at $350.00 '
    'plus HST per year at gondaliyacpa.ca.'),
   ('I swapped one coin for another but never cashed out. Is that a year?',
    'Yes. A swap is a disposition of the asset given up, reportable in that '
    'year whether or not any dollars changed hands.'),
   ('The holdings doubled in value. Does that make the year active?',
    'No. An unrealised change in value is not income. The position carries '
    'forward at its existing cost and the year can still be nil.'),
   ('We received staking rewards and nothing else. Nil or not?',
    'Not nil. Rewards credited to the corporation are income to it in the '
    'year received, even in a year with no trading.'),
   ('An airdrop arrived unasked. Does that count?',
    'It is something received by the corporation, so the year is one to treat '
    'as an ordinary return rather than a nil filing.'),
   ('The wallet is self-custodied with no exchange account. Does that change anything?',
    'No. Where the assets are held makes no difference to whether a return is '
    'due or to what has to be reported.'),
   ('I traded in my own name, not the corporation’s. Is the company nil?',
    'It can be, where nothing moved through the corporation. The test is '
    'which holder transacted, not who gave the instruction.'),
   ('We paid a supplier in crypto. Is that year nil?',
    'No. Spending a holding is disposing of it, and the disposition is '
    'reported in the year it was spent.'),
   ('Several years were never filed. How are they handled?',
    'Each is tested on its own. Qualifying years are $300.00 plus HST per tax '
    'year, trading years are quoted as ordinary returns, and the whole set is '
    'filed from the earliest forward.'),
   ('We want to move the holdings out and close the company. What order?',
    'The outstanding returns first. Moving holdings to a shareholder is '
    'itself a disposition to report, and no clearance certificate is issued '
    'while a year is missing.'),
  ],
 },

 'photography-corporations': {
  'name':   'Photography Corporations',
  'short':  'photography corporation',
  'plural': 'photography corporations',
  'kw':     'nil t2 for photography corporation',
  'title':  'Photography Corporation Nil T2 | Years Without Shoots',
  'desc':   'A photography corporation files for every tax year it exists. '
            'Why a stock licence fee years later ends the nil year, and what '
            'the return costs.',

  'h1':   'Nil T2 Filing for Photography Corporations',
  'lede': 'The bodies and lenses are in a bag and the corporation that owns '
          'them keeps arriving at year ends. Where no shoot was billed and '
          'no licence fee came in, the return is $300.00 plus HST per tax '
          'year.',

  'intro_h': 'Flat-Fee Nil T2 Filing for Photography Corporations',
  'intro': (
    'Photography corporations go quiet without closing. There is usually no '
    'studio lease and no staff, so what remains is a corporation holding some '
    'gear and a back catalogue, with a return falling due every year. An '
    'empty year is $300.00 plus HST per tax year.',
    'Whether you went in-house, took salaried work, stopped taking bookings, '
    'or shoot occasionally in your own name now, the year is tested against '
    'shoots invoiced, print and album sales, licence or stock royalties '
    'arriving from earlier work, and any gear sold. Schedules 100, 125, 141 '
    'and 50 are prepared and the return goes across electronically. A year '
    'with any of that in it goes to the full service.'),

  'notnil_h': 'What an Unfiled Year Costs a Photography Corporation',
  'notnil_boxes': [
    ('Putting the Camera Down Changes Nothing',
     'The corporation reaches a year end whether or not a shutter was '
     'pressed, and each one owes a return.'),
    ('Nothing About This Lapses',
     'An outstanding year stays outstanding until it is filed. A written '
     'demand is what attaches a deadline to it.'),
    ('The Back Catalogue Can Still Earn',
     'Images licensed years ago can pay again, putting revenue into a year '
     'nobody was watching.'),
    ('Gear Is on the Books',
     'Bodies, lenses and lighting sit on the schedules until they are sold or '
     'written off, and that needs the years filed.'),
  ],
  'notnil_text': (
    'The corporation usually stays because the gear is in it and because '
    'another commission might come. Those are good reasons to keep it and '
    'they do not change the fact that each year of keeping it is a tax year.',
    'An empty year costs $300.00 plus HST per tax year. A run of them is '
    'prepared as one job and sent from the earliest year so the gear values '
    'follow through.'),

  'sched_h': 'Which T2 Schedules a Photography Corporation Files',
  'sched_rows': [
    ('Schedule 100', 'Balance sheet information', 'Required',
     'Camera bodies, lenses, lighting, any deposit held against a future '
     'booking and the shareholder balance all sit here.'),
    ('Schedule 125', 'Income statement information', 'Required',
     'Nil shoot revenue and nil expenses, for a year with nothing invoiced '
     'and nothing claimed.'),
    ('Schedule 141', 'Notes checklist', 'Required',
     'Accompanies the two GIFI schedules, recording who prepared them and '
     'how.'),
    ('Schedule 50', 'Shareholder information', 'Required',
     'Holders of 10% or more, usually the single photographer who owns it '
     'outright.'),
    ('Schedule 24', 'First-time filer information', 'First return only',
     'Attached to the first return the corporation ever files, and to no '
     'other.'),
    ('Schedule 8', 'Capital cost allowance', 'While the gear is owned',
     'Bodies, lenses, lighting and computers are depreciable property until '
     'sold or taken out, used or not.'),
  ],
  'sched_note': 'Source: the schedule requirements for a T2 return set by the '
                'Canada Revenue Agency, read against a photography '
                'corporation that invoiced no shoot in the tax year. '
                'Reviewed 23 November 2026.',
  'sched_boxes': [
    ('A Licence Fee Years Later Still Counts',
     'A stock sale or a usage licence on old work is revenue to the '
     'corporation in the year it is paid, which makes that year an ordinary '
     'return.'),
    ('A Booking Deposit Is Not Yet Earned',
     'A retainer held against a shoot that has not happened sits on '
     'Schedule 100 as an amount owed, not as income.'),
    ('Shooting Personally Keeps the Year Clean',
     'Where a client paid you rather than the corporation, that income is '
     'yours to report and the corporate year can be nil.'),
  ],
  'chk_yes': [
    'No shoot or session was invoiced by the corporation in the year',
    'No print, album or digital file sale went through it',
    'No licence, usage or stock royalty was paid to it',
    'No camera body, lens or light of its was sold',
    'No bank or investment account in its name paid it anything',
  ],
  'chk_no': [
    'A shoot was invoiced, even one booked the year before',
    'A stock agency or publisher paid a royalty or licence fee',
    'A deposit held earlier was applied to a shoot in the year',
    'Gear was sold, traded in or passed to a shareholder',
    'The back catalogue, the brand or the client list was sold',
  ],
  'chk_both': [
    'Each year end the corporation reaches needs its own T2',
    'Each of those returns needs a T183CORP before it goes',
    'Schedule 50 applies once anyone holds a tenth of the shares',
    'The registry annual return runs on a separate calendar',
    'Clearance comes before the gear leaves and the company closes',
  ],

  'why_h': 'Why Photography Corporations Use This Service',
  'why': [
    ('For the Years Between Commissions',
     'A year in-house, a year on salary, a year with no bookings. Those are '
     'what this fee covers.'),
    ('Royalties Are the First Thing Looked For',
     'Licence income on old work arriving unannounced is the usual reason one '
     'of these years is not nil, so it is checked before a price is given.'),
    ('One Rate Per Quiet Year',
     'A year with nothing invoiced is $300.00 plus HST per tax year, with no '
     'retainer and no minimum.'),
    ('Earning Years Go Elsewhere',
     'A year with shoot revenue or a royalty in it is prepared as an ordinary '
     'corporate return at the higher fee.'),
  ],
  'strip': [
    ('Idle Gear, Live Company',
     'A bag in a cupboard has no bearing on the year end arriving.'),
    ('Oldest Year Leads',
     'Gear values only carry forward if the returns are filed in order.'),
    ('A Browser Is the Whole Tool',
     'The run of authorisations takes minutes and no paper at all.'),
  ],

  'svc_h': 'What a Photography Corporation Usually Needs Next',
  'proc_h': 'How a Photography Corporation Files',
  'proc_lede': 'Four steps from the filing form, beginning with everything '
               'that might have paid in.',
  'proc_note': 'Most of this comes off a year of statements:',
  'steps': [
    ('Look for Anything That Paid In',
     'Shoots invoiced, print sales, licence fees, stock royalties and gear '
     'sales are all measured before the year is treated as nil.'),
    ('Split the Personal From the Corporate',
     'Work paid to you directly is on your own return, which can leave the '
     'corporate year holding nothing.'),
    ('Put the Return Together',
     'Figures on Schedules 100, 125 and 141, ownership on Schedule 50, '
     'Schedule 24 if this is the corporation’s first filing, and '
     'Schedule 8 for as long as the gear belongs to it.'),
    ('Authorise Each Year, Then Send',
     'A T183CORP per year, transmitted as a set, with the Agency '
     'confirmation emailed inside 3 business days.'),
  ],

  'price_h': 'Nil T2 Filing Cost for a Photography Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': (
    'Quiet years are charged one at a time, at $300.00 plus HST per tax year '
    'where nothing was invoiced and no royalty arrived. The fee takes in the '
    'T2, the GIFI schedules where '
    'required, Schedule 50, Schedule 24 on a first return, the T183CORP '
    'package with secure e-signing, CPA review before transmission, '
    'electronic transmission by a registered EFILE electronic filer, one '
    'corrected transmission where the Agency rejects the first, and the CRA '
    'confirmation emailed within 3 business days. A year with shoot revenue, '
    'a licence fee or a gear sale in it is $350.00 plus HST per year at '
    'gondaliyacpa.ca.'),

  'geo_h': 'Photography Corporation Filing Across Canada',
  'cta_h': 'File the Years the Shutter Stayed Closed',

  'faq': [
   ('I have not taken a paid booking in two years. Are returns still due?',
    'They are, for every year the corporation exists. A year with no shoots '
    'is reported as a year with no revenue rather than left unfiled.'),
   ('A stock agency paid a licence fee for an old image. Which year?',
    'The year the corporation was paid. That year becomes an ordinary return '
    'at $350.00 plus HST per year at gondaliyacpa.ca and the years around it '
    'can still be nil.'),
   ('I shoot the odd wedding in my own name now. Does that affect the company?',
    'Not where the couple paid you rather than the corporation. That is '
    'personal income and the corporate year can be nil.'),
   ('I took a salaried job at a studio. Does the corporation keep filing?',
    'Yes, until it is dissolved. Employment income is yours and has no '
    'bearing on the corporate year.'),
   ('A client left a deposit for a shoot that never happened. Is that income?',
    'Not while it is unearned. It sits as an amount owed on the balance sheet '
    'until the shoot happens or it is refunded.'),
   ('The gear is insured and stored but unused. Does owning it count?',
    'No. Schedule 8 keeps reporting it while the corporation owns it. '
    'Selling a lens is what puts a figure in a year.'),
   ('I sold two lenses to another photographer. Nil or not?',
    'Not for that year. A sale is a disposition and goes on the return '
    'whether it produced a gain or a loss.'),
   ('Do the images themselves have to be valued every year?',
    'No. A back catalogue created in the business is not revalued annually. '
    'What matters is whether it earned anything in the year.'),
   ('Six years are outstanding. Is that a problem?',
    'Six returns, is all. They are priced at $300.00 plus HST per tax year '
    'apiece, authorised in one sitting, and transmitted in the order the '
    'years fell.'),
   ('I want to take the gear personally and close the company. What order?',
    'Outstanding returns first. Taking the gear out is a disposition to '
    'report in its year, and clearance is not issued while a year is '
    'missing.'),
  ],
 },

 'taxi-corporations': {
  'name': 'Taxi Corporations',
  'short': 'taxi corporation',
  'plural': 'taxi corporations',
  'kw': 'nil t2 for taxi corporation',
  'title': 'Taxi Corporation Nil T2 | Years Off the Road',
  'desc': 'A taxi corporation files a T2 for every year it exists. Why a leased-out plate ends the nil year, and what the return costs per year.',
  'h1': 'Nil T2 Filing for Taxi Corporations',
  'lede': 'The plate is worth something whether or not anyone is driving. Where nobody drove and nobody paid to use it, the year is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Taxi Corporations',
  'intro': (
    'Most of these corporations hold two things: a vehicle and a plate or licence. Either can be parked for a year without the corporation going anywhere, and the year end still arrives with a return behind it. Those years are $300.00 plus HST per tax year.',
    'Whether the car was sold or taken off the road, you moved to driving for someone else, the licence was suspended or allowed to sit, or the plate is held as it stands while the market is watched, the year is tested against fares taken, platform payouts, anything another driver paid to use the plate, and whether the vehicle was sold. Schedules 100, 125, 141 and 50 are prepared and the return is transmitted electronically. A year with any of that in it goes to the full service.',
  ),
  'notnil_h': 'What an Unfiled Year Costs a Taxi Corporation',
  'notnil_boxes': [
    (
      'The Plate Outlasts the Driving',
      'A licence held in the corporation keeps it alive, and alive means a tax year every twelve months.',
    ),
    (
      'Transfers Get Held Up',
      'Selling or transferring a plate is where the corporate record is examined, and a gap in it stalls the deal.',
    ),
    (
      'Platform Records Exist Either Way',
      'Where driving was done through an app, the payouts are documented whether the corporation reported them or not.',
    ),
    (
      'The Vehicle Is Still on the Schedule',
      'The car has to be accounted for when it finally leaves the corporation, and that accounting rests on filed years.',
    ),
  ],
  'notnil_text': (
    'The corporation is kept because the plate is in it, and plates are not given up lightly. Keeping it is a reasonable decision that happens to produce a tax year each time the year end comes round.',
    'A year with nobody driving and nobody paying for the plate is $300.00 plus HST per tax year. Where there is a run of them they are prepared together, oldest first, so the vehicle value carries through.',
  ),
  'sched_h': 'Which T2 Schedules a Taxi Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'The plate or licence, the vehicle, any loan on it and the shareholder balance all sit on the balance sheet in a quiet year.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Fares and running costs both nil, which is what a year the car did not work looks like.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'Named preparer and basis of preparation, filed next to the two GIFI schedules.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Anyone holding a tenth of the shares or more. For an owner-driver that is a single line.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'Attaches to the corporation’s opening return, covering the period from incorporation forward.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the vehicle is owned',
      'The car, a meter, a camera and a roof light are depreciable property until sold or taken out, driven or not.',
    ),
  ],
  'sched_note': 'Source: Canada Revenue Agency guidance on which schedules a T2 carries, applied to a taxi corporation whose meter did not run in the tax year. Reviewed 23 November 2026.',
  'sched_boxes': [
    (
      'Leasing the Plate Out Is Income',
      'A driver paying the corporation for the use of its plate is paying rent to it, which is revenue in that year.',
    ),
    (
      'A Platform Payout Is Revenue',
      'Money settled by a rideshare or dispatch app into the corporate account is its income, however few trips it covers.',
    ),
    (
      'Driving for Someone Else Is Personal',
      'Driving a fleet car for wages puts the money on your personal return, and the corporate year can be nil.',
    ),
  ],
  'chk_yes': [
    'No fare or trip was taken for the corporation during the year',
    'No platform or dispatch payout reached its account',
    'No driver paid it for the use of the plate or the car',
    'The car it owns stayed in its name all year',
    'Nothing it banked earned interest',
  ],
  'chk_no': [
    'A payout arrived from a rideshare or dispatch platform',
    'Another driver paid to use the plate or the vehicle',
    'The car was sold, traded in or disposed of to the insurer',
    'The plate or licence itself was sold or transferred for value',
    'An owner drew pay or a dividend out of it',
  ],
  'chk_both': [
    'A T2 is owed for each year end, active or not',
    'One authorising T183CORP behind each of those returns',
    'A tenth of the shares or more is disclosed on Schedule 50',
    'The plate or licence renewed with the municipality, separately',
    'Clearance before the plate moves and the corporation closes',
  ],
  'why_h': 'Why Taxi Corporations Use This Service',
  'why': [
    (
      'Written for the Parked Year',
      'A car off the road, a suspended licence, a plate held while you decide. Those are the years this fee covers.',
    ),
    (
      'The Plate Question Comes First',
      'Whether anyone paid to use the plate is settled before a price is given, because that is what usually ends one of these years.',
    ),
    (
      'A Flat Amount Per Year',
      'Every parked year carries the same $300.00 plus HST per tax year, one outstanding or six.',
    ),
    (
      'Driving Years Are Priced Properly',
      'Any year that took a fare or a payout goes to the full corporate service instead, at the higher fee.',
    ),
  ],
  'strip': [
    (
      'Parked, Not Dissolved',
      'A car under a cover does not stop the year end arriving.',
    ),
    (
      'Oldest Year First',
      'The vehicle value in one return opens the next.',
    ),
    (
      'No Office, No Paper',
      'A phone and a few minutes closes a year.',
    ),
  ],
  'svc_h': 'What a Taxi Corporation Usually Needs Next',
  'proc_h': 'How a Taxi Corporation Files a Nil Year',
  'proc_lede': 'Four steps from the filing form, and the first one asks who paid the corporation anything.',
  'proc_note': 'A year of bank statements answers most of this:',
  'steps': [
    (
      'Ask Who Paid the Corporation',
      'Fares, platform payouts, plate rent and anything from another driver are all checked before a year is treated as nil.',
    ),
    (
      'Settle What Happened to the Car',
      'A vehicle sold, traded or written off is a disposition and belongs in its own year, which rules that year out.',
    ),
    (
      'Make Up the Return',
      "The year's return carries Schedules 100, 125, 141 and 50. Schedule 24 shows up only on a first filing, and Schedule 8 runs as long as the car is on the books.",
    ),
    (
      'Authorise the Set and Send',
      'Each year is authorised with its own T183CORP; the run is transmitted and the Agency emails confirmation inside 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for a Taxi Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'No fare, no payout and no plate rent puts the year at $300.00 plus HST per tax year. The fee covers the T2, the GIFI schedules where required, Schedule 50, Schedule 24 on a first return, the T183CORP package with secure e-signing, CPA review before transmission, electronic transmission by a registered EFILE electronic filer, one corrected transmission where the Agency rejects the first, and the CRA confirmation emailed within 3 business days. Where a payout landed, the plate earned rent or the car was sold, that year is $350.00 plus HST per year at gondaliyacpa.ca.',
  'geo_h': 'Taxi Corporation Filing Across Canada',
  'cta_h': 'File the Years the Car Stayed Parked',
  'faq': [
    (
      'The car has been off the road for two years. Do returns still apply?',
      'They do, for every year the corporation exists. A parked vehicle changes what the return reports rather than whether one is owed.',
    ),
    (
      'Another driver uses our plate and pays us monthly. Nil or not?',
      'Not nil. Rent for the plate is the corporation’s income, which makes it a full return at $350.00 plus HST per year at gondaliyacpa.ca.',
    ),
    (
      'I drive for a rideshare app in my own name now. Does that affect it?',
      'Not the corporate year, where the app pays you personally. That income goes on your own return and the corporation can be nil.',
    ),
    (
      'We sold the car during the year. Which return does that go in?',
      'The year it changed hands. That one reports a disposition, and the quiet years on either side are unaffected.',
    ),
    (
      'The insurer wrote the vehicle off. Is that a disposition?',
      'Yes. An insurance settlement for a written-off vehicle is treated as proceeds, so that year is reported as an ordinary return.',
    ),
    (
      'Does holding the plate count as activity?',
      'No. A licence held and not used sits on the balance sheet and earns nothing. Renting it out or selling it is what changes the year.',
    ),
    (
      'My licence was suspended for the whole year. What then?',
      'The corporate return is still due. A suspension stops the driving, not the tax years, and a year with no fares in it can be nil.',
    ),
    (
      'The dispatch board billed me a fee while the car sat. Does that make the year active?',
      'It can be. A fee charged to the corporation is a cost, not income, so a year of charges and no receipts still reports nil.',
    ),
    (
      'Six years are unfiled. Can they all be done?',
      'Yes. One return and one T183CORP per year, each at $300.00 plus HST per tax year, and the run goes in date order.',
    ),
    (
      'We want to sell the plate and close the corporation. In what order?',
      'The returns go in first. Selling the plate is a disposition in its own year, and clearance is withheld while any year is missing.',
    ),
  ],
 },

 'moving-corporations': {
  'name': 'Moving Corporations',
  'short': 'moving corporation',
  'plural': 'moving corporations',
  'kw': 'nil t2 for moving corporation',
  'title': 'Moving Corporation Nil T2 | Years With No Jobs',
  'desc': 'A moving corporation files for every tax year it exists. Why a deposit applied to a job ends the nil year, and what the filing costs.',
  'h1': 'Nil T2 Filing for Moving Corporations',
  'lede': 'Deposits are what catch this one out. A booking taken last year and moved this year puts revenue in this year. Where no job ran at all, the return is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Moving Corporations',
  'intro': (
    'A moving corporation can stop taking bookings and still be sitting on money. Deposits held against jobs that never happened, a truck in a yard, and a year end that comes round regardless: each of those years owes a return, and an empty one is $300.00 plus HST per tax year.',
    'Whether the crew was let go, the truck was parked or sold, the work went to a competitor, or the business was folded into another corporation, the year is tested against jobs performed, deposits applied to them, any storage collected and whether a vehicle left. Schedules 100, 125, 141 and 50 are prepared and the return goes electronically. A year with a job in it goes to the full service.',
  ),
  'notnil_h': 'What an Unfiled Year Costs a Moving Corporation',
  'notnil_boxes': [
    (
      'An Empty Season Is Still a Year',
      'An empty diary changes the numbers in the return, not the fact of it.',
    ),
    (
      'Deposits Complicate the Picture',
      'Money taken for jobs that never ran has to be accounted for, and that is harder years later with nothing filed.',
    ),
    (
      'Insurers and Brokers Check Standing',
      'Cargo cover and broker onboarding both look at the corporate record, and gaps draw questions.',
    ),
    (
      'The Truck Has to Be Reckoned With',
      'Nothing about the truck is settled until it leaves the corporation, and settling it means the years are filed.',
    ),
  ],
  'notnil_text': (
    'These corporations usually stay alive because the truck is in them, or because the plan is to run again in the spring. Both are fair reasons and neither stops the year end arriving.',
    'A year in which no job ran is $300.00 plus HST per tax year. Several outstanding years are worked as one piece and sent in date order, so the deposit and truck figures line up.',
  ),
  'sched_h': 'Which T2 Schedules a Moving Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'The truck, dollies and blankets, deposits still held against future jobs and any shareholder balance all appear here.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Revenue nil, costs nil: the shape of a year in which the truck did not leave the yard.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'A short checklist recording how the figures were arrived at and by whom.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Every holding of 10% or more, often two partners who bought the truck together.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'A first-filing schedule only; it never repeats.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the truck is owned',
      'While the truck, trailer and dollies are owned they run down Schedule 8, used or idle.',
    ),
  ],
  'sched_note': 'Source: the T2 filing requirements published by the Canada Revenue Agency, read against a moving corporation with no job in the tax year. Reviewed 23 November 2026.',
  'sched_boxes': [
    (
      'A Deposit Earns When the Job Runs',
      'Money held against a move that has not happened sits on Schedule 100 as an amount owed. The year the move happens is the year it is revenue.',
    ),
    (
      'Storage Collected Is Rent',
      'Where the corporation charges to keep someone’s goods, that is rent received and the year is not nil.',
    ),
    (
      'Helping on Someone Else’s Job Is Personal',
      'A day’s work for another mover, paid to you, is personal income and leaves the corporate year empty.',
    ),
  ],
  'chk_yes': [
    'The corporation performed no move, delivery or storage in the year',
    'No deposit held from an earlier booking was applied to a job',
    'No storage or holding fee was collected by it',
    'No truck, trailer or dolly of its was sold',
    'No interest arrived on anything it banked',
  ],
  'chk_no': [
    'A move ran, even one booked and paid for the year before',
    'Money held from an earlier booking was earned when the move happened',
    'Storage was charged on goods held for a customer',
    'A truck, trailer or dolly set left by sale or write-off',
    'A cancellation fee was kept out of a customer deposit',
  ],
  'chk_both': [
    'Twelve months on, another return falls due',
    'No return goes without a signed T183CORP behind it',
    'Schedule 50 names anyone holding ten per cent or more',
    'Vehicle registration and plates are renewed separately',
    'Dissolution waits on a clearance certificate',
  ],
  'why_h': 'Why Moving Corporations Use This Service',
  'why': [
    (
      'Built for the Year Nothing Moved',
      'A parked truck, a wound-down crew, a season given to someone else. Those are the years this fee is for.',
    ),
    (
      'Deposits Are Checked Before the Price',
      'Whether money held earlier was applied to a job in the year is the usual reason one of these is not nil, so it is tested first.',
    ),
    (
      'One Figure Each Empty Year',
      'One price for a quiet year, $300.00 plus HST per tax year, with no hourly billing.',
    ),
    (
      'Working Years Go to the Full Return',
      'Once a job ran, the year belongs to the full corporate service at the higher fee.',
    ),
  ],
  'strip': [
    (
      'A Truck in a Yard Still Files',
      'Dispatch stopping does not stop the year end.',
    ),
    (
      'In the Order They Fell',
      'Deposits only line up when the years go in order.',
    ),
    (
      'Signed Without a Visit',
      'The authorisations are handled online, one per year.',
    ),
  ],
  'svc_h': 'What a Moving Corporation Usually Needs Next',
  'proc_h': 'How a Moving Corporation Files',
  'proc_lede': 'Four steps from the filing form. Deposits are dealt with first because they decide the year.',
  'proc_note': 'The deposit question is usually the only awkward one:',
  'steps': [
    (
      'Trace the Deposits',
      'Money held from earlier bookings, and whether any of it was applied to a job in the year, is settled before the year is called nil.',
    ),
    (
      'Confirm No Job Ran',
      'Moves performed, deliveries made and storage collected are all measured, however small the invoice.',
    ),
    (
      'Compile the Return',
      'The return itself: Schedules 100, 125, 141 and 50, Schedule 24 if it is the first, and Schedule 8 for as long as the truck is on the books.',
    ),
    (
      'Sign Per Year, Then Transmit',
      'One T183CORP per year. Once they are signed the returns leave together, and the Agency confirms inside 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for a Moving Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'No job run and no deposit applied makes the year $300.00 plus HST per tax year. That price buys the T2, the GIFI schedules where required, Schedule 50, Schedule 24 on a first return, the T183CORP package with secure e-signing, CPA review before transmission, electronic transmission by a registered EFILE electronic filer, one corrected transmission where the Agency rejects the first, and the CRA confirmation emailed within 3 business days. A year in which a move was billed, storage was collected or the truck was sold is $350.00 plus HST per year at gondaliyacpa.ca.',
  'geo_h': 'Moving Corporation Filing Across Canada',
  'cta_h': 'File the Years the Truck Did Not Leave the Yard',
  'faq': [
    (
      'We took no bookings last year. Is a return still required?',
      'It is. The corporation reaches a year end whether or not anything was booked, and the return for an empty year reports no revenue.',
    ),
    (
      'A deposit from two years ago paid for a move last spring. Which year?',
      'The year the move ran, because that is when it was earned. The year the deposit was taken held a liability rather than revenue.',
    ),
    (
      'We still hold deposits for jobs that never happened. Does that matter?',
      'Not for whether the year is nil. They sit on the balance sheet as amounts owed until the job runs or the money is returned.',
    ),
    (
      'We charge a customer to store their things. Is the corporation nil?',
      'No. Storage collected is rent received, which makes the corporation not nil for that year and the return an ordinary one at $350.00 plus HST per year at gondaliyacpa.ca.',
    ),
    (
      'The truck was sold mid-year. What happens to that year?',
      'It is reported as a disposition, at a gain, a loss or neither. That one year is a full return and the rest can be nil.',
    ),
    (
      'I helped another mover for cash on a few weekends. Does that count?',
      'Not against the corporation, where they paid you rather than it. That income is reported personally.',
    ),
    (
      'We kept a cancellation fee from a deposit. Nil or not?',
      'Not nil. A fee kept by the corporation is its revenue in the year it was kept.',
    ),
    (
      'The truck is parked but insured and plated. Does that create income?',
      'No. Costs carried on an idle vehicle do not make a year active, and the truck carries on down Schedule 8 while it is owned.',
    ),
    (
      'Five years were never filed. Is that recoverable?',
      'Yes. A return and an authorisation for each year, $300.00 plus HST per tax year, worked through in date order.',
    ),
    (
      'How does winding this corporation up actually run?',
      'Outstanding returns, then dissolution, then a final T2 within six months. Any truck still owned is disposed of on the way out, in the year it leaves.',
    ),
  ],
 },

 'cleaning-corporations': {
  'name': 'Cleaning Corporations',
  'short': 'cleaning corporation',
  'plural': 'cleaning corporations',
  'kw': 'nil t2 for cleaning corporation',
  'title': 'Cleaning Corporation Nil T2 | Years Without Contracts',
  'desc': 'A cleaning corporation files a T2 for every year it exists. Why one janitorial contract still invoicing ends the nil year, and the cost per year.',
  'h1': 'Nil T2 Filing for Cleaning Corporations',
  'lede': 'One site still on a monthly contract is enough to decide the year. Where every contract had ended and nothing was invoiced, the return is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Cleaning Corporations',
  'intro': (
    'Cleaning corporations wind down one contract at a time, which is why the last one tends to outlive the business. A single office still invoiced monthly makes the whole year an earning year. Where the contracts had genuinely all ended, the year is $300.00 plus HST per tax year.',
    'Whether the staff were let go, the contracts went to another company, the work moved into a new corporation, or you clean a few houses in your own name now, the year is tested against what the corporation invoiced, anything a subcontractor was paid through it, and whether equipment left. Schedules 100, 125, 141 and 50 are prepared and the return is transmitted electronically. An invoicing year goes to the full service.',
  ),
  'notnil_h': 'What an Unfiled Year Costs a Cleaning Corporation',
  'notnil_boxes': [
    (
      'Losing the Contracts Is Not Closing',
      'An empty client list changes what goes in the return. The corporation keeps reaching year ends until it is dissolved.',
    ),
    (
      'There Is Nothing to Prompt You',
      'No premises, no lease and few assets means nothing arrives in the post to remind anyone, and the years pile up unnoticed.',
    ),
    (
      'Tenders Ask for the Record',
      'A facilities buyer or property manager will pull the corporate record before awarding a contract, and gaps are visible there.',
    ),
    (
      'An Open Payroll Account Keeps Running',
      'A company that employed cleaners usually left the account open, and it has obligations of its own alongside the T2.',
    ),
  ],
  'notnil_text': (
    'What keeps these corporations alive is usually the hope of bidding again, or an open payroll account nobody has closed. Each year of waiting is a tax year with a return behind it.',
    'A year with nothing invoiced is $300.00 plus HST per tax year. Outstanding years are worked as a set from the earliest forward so each opening balance agrees with the one before.',
  ),
  'sched_h': 'Which T2 Schedules a Cleaning Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'Machines and vacuums, supplies still in a store room, any amount owing to a shareholder and retained profit all sit here.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Contract revenue nil, wages nil, which is what a year without a live site reports.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'Filed with the two GIFI schedules and records who assembled them.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Holders of 10% or more, commonly a husband and wife who ran the rounds themselves.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'Required on the first return the corporation ever files, and on no other.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'Only where equipment is held',
      'Floor machines, a pressure washer and a van are depreciable property. A corporation with only mops and buckets may have none.',
    ),
  ],
  'sched_note': 'Source: the Canada Revenue Agency, on what accompanies a T2, measured against a cleaning corporation holding no live contract. Reviewed 23 November 2026.',
  'sched_boxes': [
    (
      'One Monthly Invoice Decides It',
      'A single site still billed makes the whole tax year an earning year. There is no threshold below which it stops counting.',
    ),
    (
      'Supplies on a Shelf Are an Asset',
      'Chemicals and consumables on the shelf are an asset on Schedule 100 until a job uses them up.',
    ),
    (
      'Houses Cleaned Personally Stay Personal',
      'Money a householder pays you directly belongs on your personal return, leaving the corporate year empty.',
    ),
  ],
  'chk_yes': [
    'Not one contract or one-off clean was invoiced by the corporation',
    'No subcontract cleaner was paid through it',
    'No equipment, van or machine belonging to it was sold',
    'No supplies were sold on to another operator',
    'No interest was credited to it during the year',
  ],
  'chk_no': [
    'A site was invoiced, even for a single month',
    'A one-off or move-out clean was billed by it',
    'A machine, a van or a floor polisher was disposed of',
    'Leftover supplies were sold to another cleaning company',
    'A client list or contract was transferred for value',
  ],
  'chk_both': [
    'There is a return for each tax year the corporation stays registered',
    'There is a T183CORP behind each of those returns before it moves',
    'There is Schedule 50 disclosure once a holding reaches 10%',
    'There are payroll and sales tax accounts running on their own cycles',
    'There is a clearance certificate to get before dissolving',
  ],
  'why_h': 'Why Cleaning Corporations Use This Service',
  'why': [
    (
      'For the Year After the Last Contract',
      'The contracts gone, the staff gone, the corporation still there. That is the year this fee is written for.',
    ),
    (
      'Contracts Are Checked Before Anything Else',
      'One site still invoicing monthly is the usual culprit, and it is checked before any price is given.',
    ),
    (
      'The Same Amount Per Quiet Year',
      'The price per quiet year holds at $300.00 plus HST per tax year, one year or seven.',
    ),
    (
      'Invoicing Years Are Quoted as They Are',
      'Where a site was invoiced, the year goes to the full corporate return at the higher fee.',
    ),
  ],
  'strip': [
    (
      'No Premises, Same Duty',
      'A corporation with nowhere to be still reaches a year end.',
    ),
    (
      'Earliest to Latest',
      'Retained profit only reconciles if the returns go in that order.',
    ),
    (
      'Authorised in One Session',
      'Signing a run of years takes one sitting.',
    ),
  ],
  'svc_h': 'What a Cleaning Corporation Usually Needs Next',
  'proc_h': 'How a Cleaning Corporation Files a Nil Year',
  'proc_lede': 'Four steps from the filing form. Step one is a list of who was invoiced.',
  'proc_note': 'Invoicing software usually answers step one in a minute:',
  'steps': [
    (
      'List What Was Invoiced',
      'Contracts, one-off cleans and anything billed to another operator are measured before the year is treated as nil.',
    ),
    (
      'Note the Payroll Account',
      'Any payroll or supplier account still open is noted, so its own obligations are not mixed up with the corporate return.',
    ),
    (
      'Produce the Return',
      'Schedules 100, 125, 141 and 50 are drawn for the year, Schedule 24 if the corporation has not filed before, and Schedule 8 where equipment remains.',
    ),
    (
      'Authorise and File the Set',
      'A T183CORP per year is signed in the portal, after which the returns are sent and confirmed inside 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for a Cleaning Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'With no site invoiced, the year is $300.00 plus HST per tax year. The price takes in the T2, the GIFI schedules where required, Schedule 50, Schedule 24 on a first return, the T183CORP package with secure e-signing, CPA review before transmission, electronic transmission by a registered EFILE electronic filer, one corrected transmission where the Agency rejects the first, and the CRA confirmation emailed within 3 business days. Where a contract billed or a machine was sold, that year is $350.00 plus HST per year at gondaliyacpa.ca.',
  'geo_h': 'Cleaning Corporation Filing Across Canada',
  'cta_h': 'File the Years With No Sites on the Books',
  'faq': [
    (
      'The last contract ended two years ago. Are returns still owed?',
      'Yes, for every year the corporation remains registered. Losing the contracts ends the trading rather than the tax years.',
    ),
    (
      'One small office was still billed monthly. Is the year nil?',
      'No. A single site invoiced makes the whole year an earning year, so it is an ordinary return at $350.00 plus HST per year at gondaliyacpa.ca.',
    ),
    (
      'I clean a handful of houses under my own name now. Is that the corporation’s income?',
      'Not where the householders pay you and not the corporation. That is income on your own return.',
    ),
    (
      'Our payroll account is still open with no employees. Nil T2 or not?',
      'The T2 can still be nil. The payroll account has its own filings to deal with, separately from the corporate return.',
    ),
    (
      'We sold the floor machines to another company. Which year?',
      'That year reports a disposition, at a gain or a loss. It becomes a full return rather than a nil one.',
    ),
    (
      'There are boxes of chemicals in a storage unit. Does that count?',
      'Holding them does not. Unused supplies are an asset on the balance sheet until they are used or written off.',
    ),
    (
      'A client paid an invoice from an earlier year during this one. What then?',
      'Which year the revenue belongs to depends on when it was earned rather than paid. Either way, a year carrying that invoice is not nil.',
    ),
    (
      'The work moved into a new corporation. Does the old one keep filing?',
      'It does, until it is dissolved. Anything moved between the two corporations is reportable in the year it moved.',
    ),
    (
      'Four years are outstanding. How does that work?',
      'Each outstanding year is its own return and its own authorisation at $300.00 plus HST per tax year, worked oldest first.',
    ),
    (
      'How do we close the corporation properly?',
      'The unfiled years go in first, then the dissolution, then a final T2 inside six months of it. Clearance is held back while any year is missing.',
    ),
  ],
 },

 'hvac-corporations': {
  'name': 'HVAC Corporations',
  'short': 'HVAC corporation',
  'plural': 'HVAC corporations',
  'kw': 'nil t2 for hvac corporation',
  'title': 'HVAC Corporation Nil T2 | Years With No Calls',
  'desc': 'An HVAC corporation files for every tax year it exists. Why a maintenance agreement still renewing ends the nil year, and what it costs.',
  'h1': 'Nil T2 Filing for HVAC Corporations',
  'lede': 'Look at the maintenance agreements first. One still renewing is revenue, and the year is not nil. With none renewed and no call attended, the return is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for HVAC Corporations',
  'intro': (
    'An HVAC corporation rarely stops all at once. Annual maintenance agreements renew on their own, a warranty callback or two comes in, and the corporation reaches a year end with a return due behind it. Where the year holds none of that, it is $300.00 plus HST per tax year.',
    'Whether you went to work for a larger shop, the van was sold, the licence is held while you decide, or the business was continued in another corporation, the year is tested against service calls and installations billed, maintenance agreements renewed, parts sold on and whether a vehicle left. Schedules 100, 125, 141 and 50 are prepared and the return goes electronically. A year with revenue goes to the full service.',
  ),
  'notnil_h': 'What an Unfiled Year Costs an HVAC Corporation',
  'notnil_boxes': [
    (
      'A Quiet Year Is Still a Year',
      'No calls attended changes the figures on the return, not whether the corporation reached a year end.',
    ),
    (
      'Warranty Work Costs and Earns Nothing',
      'A callback under warranty takes a day and bills nobody, which is exactly the kind of year people assume needs no return.',
    ),
    (
      'Distributors and Insurers Look',
      'Opening a supply account again, or renewing liability cover, puts the corporate standing in front of someone.',
    ),
    (
      'The Van and Tools Remain',
      'A vehicle and gauges in the corporation stay on the schedules until they are sold or taken out.',
    ),
  ],
  'notnil_text': (
    'Most of these corporations are kept because the licence and the tools are in them and the trade is worth returning to. That is sound, and each year of it is a tax year.',
    'A year with no calls and no agreement renewals is $300.00 plus HST per tax year. A run of them is prepared together and sent oldest first so the van and parts balances carry through.',
  ),
  'sched_h': 'Which T2 Schedules an HVAC Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'The van, gauges and recovery equipment, parts still on the shelf and any shareholder balance all sit on the balance sheet.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Both GIFI figures at nil: no service or install billed, nothing claimed against it.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'Required alongside them; it records the preparer and the basis.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Anyone at 10% or more of the shares, usually the licensed technician who owns the company.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'Goes in once, when the corporation files for the first time.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the van is owned',
      'Van, gauges, pumps and recovery machines stay on Schedule 8 while owned, whether or not they were used.',
    ),
  ],
  'sched_note': 'Source: Canada Revenue Agency requirements for the T2 and its schedules, taken against an HVAC corporation that attended no call. Reviewed 23 November 2026.',
  'sched_boxes': [
    (
      'An Agreement That Renews Is Revenue',
      'A maintenance plan billed annually keeps charging without anyone arranging it. One renewal in the year and the return is an ordinary one.',
    ),
    (
      'Parts on the Shelf Are an Asset',
      'Filters and motors bought for a job that never happened are stock, carried on Schedule 100 until fitted.',
    ),
    (
      'Working for Another Shop Is Personal',
      'Wages or a day rate from a larger shop are taxed in your hands, which leaves the corporate year at nil.',
    ),
  ],
  'chk_yes': [
    'No service call or installation was billed by the corporation',
    'No maintenance agreement renewed or was charged in the year',
    'No parts or equipment were sold on to anyone',
    'Nothing it owned, van, gauges or recovery machine, was sold',
    'No account in its name earned interest',
  ],
  'chk_no': [
    'A maintenance agreement renewed and was charged',
    'A service call, repair or install was invoiced',
    'Parts were sold on to another contractor or a homeowner',
    'The van or a set of equipment was sold or traded in',
    'A manufacturer paid a rebate or a warranty allowance',
  ],
  'chk_both': [
    'No year the corporation lives through is exempt from a return',
    'A T183CORP authorisation is needed for each return before it goes',
    'Schedule 50 is required wherever someone holds 10% or more',
    'The trade licence and liability cover renew on their own cycles',
    'A clearance certificate is required before the corporation closes',
  ],
  'why_h': 'Why HVAC Corporations Use This Service',
  'why': [
    (
      'Written for the Year Off the Tools',
      'A year working for a larger shop, a year with the van parked, a year deciding. Those are what this fee covers.',
    ),
    (
      'Agreements Are Checked Before the Price',
      'An agreement that renews itself is what most often ends one of these years, so it is settled first.',
    ),
    (
      'One Rate, Each Quiet Year',
      'A quiet year costs $300.00 plus HST per tax year, with nothing billed by the hour.',
    ),
    (
      'Working Years Are Priced as Such',
      'A year that attended calls or renewed an agreement is handled as a full corporate return at the higher fee.',
    ),
  ],
  'strip': [
    (
      'A Parked Van, a Live Company',
      'Nothing about an idle vehicle stops the year end.',
    ),
    (
      'Oldest Return Leads',
      'Parts and van values only reconcile in date order.',
    ),
    (
      'Nothing to Drop Off',
      'Each year is authorised in a portal, not at a counter.',
    ),
  ],
  'svc_h': 'What an HVAC Corporation Usually Needs Next',
  'proc_h': 'How an HVAC Corporation Files',
  'proc_lede': 'Four steps, beginning and mostly ending with the maintenance agreements.',
  'proc_note': 'Agreement billing is where to start:',
  'steps': [
    (
      'Check the Maintenance Agreements',
      'Plans that renewed, calls attended and installs billed are all measured before the year is treated as nil.',
    ),
    (
      'Account for Parts and Equipment',
      'Stock sold on and any van or machine disposed of belong to their own year, which rules that year out of the nil price.',
    ),
    (
      'Assemble the Schedules',
      'Schedules 100, 125 and 141 with Schedule 50, plus Schedule 24 where no return has gone before, and Schedule 8 for as long as the van is owned.',
    ),
    (
      'Authorise Year by Year',
      'Sign the T183CORP for each year; the set then goes electronically, with confirmation inside 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for an HVAC Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'No call attended and no agreement renewed puts the year at $300.00 plus HST per tax year. That fee carries the T2, the GIFI schedules where required, Schedule 50, Schedule 24 on a first return, the T183CORP package with secure e-signing, CPA review before transmission, electronic transmission by a registered EFILE electronic filer, one corrected transmission where the Agency rejects the first, and the CRA confirmation emailed within 3 business days. Where a call was billed, an agreement renewed or equipment was sold, the year is $350.00 plus HST per year at gondaliyacpa.ca.',
  'geo_h': 'HVAC Corporation Filing Across Canada',
  'cta_h': 'File the Years the Van Stayed Home',
  'faq': [
    (
      'I worked for another contractor all year. Does my corporation file?',
      'Yes, until it is dissolved. Being paid by someone else is personal income and does not make the corporate year active.',
    ),
    (
      'Two maintenance agreements renewed automatically. Is the year nil?',
      'No. A renewal billed by the corporation is revenue, which puts that year at $350.00 plus HST per year at gondaliyacpa.ca.',
    ),
    (
      'I attended a warranty callback and charged nobody. Nil or not?',
      'It can still be nil. Work done without billing produces no revenue, so the year reports none, provided nothing else came in.',
    ),
    (
      'There are parts on the shelf from the last job. Do they matter?',
      'Only on the balance sheet. Unfitted stock is an asset until it goes into a job or is written off.',
    ),
    (
      'We sold the van and the gauges. Which year is affected?',
      'In the year of the sale, as a disposition. What it fetched against its remaining cost decides the figure.',
    ),
    (
      'A manufacturer sent a rebate cheque. Does that end the nil year?',
      'Yes. A rebate or allowance received by the corporation is income to it in the year it arrived.',
    ),
    (
      'My trade licence is current but unused. Does holding it count?',
      'No. A licence held is not activity. It renews on its own cycle and has no bearing on whether the corporate year was nil.',
    ),
    (
      'I sold a few leftover parts to a friend in the trade. Is the year nil?',
      'Not if the corporation was paid. A sale of stock is revenue to it, however small.',
    ),
    (
      'There are five unfiled years. Can they go in as one job?',
      'Yes. Five unfiled years are five returns at $300.00 plus HST per tax year, authorised one by one and filed in sequence.',
    ),
    (
      'What order do the van, the dissolution and the final return come in?',
      'The returns, then the van out as a disposition in its year, then dissolution and a final T2 within six months. Clearance waits on all of it.',
    ),
  ],
 },

 'plumbing-corporations': {
  'name': 'Plumbing Corporations',
  'short': 'plumbing corporation',
  'plural': 'plumbing corporations',
  'kw': 'nil t2 for plumbing corporation',
  'title': 'Plumbing Corporation Nil T2 | Years With No Work',
  'desc': 'A plumbing corporation files a T2 for every year it exists. Why a trailing rental commission ends the nil year, and the cost per year.',
  'h1': 'Nil T2 Filing for Plumbing Corporations',
  'lede': 'Trailing commissions are what trip this one up. A water heater rental signed years ago can still be paying the corporation. Where nothing arrived at all, the year is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Plumbing Corporations',
  'intro': (
    'A plumbing corporation can put down the tools and still be taking money in. Commissions on rentals or referrals set up years ago keep arriving on their own schedule, so another year end comes round with a return owing behind it. Where none of that happened, the price is $300.00 plus HST per tax year.',
    'Took a job with a bigger outfit, retired the van, held the licence while you decided, or carried the trade on through a different corporation: in each case the test is the same, against work invoiced, callouts billed, commissions and referral money received, and anything that left the corporation. The two GIFI schedules go in with Schedule 141 and Schedule 50, and the whole return is transmitted electronically. Any year holding money is priced as a full return instead.',
  ),
  'notnil_h': 'What an Unfiled Year Costs a Plumbing Corporation',
  'notnil_boxes': [
    (
      'Down Tools Is Not Dissolved',
      'Putting the tools away does not end the filing year. Only dissolution does.',
    ),
    (
      'Commissions Arrive Unannounced',
      'A payment on something arranged years ago can land in a year nobody was watching, and it makes that year an earning one.',
    ),
    (
      'Permits and Supply Accounts Check Standing',
      'Pull a permit again, or reopen an account at the wholesaler, and somebody reads the corporate record.',
    ),
    (
      'Tools and the Van Are on the Books',
      'Tools and a van inside the corporation are its property until sold or taken out, and that shows on the schedules.',
    ),
  ],
  'notnil_text': (
    'The licence and the tools are usually why the corporation is kept, and both are good reasons. Neither of them changes the fact that a year end arrives every twelve months with a return attached.',
    'A year with nothing received is $300.00 plus HST per tax year. Where several are outstanding they are prepared as one job and transmitted from the earliest, so the tool and van values follow correctly.',
  ),
  'sched_h': 'Which T2 Schedules a Plumbing Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'The van, the tools, fittings still in stock and any balance owing to a shareholder stay on the balance sheet through a quiet year.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Work revenue nil, costs nil, which is the whole of a year with no callouts.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'The checklist that says who drew the figures up and on what basis.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Each holder of 10% or more, in most cases the licensed plumber alone.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'One filing only, the corporation’s first, and never again.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the tools are owned',
      'Owned tools and the van carry capital cost allowance until they are gone.',
    ),
  ],
  'sched_note': 'Source: the Canada Revenue Agency’s published T2 requirements, weighed against a plumbing corporation that invoiced nothing in the year. Reviewed 23 November 2026.',
  'sched_boxes': [
    (
      'A Trailing Commission Is Income',
      'A payment on a rental or a referral arranged in an earlier year is revenue in the year it is received, and it makes that year an ordinary return.',
    ),
    (
      'Stock in the Van Is Not Revenue',
      'Fittings in the van that never got installed are stock, not revenue.',
    ),
    (
      'Side Work in Your Own Name Is Yours',
      'A homeowner paying you and not the corporation puts that money on your own return.',
    ),
  ],
  'chk_yes': [
    'The corporation raised no invoice for work in the year',
    'No commission on a rental or referral was received by it',
    'It sold no fittings, fixtures or materials to anyone',
    'No van, camera or power tool of its changed hands',
    'No account of its paid any interest',
  ],
  'chk_no': [
    'A commission or referral payment arrived from an earlier arrangement',
    'A job, callout or emergency visit was invoiced',
    'Stock or fixtures were sold on to another trade',
    'A van, tool set or camera went out by sale or write-off',
    'A holdback released on a job finished in an earlier year',
  ],
  'chk_both': [
    'Each tax year the corporation reaches calls for a return of its own',
    'Every return calls for an authorised T183CORP before transmission',
    'Any 10% shareholding calls for Schedule 50 disclosure',
    'The trade licence and the insurance run on cycles of their own',
    'Dissolution calls for a clearance certificate first',
  ],
  'why_h': 'Why Plumbing Corporations Use This Service',
  'why': [
    (
      'For the Years the Tools Were Down',
      'A year employed elsewhere, a year retired from the trade, a year holding the licence. Those are what this fee is for.',
    ),
    (
      'Trailing Payments Are Looked For First',
      'A commission landing unannounced is what most often takes one of these years out of nil, so it is looked for before any price.',
    ),
    (
      'A Single Amount Per Year',
      'Nothing received means $300.00 plus HST per tax year, however many years are outstanding.',
    ),
    (
      'Earning Years Are Handled Elsewhere',
      'Invoice something, take a commission, and the year moves to the full corporate service at the higher fee.',
    ),
  ],
  'strip': [
    (
      'Tools Down, Year End Up',
      'The calendar does not wait on the trade.',
    ),
    (
      'Earliest Year, Then the Rest',
      'Tool and stock values only carry if the order holds.',
    ),
    (
      'No Trip Required',
      'Authorising a year is a browser and a few minutes.',
    ),
  ],
  'svc_h': 'What a Plumbing Corporation Usually Needs Next',
  'proc_h': 'How a Plumbing Corporation Files a Nil Year',
  'proc_lede': 'The filing form runs to four questions. Money that showed up unasked is the one that matters.',
  'proc_note': 'Step one is a look down a year of deposits:',
  'steps': [
    (
      'Look for Money That Arrived',
      'Invoices raised, callouts billed, commissions, referral payments and released holdbacks are all measured before the year is called nil.',
    ),
    (
      'Deal With Stock and Tools',
      'Stock passed on, and a van or tool gone, are events of their own year, and that year prices as an ordinary return.',
    ),
    (
      'Draw Up the Return',
      'Schedules 100, 125, 141 and 50, with Schedule 24 where it is the first return and Schedule 8 while the tools are owned.',
    ),
    (
      'Sign Each Year and Transmit',
      'Every year needs its own signed T183CORP. The filings then go, and confirmation follows inside 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for a Plumbing Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'Nothing invoiced and nothing received leaves a $300.00 plus HST per tax year filing. Behind the figure sit the T2, the GIFI schedules where required, Schedule 50, Schedule 24 on a first return, the T183CORP package with secure e-signing, CPA review before transmission, electronic transmission by a registered EFILE electronic filer, one corrected transmission where the Agency rejects the first, and the CRA confirmation emailed within 3 business days. Any year with billed work, a commission landing or a tool going out is priced at gondaliyacpa.ca, where the rate is $350.00 plus HST per year.',
  'geo_h': 'Plumbing Corporation Filing Across Canada',
  'cta_h': 'File the Years Nothing Was Invoiced',
  'faq': [
    (
      'I have been employed by another plumber all year. Do I still file?',
      'The corporation does, for as long as it exists. Your wages are personal and leave the corporate year untouched.',
    ),
    (
      'A rental commission still pays us each quarter. Is the year nil?',
      'No. A commission belongs to the corporation in the year it lands, which prices that year at gondaliyacpa.ca, at $350.00 plus HST per year.',
    ),
    (
      'Homeowners pay me directly for small jobs now. Is that the corporation’s?',
      'Not when the householder pays you and not the company. It is your own income, on your own return.',
    ),
    (
      'A holdback from an old job was released during the year. What happens?',
      'Money received by the corporation is reported in the year it arrived, which makes that year a full return rather than a nil one.',
    ),
    (
      'The van and tools are sitting in a garage. Does owning them count?',
      'No. Ownership alone keeps them on Schedule 8 and nothing more. A figure appears in a year only when one goes.',
    ),
    (
      'The drain camera went to another plumber. Does that spoil the year?',
      'That year, no. Disposing of a tool puts a gain or a loss on the return, whichever way it fell.',
    ),
    (
      'My licence is current but I pulled no permits. Is the year nil?',
      'It can be. A licence held and unused earns nothing, and renewal is a separate matter from the corporate return.',
    ),
    (
      'There are fittings in the van worth a few thousand dollars. Does that matter?',
      'Only as an asset. Unused stock sits on the balance sheet until it is installed or sold.',
    ),
    (
      'Can seven unfiled years all be dealt with?',
      'They can. Seven years means seven returns, each at $300.00 plus HST per tax year, filed from the earliest.',
    ),
    (
      'What has to happen before the corporation is dissolved?',
      'Returns first, the van and tools out as a disposition in their year, then a final T2 six months after dissolution. Nothing clears until the years are in.',
    ),
  ],
 },

 'electrical-contracting-corporations': {
  'name': 'Electrical Contracting Corporations',
  'short': 'electrical contracting corporation',
  'plural': 'electrical contracting corporations',
  'kw': 'nil t2 for electrical contracting corporation',
  'title': 'Electrical Contractor Nil T2 | Years With No Permits',
  'desc': 'An electrical contracting corporation files for every tax year it exists. Why a utility incentive ends the nil year, and what the return costs.',
  'h1': 'Nil T2 Filing for Electrical Contracting Corporations',
  'lede': 'Incentive money is the thing that catches this one. An efficiency rebate on a job finished long ago can arrive in a year nothing else did. With nothing received at all, the year is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Electrical Contracting Corporations',
  'intro': (
    'An electrical contracting corporation can pull no permit for a whole year and still take money in. Utility and efficiency-program incentives are paid on their own timetable, long after the work was energised, and the corporation reaches a year end with a return owing behind it. A year that received none of it is $300.00 plus HST per tax year.',
    'The reason hardly matters. A move to a larger shop as an employee, a licence held while the market is watched, a van sold, the work carried on through another corporation: the test does not change. What is read is the permit record, the service billing, any incentive or rebate banked, and whether anything owned left the company. The two GIFI schedules, the notes checklist and the shareholder schedule go in together and the whole thing is transmitted. A year that took money in is priced as a full return instead.',
  ),
  'notnil_h': 'What an Unfiled Year Costs an Electrical Contracting Corporation',
  'notnil_boxes': [
    (
      'A Licence Held Is a Company Alive',
      'The contractor licence sits in the corporation, and a corporation that exists reaches a year end every twelve months.',
    ),
    (
      'Incentives Arrive Years Later',
      'Efficiency money can be approved two seasons after the work was energised, and it lands in whatever year it lands in.',
    ),
    (
      'The Safety Authority and the Insurer Look',
      'Renewing the licence, or taking out liability cover again, puts the corporate standing in front of someone who reads it.',
    ),
    (
      'Benders and Testers Stay on the Books',
      'A van, a bender, meters and testers are carried as the corporation’s property until the day they go.',
    ),
  ],
  'notnil_text': (
    'The licence and the testers are what keep these companies registered, and a trade licence is not given up lightly. Neither fact moves a year end.',
    'Where no permit was pulled and no incentive banked, that year is $300.00 plus HST per tax year. A run of them is sent earliest first so the equipment figures line up from one to the next.',
  ),
  'sched_h': 'Which T2 Schedules an Electrical Contracting Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'Share capital, retained profit, the van and the testers, cable not yet installed, and anything owed to a shareholder.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Contract and service revenue at nil against nil costs, which is what a year without a permit reports.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'Goes alongside the two GIFI schedules and names who compiled them.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Anyone holding a tenth of the shares or more, which on these is usually the master electrician alone.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'Carried by the very first return the corporation files, and by no other.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the tools are owned',
      'The van, benders, meters and testers run down Schedule 8 for as long as the corporation owns them, used or not.',
    ),
  ],
  'sched_note': 'Source: Canada Revenue Agency guidance on what a T2 return carries, applied to an electrical contracting corporation that pulled no permit in the tax year. Reviewed 25 November 2026.',
  'sched_boxes': [
    (
      'An Incentive Payment Is Revenue',
      'Efficiency money banked by the company is its revenue, whenever the circuit was actually run.',
    ),
    (
      'Wire on the Shelf Is an Asset',
      'Cable, devices and panels bought and never installed sit on Schedule 100 until they go into a job or are written off.',
    ),
    (
      'Wages From a Larger Shop Are Yours',
      'Where a bigger contractor paid you as an employee, that money is taxed in your hands and the corporate year can be nil.',
    ),
  ],
  'chk_yes': [
    'No permit was pulled and no work energised for it',
    'Not a dollar of incentive, rebate or allowance was banked by it',
    'No inspection attendance or callout was charged',
    'Nothing it owns was sold, traded or written off',
    'No interest reached any account of its',
  ],
  'chk_no': [
    'A utility or efficiency-program incentive was received',
    'A permit was pulled and the work invoiced',
    'A service call or an inspection attendance was billed',
    'Cable, devices or a panel went to another trade for money',
    'A van, a bender or a test set left the corporation',
  ],
  'chk_both': [
    'A return falls due at every year end, permits or none',
    'There is an authorised T183CORP behind each of those returns',
    'A tenth-share holding is reported on Schedule 50',
    'A contractor licence and a liability policy run on their own renewal dates',
    'Clearance has to be in hand before dissolution',
  ],
  'why_h': 'Why Electrical Contracting Corporations Use This Service',
  'why': [
    (
      'For the Year Without a Permit',
      'A year on another firm’s payroll. A year with the licence held and nothing booked. Those are the years the fee is written around.',
    ),
    (
      'Incentive Money Is Looked For First',
      'Rebate money arriving on its own schedule is what most often ends one of these years, so the deposits are read first.',
    ),
    (
      'The Same Figure Each Quiet Year',
      'Quiet years are $300.00 plus HST per tax year each. The count of them changes nothing.',
    ),
    (
      'Earning Years Go to the Full Return',
      'Energise a job or bank an incentive and the year goes to the full service at the higher fee.',
    ),
  ],
  'strip': [
    (
      'A Parked Van, a Live Licence',
      'Neither of them stops the year end.',
    ),
    (
      'Earliest Year Leads',
      'Equipment figures only agree in date order.',
    ),
    (
      'Signed in a Browser',
      'One authorisation per year, none of them on paper.',
    ),
  ],
  'svc_h': 'What an Electrical Contracting Corporation Usually Needs Next',
  'proc_h': 'How an Electrical Contracting Corporation Files',
  'proc_lede': 'Four questions on the filing form, and the first one is about money that arrived rather than work that was done.',
  'proc_note': 'A year of deposits answers most of the first question:',
  'steps': [
    (
      'Read the Year of Deposits',
      'Permits pulled, callouts billed, incentives banked and holdbacks released are counted first of all.',
    ),
    (
      'Account for Stock and Equipment',
      'Cable passed to another trade, or a tool sold, belongs to its own year, and that year prices as a full return.',
    ),
    (
      'Build the Return',
      'The T2 with its GIFI schedules and Schedule 50; Schedule 24 on a first filing; Schedule 8 while the van and the testers are owned.',
    ),
    (
      'Authorise and Transmit',
      'Sign one T183CORP per year. Confirmation follows inside 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for an Electrical Contracting Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'A year with no permit, no callout and no incentive prices at $300.00 plus HST per tax year. For that figure the return is reviewed by a CPA before it moves, transmitted electronically by a registered EFILE electronic filer, and confirmed by the CRA in an email within 3 business days. The same fee covers the T2 itself, the GIFI schedules where required, Schedule 50, Schedule 24 on a first return, the T183CORP package with secure e-signing, and one corrected transmission where the Agency rejects the first. Any year that took money in belongs to the full service at $350.00 plus HST per year, at gondaliyacpa.ca.',
  'geo_h': 'Electrical Contracting Corporation Filing Across Canada',
  'cta_h': 'File the Years No Permit Was Pulled',
  'faq': [
    (
      'I spent the year on a larger contractor’s payroll. Does my corporation file?',
      'It files, every year until it is dissolved. A wage is yours rather than the company’s.',
    ),
    (
      'An efficiency rebate came in on a job from two years ago. Is the year nil?',
      'No. An incentive is the corporation’s money in the year it lands, which prices that year at gondaliyacpa.ca, at $350.00 plus HST per year.',
    ),
    (
      'I did a small job for a neighbour and he paid me directly. Does that count?',
      'Not against the corporation. Where the customer paid you rather than it, that income belongs on your personal return.',
    ),
    (
      'The licence is current and I pulled nothing. Does that make the year active?',
      'It can be nil. Holding a licence earns nothing; renewing it is its own matter and says nothing about the corporate year.',
    ),
    (
      'The van and the testers were sold off. Which return shows that?',
      'The one for the year they went. Proceeds against what was left of the cost give the figure.',
    ),
    (
      'There is a reel of cable and a box of devices in the shop. Do they matter?',
      'On the balance sheet only. Cable and devices stay an asset until they are installed.',
    ),
    (
      'A general contractor released a holdback on an old job. What then?',
      'Then that year is not nil. Released holdback money is the corporation’s, in the year the cheque cleared.',
    ),
    (
      'Some leftover panels went to another electrician. Does that end the nil year?',
      'If the company took the money, yes. Selling stock is revenue to it at any size.',
    ),
    (
      'Eight years were never filed. Can they all be dealt with?',
      'Yes, all eight. One T2 and one T183CORP each, at $300.00 plus HST per tax year, oldest first.',
    ),
    (
      'We want to close the company. Where does that start?',
      'Open years in, equipment out as dispositions in their year, dissolution, then a final T2 within six months. Clearance comes last.',
    ),
  ],
 },

 'roofing-corporations': {
  'name': 'Roofing Corporations',
  'short': 'roofing corporation',
  'plural': 'roofing corporations',
  'kw': 'nil t2 for roofing corporation',
  'title': 'Roofing Corporation Nil T2 | Years With No Roofs',
  'desc': 'A roofing corporation files a T2 for every year it exists. Why selling scrap ends the nil year, and what the return costs per year.',
  'h1': 'Nil T2 Filing for Roofing Corporations',
  'lede': 'Scrap is what usually ends one of these years. A trailer of old flashing weighed in at a metal yard is a sale. Where nothing was roofed and nothing weighed in, the year is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Roofing Corporations',
  'intro': (
    'Roofing stops and starts with the weather, and a corporation can go a full year without a roof on it. What tends to happen in that year is small and easy to forget: a load of torn-off metal weighed in, a warranty callback that bills nobody, a few bundles sold to another crew. A year with none of it is $300.00 plus HST per tax year.',
    'Whether the crew was paid off, the season was given to a competitor, the truck was sold, or the work went into a newer corporation, the year is measured against roofs installed or repaired and invoiced, scrap or material sold on, any warranty allowance received and whether a vehicle or a hoist left. Schedules 100, 125, 141 and 50 are prepared and the return is transmitted electronically. A year with revenue in it goes to the full service.',
  ),
  'notnil_h': 'What an Unfiled Year Costs a Roofing Corporation',
  'notnil_boxes': [
    (
      'A Season Missed Is Not a Year Skipped',
      'No roofs changes the figures the return reports. Dissolution is the only thing that stops there being a return.',
    ),
    (
      'Warranty Work Earns Nothing and Still Happens',
      'A workmanship promise can pull a crew back onto a finished roof years later. The day costs money and raises no invoice.',
    ),
    (
      'Suppliers and Insurers Read the Record',
      'A supply account reopened, or roofing liability cover renewed, is read by somebody who looks at the filings.',
    ),
    (
      'The Truck and the Hoist Are Property',
      'A truck, a hoist and a compressor belong to the corporation until they are sold or taken out of it.',
    ),
  ],
  'notnil_text': (
    'What keeps these corporations alive is usually the plan to go again in the spring, or a workmanship warranty with years left to run on it. Both are good reasons to hold the company, and neither of them is a reason the return stops being due.',
    'A year with no roof and no scrap sale is $300.00 plus HST per tax year. Outstanding years go in date order so the stock and truck figures agree.',
  ),
  'sched_h': 'Which T2 Schedules a Roofing Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'The truck, the hoist and compressor, bundles and rolls still in the yard and any balance owing to a shareholder all appear here.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Revenue nil, costs nil: a year in which no roof was touched.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'A short checklist that records how the two GIFI schedules were put together and by whom.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Every holding at a tenth or more. On a two-partner roofing company that is two lines.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'Appears on the opening return and never repeats.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the truck is owned',
      'Truck, hoist, compressor and nail guns are depreciable property for as long as the corporation holds them.',
    ),
  ],
  'sched_note': 'Source: the Canada Revenue Agency, on what accompanies a T2, weighed against a roofing corporation that laid no roof in the year. Reviewed 25 November 2026.',
  'sched_boxes': [
    (
      'Scrap Weighed In Is a Sale',
      'A trailer of torn-off metal taken to a yard is a sale of material by the corporation, and the cheque is revenue in that year.',
    ),
    (
      'Bundles in the Yard Are Stock',
      'Shingles, rolls and flashing bought and never laid are an asset on Schedule 100 until they go on a roof or are written off.',
    ),
    (
      'Labouring for Another Crew Is Personal',
      'Days worked on another roofer’s job and paid to you are yours, which leaves the corporate year empty.',
    ),
  ],
  'chk_yes': [
    'No roof was installed, repaired or invoiced by the corporation',
    'No scrap metal or leftover material was sold by it',
    'No warranty allowance or supplier credit was received',
    'No truck, hoist or compressor left by sale',
    'Nothing in its name paid interest',
  ],
  'chk_no': [
    'Scrap metal or torn-off material was weighed in and paid for',
    'A roof went on, or a repair was billed to somebody',
    'Shingles or rolls went to another crew for money',
    'A manufacturer credit or warranty allowance arrived',
    'The truck, the hoist or a gun changed hands',
  ],
  'chk_both': [
    'No season off excuses a year end',
    'Each return waits on a signed T183CORP',
    'Schedule 50 lists holdings at a tenth or more',
    'The liability policy and any trade registration renew separately',
    'A clearance certificate comes before dissolution',
  ],
  'why_h': 'Why Roofing Corporations Use This Service',
  'why': [
    (
      'Built for the Season That Did Not Happen',
      'A year with the crew paid off, a year with the truck parked, a year spent working for somebody else. That is the year this fee is for.',
    ),
    (
      'The Scrap Question Comes Before the Price',
      'Whether anything was weighed in is settled first, because that is what most often turns one of these years into an earning one.',
    ),
    (
      'One Amount, However Many Years',
      'Each quiet season costs the same $300.00 plus HST per tax year.',
    ),
    (
      'Working Seasons Are Quoted as Such',
      'Lay a roof, weigh in scrap, and the year becomes an ordinary corporate return at the higher fee.',
    ),
  ],
  'strip': [
    (
      'No Roofs, Same Year End',
      'Weather stops the work, not the year end.',
    ),
    (
      'Oldest First, Always',
      'Stock and truck values only carry in that order.',
    ),
    (
      'Nothing to Post',
      'Each year is authorised on a screen.',
    ),
  ],
  'svc_h': 'What a Roofing Corporation Usually Needs Next',
  'proc_h': 'How a Roofing Corporation Files a Nil Year',
  'proc_lede': 'Four steps. Scrap and leftover material come first, because they are what usually end the year.',
  'proc_note': 'Weigh tickets and supplier credits are the awkward part:',
  'steps': [
    (
      'Check What Was Sold as Well as What Was Roofed',
      'Roofs invoiced, scrap weighed in, material passed to another crew and any warranty allowance are all measured before the year is called nil.',
    ),
    (
      'Settle the Truck and the Hoist',
      'A vehicle or a hoist sold, traded or written off belongs in the year it went, and that year is priced as a full return.',
    ),
    (
      'Assemble the Return',
      'The return itself, with the two GIFI schedules, the notes checklist and the shareholder schedule, plus capital cost allowance while the truck is held.',
    ),
    (
      'Sign Each Year, Then File',
      'A T183CORP a year, signed online. The Agency confirms inside 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for a Roofing Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'Nothing roofed and nothing weighed in leaves the year at $300.00 plus HST per tax year. Against that fee sit the T2, the GIFI schedules where required, Schedule 50, Schedule 24 on a first return, the T183CORP package with secure e-signing, CPA review before transmission, electronic transmission by a registered EFILE electronic filer, one corrected transmission where the Agency rejects the first, and the CRA confirmation emailed within 3 business days. Bill a roof, sell scrap or part with the truck and that year belongs at gondaliyacpa.ca, at $350.00 plus HST per year.',
  'geo_h': 'Roofing Corporation Filing Across Canada',
  'cta_h': 'File the Seasons That Never Started',
  'faq': [
    (
      'We did not put a roof on all year. Is a return still owed?',
      'Yes, for every year the corporation stays registered. An empty season changes what the return says, not whether it is due.',
    ),
    (
      'We weighed in a trailer of old flashing. Does that spoil the year?',
      'It does. Scrap paid for by a metal yard is a sale by the corporation, so the year is an ordinary return at $350.00 plus HST per year at gondaliyacpa.ca.',
    ),
    (
      'I went on another roofer’s crew for the season. Does that count?',
      'Not for the corporation. Wages or day rates paid to you are personal income and leave the corporate year empty.',
    ),
    (
      'There are bundles sitting in the yard. Are they income?',
      'No. Unlaid material is an asset on the balance sheet until it goes on a roof or is written off.',
    ),
    (
      'We went back under warranty and billed nobody. Does that year stay nil?',
      'It can. A callback that bills nobody adds no revenue, so a year of warranty work alone still reports nil, provided nothing was sold.',
    ),
    (
      'A manufacturer paid us a warranty allowance. What happens?',
      'An allowance paid to the corporation is its income in the year of the cheque, which makes that year a full return.',
    ),
    (
      'The truck was sold in the middle of the year. Which return?',
      'The one for the year it was sold, as a disposition. The years either side of it can still be nil.',
    ),
    (
      'Our workmanship warranty still has years to run. Does holding it matter?',
      'Not to whether the year was nil. A promise to come back is not revenue until something is billed under it.',
    ),
    (
      'Six seasons went unfiled. What now?',
      'Six returns and six authorisations, $300.00 plus HST per tax year each, filed in the order the years fell.',
    ),
    (
      'We want to wind the company up. What comes first?',
      'Returns first, then the truck and hoist out as dispositions in their year, then a final T2 within six months of dissolution. No clearance is issued while a year is missing.',
    ),
  ],
 },

 'tutoring-corporations': {
  'name': 'Tutoring Corporations',
  'short': 'tutoring corporation',
  'plural': 'tutoring corporations',
  'kw': 'nil t2 for tutoring corporation',
  'title': 'Tutoring Corporation Nil T2 | Years With No Lessons',
  'desc': 'A tutoring corporation files for every tax year it exists. Why a prepaid lesson package ends the nil year, and what the return costs.',
  'h1': 'Nil T2 Filing for Tutoring Corporations',
  'lede': 'Prepaid packages are what decide these years. A block of lessons sold two years ago earns its revenue as the lessons are taught. Where none were taught, the year is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Tutoring Corporations',
  'intro': (
    'A tutoring corporation can take no new money for a year and still have revenue, because the money it took earlier is earned lesson by lesson. A family that bought twenty sessions and used four of them leaves sixteen on the books, and each one taught in a later year is revenue in that later year. A year in which none were taught is $300.00 plus HST per tax year.',
    'The circumstances vary and the test does not. A move into teaching for a school or a franchise, a year off, a practice handed to another tutor, or the work carried on personally rather than through the company: each year is measured against lessons taught, packages drawn down, anything sold on and whether a balance was refunded. Schedules 100, 125, 141 and 50 are prepared and the return goes electronically. A year with lessons in it is priced as a full return.',
  ),
  'notnil_h': 'What an Unfiled Year Costs a Tutoring Corporation',
  'notnil_boxes': [
    (
      'Nobody Taught, Year Still Ended',
      'No lessons settles what the figures say. The corporation keeps reaching year ends until it is dissolved.',
    ),
    (
      'Unused Packages Have to Be Accounted For',
      'Sessions paid for and never taught sit as a liability, and working that out years later with nothing filed is far harder than it sounds.',
    ),
    (
      'There Is Nothing to Remind You',
      'There is no lease and no vehicle, so nothing lands on a doormat to mark the end of a year.',
    ),
    (
      'Schools and Boards Ask for Standing',
      'A contract with a school, a board or a franchisor is where the corporate record gets read, and a gap in it shows there.',
    ),
  ],
  'notnil_text': (
    'These corporations usually stay registered because tutoring is seasonal and the plan is to teach again, or because a family still has sessions in hand. Both are ordinary reasons, and each year of either is a tax year with a return behind it.',
    'A year with no lessons taught is $300.00 plus HST per tax year. Several outstanding years are prepared as one piece and sent in date order, so the package balance carries forward correctly from each year to the next.',
  ),
  'sched_h': 'Which T2 Schedules a Tutoring Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'Unused sessions are a liability here. Share capital, retained profit and any shareholder balance sit with them.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Tuition at nil, costs at nil: an empty timetable in two lines.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'A checklist naming the preparer and the basis of the two GIFI schedules.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'A single name on most of these, since one tutor usually owns the lot.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'On the opening return alone.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'Only where equipment is held',
      'A laptop, a tablet or a whiteboard are depreciable property. A tutor teaching on a borrowed machine may own nothing at all.',
    ),
  ],
  'sched_note': 'Source: Canada Revenue Agency guidance on the schedules a T2 carries, read against a tutoring corporation with an empty timetable. Reviewed 25 November 2026.',
  'sched_boxes': [
    (
      'A Package Is Earned as It Is Taught',
      'Money for twenty sessions is a liability when it arrives and revenue as each session is delivered, so a year that taught four of them has four sessions of revenue.',
    ),
    (
      'An Unused Balance Is Not Revenue',
      'Sessions still in hand sit on Schedule 100 as an amount owed until they are taught, refunded or allowed to expire.',
    ),
    (
      'Teaching in Your Own Name Is Personal',
      'Where a family pays you directly rather than the company, that money belongs on your own return and the corporate year can be nil.',
    ),
  ],
  'chk_yes': [
    'It taught no lesson, course or assessment in the year',
    'No prepaid package was drawn down by a lesson being delivered',
    'No new package, course or assessment was sold by it',
    'No laptop or tablet of its was sold',
    'No bank interest was credited to it',
  ],
  'chk_no': [
    'A prepaid session was taught, however long ago it was paid for',
    'A lesson, a course or an assessment was invoiced',
    'An unused package balance was forfeited and kept by the corporation',
    'A school, board or franchisor paid it for a placement',
    'Equipment or teaching material was sold on',
  ],
  'chk_both': [
    'A return for each year end the company reaches',
    'A signed T183CORP behind each return',
    'Schedule 50 reports a tenth of the shares or more',
    'Any registry annual return runs on its own separate cycle',
    'Dissolution needs a clearance certificate ahead of it',
  ],
  'why_h': 'Why Tutoring Corporations Use This Service',
  'why': [
    (
      'Written for the Year Off the Timetable',
      'A year teaching for a school, a year away from it altogether, a year with the company held and nothing booked.',
    ),
    (
      'Packages Are Read Before a Price',
      'A prepaid session taught in the year is the usual reason one of these is not nil, so the calendar is read first.',
    ),
    (
      'One Figure Per Quiet Year',
      'An empty timetable prices at $300.00 plus HST per tax year.',
    ),
    (
      'Teaching Years Are Priced Properly',
      'Deliver a lesson and that year leaves this fee for the full service.',
    ),
  ],
  'strip': [
    (
      'An Empty Term, a Live Company',
      'A quiet timetable does not pause the year end.',
    ),
    (
      'Earliest Year Forward',
      'The package balance only reconciles in order.',
    ),
    (
      'No Appointment Needed',
      'The whole run is authorised in one sitting.',
    ),
  ],
  'svc_h': 'What a Tutoring Corporation Usually Needs Next',
  'proc_h': 'How a Tutoring Corporation Files a Nil Year',
  'proc_lede': 'Four steps from the filing form, and the first is a count of lessons actually delivered.',
  'proc_note': 'A booking calendar usually answers step one:',
  'steps': [
    (
      'Count the Lessons Delivered',
      'Sessions taught, courses run and assessments done are what matter, including sessions a family paid for in an earlier year.',
    ),
    (
      'Measure the Package Balance',
      'Sessions still in hand are carried as an amount owed, and a balance forfeited and kept becomes revenue in the year it was kept.',
    ),
    (
      'Draw Up the Return',
      'Four schedules for the year, a fifth on a first filing, and a sixth only if the company owns a machine.',
    ),
    (
      'Authorise Each Year and Send',
      'Authorise each year in the portal. The Agency emails confirmation within 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for a Tutoring Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'No lesson taught and no package touched puts the year at $300.00 plus HST per tax year. Behind that fee a CPA reviews the return before transmission, a registered EFILE electronic filer transmits it, and the CRA confirmation is emailed within 3 business days. The fee also takes in the T2, the GIFI schedules where required, Schedule 50, Schedule 24 on a first return, the T183CORP package with secure e-signing, and one corrected transmission where the Agency rejects the first. Teach a prepaid session, or keep a forfeited balance, and that year goes to gondaliyacpa.ca at $350.00 plus HST per year.',
  'geo_h': 'Tutoring Corporation Filing Across Canada',
  'cta_h': 'File the Years Nothing Was Taught',
  'faq': [
    (
      'An entire year with no students. Does the company still file?',
      'They are, every year until dissolution. An empty timetable changes the figures only.',
    ),
    (
      'A family used sessions they paid for two years ago. Which year is that?',
      'The year the teaching happened. Revenue follows delivery rather than payment, so that year files at gondaliyacpa.ca, at $350.00 plus HST per year.',
    ),
    (
      'We still hold money for packages nobody has used. Is that income?',
      'Not yet. An unused balance sits on the balance sheet as an amount owed until the sessions are taught, refunded or forfeited.',
    ),
    (
      'A package expired unused and we kept the money. What then?',
      'Keeping it earns it. The amount is revenue to the corporation in the year the balance was forfeited.',
    ),
    (
      'I tutor privately now and the families pay me. Does the company report it?',
      'Not when the family pays you instead of the company. That is yours to report.',
    ),
    (
      'I teach at a school on salary now. Does that make the year active?',
      'No. Salary is yours, not the corporation’s, so the corporate year can still be nil.',
    ),
    (
      'We refunded a parent during the year. Does a refund create a figure?',
      'A refund reduces the amount owed rather than creating revenue. It does not by itself make the year an earning one.',
    ),
    (
      'The company owns a laptop and a tablet. Does owning them count?',
      'No. They run down Schedule 8 while the company owns them, and only a sale puts a figure in a year.',
    ),
    (
      'Five years were never filed. Can that be put right?',
      'Five returns, five authorisations, $300.00 plus HST per tax year apiece, oldest first.',
    ),
    (
      'In what order does closing the company happen?',
      'Returns first. Any unused package balance has to be settled or refunded, then the company is dissolved and a final T2 goes in within six months.',
    ),
  ],
 },

 'translation-corporations': {
  'name': 'Translation Corporations',
  'short': 'translation corporation',
  'plural': 'translation corporations',
  'kw': 'nil t2 for translation corporation',
  'title': 'Translation Corporation Nil T2 | Years With No Work',
  'desc': 'A translation corporation files a T2 for every year it exists. Why a standing agency minimum ends the nil year, and the cost per year.',
  'h1': 'Nil T2 Filing for Translation Corporations',
  'lede': 'A standing arrangement with an agency is the thing to check. Some pay a minimum whether or not they send work. Where nothing was delivered and nothing was paid, the year is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Translation Corporations',
  'intro': (
    'A translation corporation can deliver nothing for a year and still be paid, because a framework arrangement with an agency sometimes carries a retainer or a minimum that runs whether or not a single word is sent. That payment is revenue and the year is not nil. A year with no delivery and no payment is $300.00 plus HST per tax year.',
    'The circumstance makes no difference to the test: a staff post taken at an agency or a government body, a certification kept current while the work is paused, clients moved to a colleague, or jobs now invoiced in your own name. Each year is measured against words delivered and invoiced, any retainer or minimum received, reuse or royalty payments, and whether equipment or a software licence was sold on. Schedules 100, 125, 141 and 50 are prepared and the return goes electronically. A year that was paid is priced as a full return.',
  ),
  'notnil_h': 'What an Unfiled Year Costs a Translation Corporation',
  'notnil_boxes': [
    (
      'A Paused Practice Is Not a Closed One',
      'Stopping work settles what the return reports. Only dissolution ends the fact of a return being due.',
    ),
    (
      'A Minimum Can Be Paid for Nothing',
      'Where a framework arrangement carries a retainer, money arrives in a year with no delivery in it, and that year has revenue in it.',
    ),
    (
      'Agencies and Tenders Read the Record',
      'Being added to an agency’s roster, or bidding on a public contract, is where the corporate standing is checked.',
    ),
    (
      'There Is Almost Nothing to Prompt You',
      'No premises, no vehicle and perhaps no assets at all means nothing arrives to remind anyone a year has closed.',
    ),
  ],
  'notnil_text': (
    'These corporations tend to be kept because the certification is held personally and the company is the invoicing vehicle, so there is nothing to wind up and no pressure to do it. That is reasonable, and each year of it is a tax year.',
    'A year with nothing delivered and nothing banked is $300.00 plus HST per tax year. Open years are worked together, earliest first.',
  ),
  'sched_h': 'Which T2 Schedules a Translation Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'Share capital, any amount owing to a shareholder, retained profit and a computer or software licence if one is owned.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Fee revenue nil and costs nil, which is what a year with nothing delivered reports.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'Accompanies the two GIFI schedules and states the basis they were drawn on.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Holders of ten per cent or more, a single line on a sole practice.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'Goes in with the corporation’s opening return and never again.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'Only where property is held',
      'A computer or a purchased software licence is depreciable property. A translator working on a personal machine may own none.',
    ),
  ],
  'sched_note': 'Source: what the Canada Revenue Agency requires a T2 to carry, read against a translation corporation that delivered nothing in the year. Reviewed 25 November 2026.',
  'sched_boxes': [
    (
      'A Retainer Is Revenue Whether Work Came or Not',
      'A minimum paid under a framework arrangement is income to the corporation in the year it is received, and no delivery is needed for that to be true.',
    ),
    (
      'A Reuse Fee Is Income Too',
      'Where a client pays again to reuse a translation delivered years ago, the payment lands in the year it arrives.',
    ),
    (
      'Invoicing Personally Keeps It Personal',
      'A client who paid you rather than the company has paid you, and the corporate year can be nil.',
    ),
  ],
  'chk_yes': [
    'It delivered no words and raised no invoice',
    'No retainer, minimum or standby payment was received by it',
    'No reuse, royalty or licence fee reached it',
    'No computer or licence of its changed hands',
    'No interest was posted to anything it holds',
  ],
  'chk_no': [
    'A retainer or contractual minimum was paid to the corporation',
    'Words, pages or a certified document were delivered and invoiced',
    'A reuse or royalty payment arrived on earlier work',
    'An agency settled an invoice raised in an earlier year',
    'A computer, licence or glossary was sold on',
  ],
  'chk_both': [
    'No year end passes without a return behind it',
    'Every return carries a signed T183CORP before transmission',
    'Schedule 50 carries anyone at 10% or more of the shares',
    'The certification and its membership carry their own renewals',
    'Dissolution carries a clearance certificate requirement',
  ],
  'why_h': 'Why Translation Corporations Use This Service',
  'why': [
    (
      'For the Year With Nothing Delivered',
      'A year in a staff post, a year with the certification held and the practice paused, a year deciding whether to go on.',
    ),
    (
      'Standing Payments Are Checked First',
      'A retainer or a minimum running under an old framework is the usual reason one of these years is not nil, so it is read before a price.',
    ),
    (
      'A Single Rate Per Quiet Year',
      'A year with nothing banked costs $300.00 plus HST per tax year.',
    ),
    (
      'Paid Years Go Elsewhere',
      'Take a retainer or deliver a page and the year is a full corporate return at the higher fee.',
    ),
  ],
  'strip': [
    (
      'A Paused Practice Still Files',
      'The year end arrives with or without work.',
    ),
    (
      'In the Order the Years Fell',
      'Opening balances only agree that way.',
    ),
    (
      'No Office Visit',
      'Signed on a screen, year by year.',
    ),
  ],
  'svc_h': 'What a Translation Corporation Usually Needs Next',
  'proc_h': 'How a Translation Corporation Files',
  'proc_lede': 'Four steps from the filing form. The first looks for money the corporation was paid without delivering anything.',
  'proc_note': 'A year of statements settles the first step:',
  'steps': [
    (
      'Look for Standing Payments',
      'Retainers, minimums, standby fees, reuse payments and invoices settled late are all measured before the year is treated as nil.',
    ),
    (
      'Separate Personal Invoicing',
      'Work invoiced in your own name sits on your own return, which can leave the company holding nothing.',
    ),
    (
      'Prepare the Return',
      'Schedules 100, 125 and 141 with Schedule 50, Schedule 24 on a first filing, and Schedule 8 only where the corporation owns property.',
    ),
    (
      'Sign Per Year and Transmit',
      'Each year signed separately, then sent. Confirmation inside 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for a Translation Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'Nothing delivered and nothing banked leaves the year at $300.00 plus HST per tax year. Included in that are the T2, the GIFI schedules where required, Schedule 50, Schedule 24 on a first return, the T183CORP package with secure e-signing, CPA review before transmission, electronic transmission by a registered EFILE electronic filer, one corrected transmission where the Agency rejects the first, and the CRA confirmation emailed within 3 business days. A retainer, a reuse fee or fee revenue puts the year at gondaliyacpa.ca, at $350.00 plus HST per year.',
  'geo_h': 'Translation Corporation Filing Across Canada',
  'cta_h': 'File the Years Nothing Was Delivered',
  'faq': [
    (
      'I took a staff job at an agency. Does my corporation still file?',
      'It does, every year until dissolution. Salary is yours and leaves the corporate year alone.',
    ),
    (
      'An agency pays us a minimum even in months with no work. Is the year nil?',
      'No. A minimum is the company’s revenue in the year it is paid, so that year files at gondaliyacpa.ca, at $350.00 plus HST per year.',
    ),
    (
      'A client paid again to reuse a translation from years ago. Which year?',
      'The year the payment arrived. Earlier delivery does not move revenue back to the year the work was done.',
    ),
    (
      'Some clients pay me directly now. Does the company report that?',
      'Not where they pay you. That money is on your personal return.',
    ),
    (
      'The certification is current and I took no work. Does holding it count?',
      'No. A certification held is not activity, and its renewal is separate from the corporate return.',
    ),
    (
      'An agency settled an old invoice during the year. What happens then?',
      'It depends when the work was earned rather than when the money moved, and a year carrying it is not nil on either reading.',
    ),
    (
      'The company owns no equipment at all. Which schedules apply?',
      'Schedules 100, 125, 141 and 50 still do. Schedule 8 is only filed where the corporation owns depreciable property.',
    ),
    (
      'We sold our translation memory licences to a colleague. Nil or not?',
      'Not nil. A licence sold on is a disposition by the corporation, and the proceeds belong to the year the colleague paid for it.',
    ),
    (
      'Seven years are open. Can they be filed together?',
      'Seven returns, each with its own authorisation, at $300.00 plus HST per tax year, from the earliest.',
    ),
    (
      'How is the corporation wound up?',
      'The open years go in, the corporation is dissolved, and a final T2 follows within six months of that date. Nothing clears before then.',
    ),
  ],
 },

 'travel-agency-corporations': {
  'name': 'Travel Agency Corporations',
  'short': 'travel agency corporation',
  'plural': 'travel agency corporations',
  'kw': 'nil t2 for travel agency corporation',
  'title': 'Travel Agency Nil T2 | Years With No Bookings',
  'desc': 'A travel agency corporation files for every tax year it exists. Why client money in trust is not revenue, and what the return costs.',
  'h1': 'Nil T2 Filing for Travel Agency Corporations',
  'lede': 'Money passing through is not money earned. Funds held for travellers belong to them; the commission belongs to the agency. A year with no commission is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Travel Agency Corporations',
  'intro': (
    'A travel agency corporation can look busy on a bank statement and have earned nothing at all. Deposits taken for a tour are the traveller’s money until the supplier is paid; what the agency earns is the commission, and that is usually paid after the travel happens. A year in which no commission was received is $300.00 plus HST per tax year.',
    'Whatever the reason the agency went quiet, a licence or registration held while the market recovered, a book of clients handed to a host agency, a move to a staff role, the test is the same. The year is measured against commissions received, service and booking fees charged, override or volume payments, and whether anything the corporation owns was sold. Schedules 100, 125, 141 and 50 are prepared and the return is transmitted electronically. A year with commission in it goes to the full service.',
  ),
  'notnil_h': 'What an Unfiled Year Costs a Travel Agency Corporation',
  'notnil_boxes': [
    (
      'No Bookings, Same Year End',
      'No bookings decides what the return reports, not whether the corporation reached a year end.',
    ),
    (
      'Client Money Has to Be Shown Correctly',
      'Funds held for travellers are an amount owed and not revenue, and a balance sheet that treats them as income overstates everything.',
    ),
    (
      'Commissions Arrive After the Travel',
      'A booking made in one year can pay the agency in the next, which puts revenue in a year that felt empty at the time.',
    ),
    (
      'Registrations and Suppliers Check Standing',
      'Renewing a travel registration, or being taken on by a host agency or a supplier, is where the corporate record is read.',
    ),
  ],
  'notnil_text': (
    'Agencies are often held open because a registration took effort to get and travel comes back, or because clients still have deposits in hand. Both are fair reasons, and neither stops a year end arriving with a return attached to it.',
    'A year with no commission received is $300.00 plus HST per tax year. A run of outstanding years is worked as one job and filed from the earliest, so the balance held for clients carries forward correctly.',
  ),
  'sched_h': 'Which T2 Schedules a Travel Agency Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'Money held for travellers appears as an amount owed, alongside share capital, any shareholder balance and retained profit.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Commission at nil against costs at nil, for a year in which nothing travelled.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'Travels with the two GIFI schedules and records how they were put together.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Anyone at a tenth of the shares or more, usually the registered agent.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'With the opening return, once.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'Only where property is held',
      'Office furniture, a computer or a sign are depreciable property. A home-based agent may own nothing the schedule reaches.',
    ),
  ],
  'sched_note': 'Source: the Canada Revenue Agency on what a T2 must carry, applied to a travel agency corporation that earned no commission in the year. Reviewed 25 November 2026.',
  'sched_boxes': [
    (
      'Trust Money Is Not Turnover',
      'A deposit taken for a cruise is the traveller’s money held by the agency. It is an amount owed on Schedule 100 and it is not revenue at any point.',
    ),
    (
      'The Commission Is the Revenue',
      'What the agency earns is the commission, and it is earned when the supplier pays it, which is usually after the travel has happened.',
    ),
    (
      'A Cancellation Fee Kept Is Earned',
      'Where a booking falls through and the agency keeps a fee out of the deposit, that amount is revenue in the year it was kept.',
    ),
  ],
  'chk_yes': [
    'No commission reached the corporation in the year',
    'No booking, service or consultation fee was charged by it',
    'No override, bonus or volume payment reached it',
    'No cancellation fee was held back out of a deposit',
    'Nothing it holds in its own right earned interest',
  ],
  'chk_no': [
    'A supplier paid a commission, on travel booked in any year',
    'A booking fee or a service charge was billed to a client',
    'An override or volume bonus was received',
    'A fee was kept from a deposit when a trip was cancelled',
    'Furniture, a computer or a client list was sold on',
  ],
  'chk_both': [
    'Bookings or not, the year end brings a return',
    'A T183CORP signed for each year before it goes',
    'One Schedule 50 line for each holding of 10% or more',
    'One renewal cycle for any travel registration, run separately',
    'One clearance certificate before the corporation is dissolved',
  ],
  'why_h': 'Why Travel Agency Corporations Use This Service',
  'why': [
    (
      'For the Year Nothing Travelled',
      'A year with the registration held and nothing booked, a year in a staff role, a year with the book handed to a host agency.',
    ),
    (
      'Trust Money Is Separated First',
      'Deposits held for clients are taken out of the picture before anything is called revenue, because treating them as turnover is the usual error.',
    ),
    (
      'One Rate for a Quiet Year',
      'A year with no commission is $300.00 plus HST per tax year, whatever the account turned over.',
    ),
    (
      'Earning Years Are Handled as Such',
      'Receive a commission and the year is prepared as a full corporate return at the higher fee.',
    ),
  ],
  'strip': [
    (
      'Money Through Is Not Money Earned',
      'The commission is the only part the agency owns.',
    ),
    (
      'From the Earliest Year',
      'The client balance only carries that way.',
    ),
    (
      'Authorised Online',
      'One signature a year, none of it posted.',
    ),
  ],
  'svc_h': 'What a Travel Agency Corporation Usually Needs Next',
  'proc_h': 'How a Travel Agency Corporation Files a Nil Year',
  'proc_lede': 'Four steps from the filing form, beginning by separating client money from the agency’s own.',
  'proc_note': 'Supplier statements settle the commission question:',
  'steps': [
    (
      'Separate the Client Money',
      'Deposits held for travellers are set aside as an amount owed. What remains to be tested is the commission and the fees.',
    ),
    (
      'Trace the Commissions Received',
      'Commissions, booking fees, overrides and any fee kept on a cancellation are measured before the year is treated as nil.',
    ),
    (
      'Draw the Return',
      'Schedules 100, 125, 141 and 50, with Schedule 24 where it is the first return. Schedule 8 appears only if the agency owns property.',
    ),
    (
      'Sign and File Each Year',
      'One T183CORP a year, signed online, with confirmation inside 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for a Travel Agency Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'No commission and no fee kept makes the year $300.00 plus HST per tax year. That price carries the T2, the GIFI schedules where required, Schedule 50, Schedule 24 on a first return, the T183CORP package with secure e-signing, CPA review before transmission, electronic transmission by a registered EFILE electronic filer, one corrected transmission where the Agency rejects the first, and the CRA confirmation emailed within 3 business days. A commission, a booking fee or a kept cancellation puts the year at gondaliyacpa.ca, at $350.00 plus HST per year.',
  'geo_h': 'Travel Agency Corporation Filing Across Canada',
  'cta_h': 'File the Years No Commission Arrived',
  'faq': [
    (
      'Not a single booking all year. Is a return owed?',
      'It is, for every year the corporation stays registered. An empty year changes the figures and nothing else.',
    ),
    (
      'Client deposits went through our account. Does that make the year active?',
      'No. Money held for travellers is an amount owed and never revenue to the agency. Only the commission and the fees are.',
    ),
    (
      'A commission arrived for a trip booked the year before. Which year?',
      'The year the supplier paid it, because that is when the agency earned it. That year files at gondaliyacpa.ca, at $350.00 plus HST per year.',
    ),
    (
      'A trip was cancelled and we kept part of the deposit. Nil or not?',
      'Not nil. A fee the agency keeps is its revenue in the year it was kept.',
    ),
    (
      'I now work as an employee of another agency. Does my company file?',
      'It does, until dissolution. Your wages are personal and leave the corporate year alone.',
    ),
    (
      'Our travel registration is current but unused. Does that count?',
      'No. A registration held and unused earns nothing, and its renewal is its own matter.',
    ),
    (
      'How should the money held for clients appear on the return?',
      'As an amount owed on Schedule 100. Treating it as turnover overstates both the revenue and the assets.',
    ),
    (
      'We sold the office furniture and the computer. What happens?',
      'That year reports a disposition, at a gain or a loss. The years around it can still be nil.',
    ),
    (
      'Four years are open. How does that get handled?',
      'Four returns, four authorisations, at $300.00 plus HST per tax year, taken from the earliest.',
    ),
    (
      'What is the order for shutting the agency?',
      'The outstanding returns, then client money settled or returned, then dissolution and a final T2 within six months. Clearance follows all of it.',
    ),
  ],
 },

 'flooring-corporations': {
  'name': 'Flooring Corporations',
  'short': 'flooring corporation',
  'plural': 'flooring corporations',
  'kw': 'nil t2 for flooring corporation',
  'title': 'Flooring Corporation Nil T2 | Years With No Installs',
  'desc': 'Every year a flooring corporation exists carries a T2. Why a supplier credit on returned material ends the nil year, and what it costs.',
  'h1': 'Nil T2 Filing for Flooring Corporations',
  'lede': 'Material is what decides these years. Boxes bought and never laid stay an asset; boxes taken back for a credit are a sale. A year with neither is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Flooring Corporations',
  'intro': (
    'A flooring corporation can go a year without lifting a trowel and still have a figure to report, because the supplier account keeps moving after the work stops. Unopened boxes returned for a credit, a volume rebate settled late, a pallet passed to another installer: each one is money coming back to the company. A year with none of it is $300.00 plus HST per tax year.',
    'What put the tools down makes no difference to the test. Whether the crew was let go, the work moved into a newer company, the subfloor work was taken on as an employee, or the licence was kept while the housing market was waited out, the year is read against floors laid and invoiced, material returned or sold on, supplier credits and rebates received, and whether a van or a sander left. Balance sheet, income statement, notes checklist and shareholder schedule are drawn up, and the finished return is sent electronically. Any year with money in it moves to the ordinary fee.',
  ),
  'notnil_h': 'What an Unfiled Year Costs a Flooring Corporation',
  'notnil_boxes': [
    (
      'A Quiet Year Still Reaches Its End',
      'Laying nothing settles the figures the return carries, and the company goes on reaching year ends until it is dissolved.',
    ),
    (
      'Supplier Accounts Keep Moving',
      'A credit note or a rebate can land long after the last floor went down, and it lands in whatever year the supplier dated it.',
    ),
    (
      'Stock Has to Be Counted Somewhere',
      'Pallets in a lock-up are an asset, and nobody counts them years later without the earlier returns to read.',
    ),
    (
      'Builders Look at the Filings',
      'Getting back onto a builder’s list of installers, or renewing trade cover, is where the corporate record gets pulled.',
    ),
  ],
  'notnil_text': (
    'What keeps a flooring company registered is usually a supplier account worth having and the expectation of going again when building picks up. Both are sound reasons to hold it, and a held company keeps reaching year ends.',
    'A year with no floor laid and no credit received is $300.00 plus HST per tax year. Several open years go in oldest first, which is the only order in which the material count ties up.',
  ),
  'sched_h': 'Which T2 Schedules a Flooring Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'Pallets of material, the van, the sanders and saws, and any balance owing to a shareholder are all shown here.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Nothing in and nothing out, which is a year with no floor laid.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'The checklist that states who drew the balance sheet and income statement, and on what footing.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'A line for anybody at a tenth of the shares or more. A sole installer makes one.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'Filed once, with the company’s opening return.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While tools are owned',
      'A van, a floor sander and a mitre saw are depreciable property for as long as the company holds them.',
    ),
  ],
  'sched_note': 'Source: what the Canada Revenue Agency requires of a T2, measured against a flooring corporation with no floor laid in the year. Reviewed 30 November 2026.',
  'sched_boxes': [
    (
      'A Credit Note Is Revenue Coming Back',
      'Unopened boxes taken back by a supplier reduce what was spent, and the credit belongs to the year the supplier issued it.',
    ),
    (
      'Unlaid Boxes Are an Asset',
      'Material bought and never installed sits on Schedule 100 until it goes down on a floor or is written off.',
    ),
    (
      'A Rebate Settled Late Lands Late',
      'A volume rebate agreed years ago is income in the year it is actually paid, not the year the volume was bought.',
    ),
  ],
  'chk_yes': [
    'No subfloor, no underlay and no finished floor was invoiced by it',
    'No material was returned to a supplier for a credit',
    'No rebate, allowance or discount was paid to it',
    'No van, sander or saw of its was sold',
    'No deposit or account of its earned interest in the year',
  ],
  'chk_no': [
    'A supplier issued a credit note in the company’s favour',
    'A floor went down, or a repair was billed to anyone',
    'Boxes or a pallet went to another installer for money',
    'A volume rebate or a manufacturer allowance was settled',
    'The van, a sander or the saws changed hands',
  ],
  'chk_both': [
    'A year that reaches its end reaches a return',
    'One signed T183CORP stands behind each return',
    'Schedule 50 reports a tenth of the shares or more',
    'Trade cover and any registration renew on their own clock',
    'Clearance is issued before a dissolution, never after',
  ],
  'why_h': 'Why Flooring Corporations Use This Service',
  'why': [
    (
      'Written for the Year With No Floors',
      'A year on somebody else’s payroll, a year with the van parked, a year with the company held while building was waited out.',
    ),
    (
      'Supplier Credits Are Read First',
      'A credit note is what most often turns one of these years into an earning one, so the supplier account is read before a price is given.',
    ),
    (
      'The Figure Does Not Move',
      'Every year with no floor laid is $300.00 plus HST per tax year.',
    ),
    (
      'Working Years Are Quoted Properly',
      'Lay a floor or take a credit and the year moves to the full service at the higher fee.',
    ),
  ],
  'strip': [
    (
      'Tools Down, Year End Unchanged',
      'A quiet trade does not hold back a year end.',
    ),
    (
      'Earliest Year Leads the Run',
      'Stock figures only agree in that order.',
    ),
    (
      'Nothing Goes in the Post',
      'No paper changes hands at any point.',
    ),
  ],
  'svc_h': 'What a Flooring Corporation Usually Needs Next',
  'proc_h': 'How a Flooring Corporation Files a Nil Year',
  'proc_lede': 'Four steps, the first of which is a read of the supplier account.',
  'proc_note': 'Credit notes and rebate statements are what take the time:',
  'steps': [
    (
      'Read the Supplier Account',
      'Credits, rebates and allowances are pulled off the statements, because each one is money back to the company in its own year.',
    ),
    (
      'Count the Material and the Tools',
      'Boxes still in the lock-up stay an asset. A pallet sold on, or a tool gone, belongs to its year and prices as a full return.',
    ),
    (
      'Assemble the Year',
      'The T2 goes in with the two GIFI schedules, the notes checklist and the shareholder schedule. Schedule 24 appears on an opening return, Schedule 8 while the van is held.',
    ),
    (
      'Authorise Each Year, Then Send',
      'Every open year gets its own authorisation. The CRA confirmation follows by email inside 3 business days.',
    ),
  ],
  'price_h': 'Nil T2 Filing Cost for a Flooring Corporation',
  'price_eyebrow': 'One Fee Per Tax Year',
  'price_text': 'With no floor laid and no credit taken, the year is $300.00 plus HST per tax year. For that, the T183CORP package is prepared with secure e-signing, a CPA reviews the return, a registered EFILE electronic filer transmits it, a corrected transmission follows if the Agency rejects the first, and the CRA emails its confirmation inside 3 business days. The T2 itself goes in with the GIFI schedules where required, Schedule 50, and Schedule 24 on a first return. Lay a floor, take a credit or sell the van, and gondaliyacpa.ca takes that year at $350.00 plus HST per year.',
  'geo_h': 'Flooring Corporation Filing Across Canada',
  'cta_h': 'File the Years No Floor Went Down',
  'faq': [
    (
      'Not one floor all year. Is a return still due?',
      'A return is due for each year the company is on the registry. An empty year decides what goes in it and nothing more.',
    ),
    (
      'A supplier credited us for boxes we took back. Does that end the nil year?',
      'It does. A credit note is money back to the corporation in the year it was issued, which makes that year a job for gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
    (
      'I installed for a builder on their payroll. Does my company report that?',
      'No. A wage belongs to the person who earned it, so the corporate year can be left with nothing in it at all.',
    ),
    (
      'Does material sitting unused in the lock-up count as income?',
      'Not until they move. Unlaid material is an asset, carried at each year end and brought forward into the next.',
    ),
    (
      'A rebate from three years ago was finally paid. Which year?',
      'The year the money arrived. A rebate is income when it is received rather than when the volume was bought.',
    ),
    (
      'We passed a pallet to another installer. Nil or not?',
      'Where the money came to the company, the year is not nil. A pallet is stock, and stock sold is turnover.',
    ),
    (
      'The van and the sander were sold. Where does that go?',
      'On the return for the year they went. Proceeds are set against whatever undepreciated cost was still on the books.',
    ),
    (
      'We wrote off a pallet damaged by damp. Does that change the year?',
      'Not into an earning one. The asset comes off the books and nothing comes in against it.',
    ),
    (
      'Nine years have gone by unfiled. Can that be sorted out?',
      'All nine, one at a time. The price does not move with the number of them: $300.00 plus HST per tax year, sent oldest to newest.',
    ),
    (
      'What stands between us and striking the company off?',
      'Nothing is struck off while a year is missing. The returns go in, the stock and tools are dealt with, and a final T2 follows the dissolution within six months.',
    ),
  ],
 },

 'painting-corporations': {
  'name': 'Painting Corporations',
  'short': 'painting corporation',
  'plural': 'painting corporations',
  'kw': 'nil t2 for painting corporation',
  'title': 'Painting Corporation Nil T2 | Years With Nothing Quoted',
  'desc': 'Every tax year a painting corporation exists needs a T2. Why a deposit drawn down on a quoted job ends the nil year, and what it costs.',
  'h1': 'Nil T2 Filing for Painting Corporations',
  'lede': 'A deposit is the usual complication. Money taken before a job starts is held, not earned, and it becomes revenue as the work is done. A year with no work done is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Painting Corporations',
  'intro': (
    'A painting corporation often holds money before it has done anything for it. A quoted job takes a deposit at signing, and that deposit stays the customer’s until coats go on; as the work is done it turns into revenue a stage at a time. So a company that painted nothing new in a year can still carry a figure if an old job was finished off in it. A year with nothing painted is $300.00 plus HST per tax year.',
    'Why the brushes went down makes no difference. A move onto a larger contractor’s payroll, a year out, customers passed to another painter, or the company kept while the work was done personally: the year is read against jobs painted and invoiced, deposits drawn down by work being done, material sold on, and whether a sprayer or a van left. The two GIFI schedules go in with the notes checklist and the shareholder schedule, and the whole return is transmitted electronically. A year with work in it is handled at the ordinary fee.',
  ),
  'notnil_h': 'Where an Unfiled Year Leaves a Painting Corporation',
  'notnil_boxes': [
    (
      'No Coats On, Year End Regardless',
      'Painting nothing decides what the return says. The year end arrives on its own schedule either way.',
    ),
    (
      'Deposits Have to Be Tracked Over Years',
      'Money held against work not yet done is a liability, and untangling it later without the earlier returns is a long job.',
    ),
    (
      'There Is Little to Remind Anyone',
      'No premises and often no lease means nothing arrives in the post to mark the close of a year.',
    ),
    (
      'Contractors Check Who They Hire',
      'Being taken onto a general contractor’s list, or renewing liability cover, is where the filings get looked at.',
    ),
  ],
  'notnil_text': (
    'These companies are usually kept because painting is seasonal and spring brings the work back, or because a customer still has a deposit sitting with the company. Both are ordinary, and each year of either ends in a return.',
    'A year with nothing painted and no deposit drawn down is $300.00 plus HST per tax year. Open years are prepared together and sent from the earliest, so the deposit balance carries correctly from each year into the next.',
  ),
  'sched_h': 'The Schedules a Painting Corporation Files With Its T2',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'Deposits held against unstarted work appear as an amount owed, with the van, the sprayer, share capital and any shareholder balance.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Revenue nil, costs nil, which is a year in which no coat went on.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'The checklist that travels with the two GIFI schedules and names who drew them.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Every holding at a tenth or more. One painter owning the company makes one line.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'Only on the first return the company ever files.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While a van or sprayer is owned',
      'A van, an airless sprayer and the staging are depreciable property while the company owns them.',
    ),
  ],
  'sched_note': 'Source: the schedules the Canada Revenue Agency expects with a T2, set against a painting corporation that put on no coat in the year. Reviewed 30 November 2026.',
  'sched_boxes': [
    (
      'A Deposit Is Earned as the Work Is Done',
      'Money taken at signing is an amount owed; it turns into revenue stage by stage as coats go on, so the year the painting happened is the year that reports it.',
    ),
    (
      'Unused Paint Is Stock',
      'Tins bought and never opened are an asset on Schedule 100 until they are used on a job or written off.',
    ),
    (
      'A Forfeited Deposit Is Income',
      'A customer who abandons a job leaves the money behind, and from that point it is the company’s own and belongs in that year’s figures.',
    ),
  ],
  'chk_yes': [
    'No job was painted, touched up or invoiced by the corporation',
    'No deposit was drawn down by work being carried out',
    'No paint, staging or sundries were sold on by it',
    'No van, sprayer or ladder of its was sold',
    'No interest was credited to money sitting in its name',
  ],
  'chk_no': [
    'Work was carried out against a deposit taken in any year',
    'A job was painted, or a touch-up was billed to somebody',
    'A deposit was forfeited and kept by the corporation',
    'Paint or staging went to another painter for money',
    'The van, the sprayer or the ladders were sold',
  ],
  'chk_both': [
    'Every year end the company reaches brings a return with it',
    'Each return waits on a T183CORP signed by an officer',
    'Schedule 50 names anyone at a tenth of the shares or more',
    'Liability cover and any trade registration renew separately',
    'A clearance certificate has to come before dissolution',
  ],
  'why_h': 'Why Painting Corporations Use This Service',
  'why': [
    (
      'Built for the Year With No Work In It',
      'A year on a contractor’s payroll, a year with the van off the road, a year with the company kept and nothing quoted.',
    ),
    (
      'Deposits Are Settled Before a Price',
      'Work done against an old deposit is the usual reason one of these years is not nil, so the job list is read first.',
    ),
    (
      'One Figure, However Many Years',
      'Each year with no coat on costs the same $300.00 plus HST per tax year.',
    ),
    (
      'Years With Work Go to the Full Service',
      'Paint a job or draw down a deposit and the year is prepared as an ordinary return at the higher fee.',
    ),
  ],
  'strip': [
    (
      'Brushes Down, Year Still Ends',
      'A season missed does not hold the year open.',
    ),
    (
      'Oldest of the Run First',
      'Deposit balances only reconcile in sequence.',
    ),
    (
      'Signed on a Screen',
      'A year at a time, nothing printed.',
    ),
  ],
  'svc_h': 'What a Painting Corporation Often Needs Alongside',
  'proc_h': 'How a Painting Corporation Files Its Quiet Years',
  'proc_lede': 'Four steps, starting with what was actually painted rather than what was paid.',
  'proc_note': 'A job list usually answers the first step:',
  'steps': [
    (
      'Count the Work Actually Done',
      'Coats put on, touch-ups billed and stages signed off are what matter, including stages worked off against money a customer handed over long before.',
    ),
    (
      'Work Out What Is Still Owed',
      'Money taken for work not yet done is carried as a liability. Where a customer walked away and the company kept what was paid, the keeping is what earns it.',
    ),
    (
      'Assemble the Return',
      'Two GIFI schedules, the notes checklist and the shareholder schedule, with Schedule 24 on an opening return and Schedule 8 while the van is held.',
    ),
    (
      'Sign Year by Year and Transmit',
      'A signature for each year, then the transmission. Word back from the Agency takes 3 business days.',
    ),
  ],
  'price_h': 'What a Painting Corporation Pays Per Year',
  'price_eyebrow': 'One Price Each Tax Year',
  'price_text': 'Nothing painted and no deposit drawn down puts the year at $300.00 plus HST per tax year. The CRA confirmation is emailed within 3 business days of a transmission made by a registered EFILE electronic filer, and a corrected transmission goes if the Agency turns the first one back. Before any of that, a CPA reviews the return, the T183CORP package is signed securely online, and the T2 is drawn with Schedule 50, Schedule 24 on a first return and the GIFI schedules where required. Do the work, or keep a forfeited deposit, and that year goes to gondaliyacpa.ca at $350.00 plus HST per year.',
  'geo_h': 'Painting Corporation Filing Across Canada',
  'cta_h': 'File the Seasons With Nothing Quoted',
  'faq': [
    (
      'Nothing was painted for a whole year. Is a return owed?',
      'One is owed for every year the company remains on the registry. An idle year alters the figures in it and nothing else.',
    ),
    (
      'We finished a job a customer paid for two years ago. Which year reports it?',
      'The year the painting was done, because revenue follows the work and not the payment. gondaliyacpa.ca prices that year at $350.00 plus HST per year.',
    ),
    (
      'A customer still has a deposit with us, untouched. Is that income?',
      'No. Until a brush touches the wall the money is still the customer’s, and it is shown as owed rather than earned.',
    ),
    (
      'A customer cancelled and we kept the deposit. What happens?',
      'That amount stops being theirs and starts being the company’s, so the year of the cancellation has revenue in it.',
    ),
    (
      'The cheques come to me personally these days. Does the company report them?',
      'No. A cheque made out to you is income of yours, and it never reaches the corporate return at all.',
    ),
    (
      'There are tins and staging in the garage. Do they matter?',
      'On the balance sheet only. Paint and staging are an asset until they are used up or written off.',
    ),
    (
      'A contractor paid us for a job we invoiced years back. Nil or not?',
      'Not nil. Whether the figure sits in the invoice year or the payment year, one of the two carries it, and the return has to say which.',
    ),
    (
      'A deposit went back to the customer in full. Does that put a figure in the year?',
      'No revenue arises from handing money back. The liability goes down, the cash goes down, and the year can still report nil.',
    ),
    (
      'Three seasons went unfiled. What is involved?',
      'Three separate returns at $300.00 plus HST per tax year. Nothing about the fee changes because they are being caught up together.',
    ),
    (
      'How do we go about winding the company down?',
      'Deposits have to be returned or settled before anything else. Then the missing returns, then the dissolution, with a final T2 inside six months of it.',
    ),
  ],
 },

 'welding-corporations': {
  'name': 'Welding Corporations',
  'short': 'welding corporation',
  'plural': 'welding corporations',
  'kw': 'nil t2 for welding corporation',
  'title': 'Welding Corporation Nil T2 | Years With No Hours',
  'desc': 'A welding corporation files a T2 for every year it exists. Why an hour of shop or rig time ends the nil year, and the cost per year.',
  'h1': 'Nil T2 Filing for Welding Corporations',
  'lede': 'An hour is enough to end one of these years. Shop time or rig time billed to anybody is revenue, however small the ticket. A year with no hours billed is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Welding Corporations',
  'intro': (
    'A welding corporation is usually paid by the hour, which makes the test unusually sharp. One afternoon of rig time on somebody’s site, one repair put through the shop, one ticket written for an hour of fitting, and the year has revenue in it. A year in which the company billed no hours at all is $300.00 plus HST per tax year.',
    'The reason the hood went on the shelf does not matter to the test. A ticketed welder taken on staff at a fabricator, a rig sold and the work stopped, a shop closed while the certification was kept current, or jobs now written up personally: each year is read against hours billed, fabricated work sold, rig or equipment hire charged out, and whether a machine or a truck left the company. The return carries its balance sheet, its income statement, the notes checklist and the shareholder schedule, and it is transmitted electronically. Any year with hours against it is quoted as a full return.',
  ),
  'notnil_h': 'What a Missed Year Costs a Welding Corporation',
  'notnil_boxes': [
    (
      'An Idle Shop Still Reaches a Year End',
      'Billing no hours sets what the figures say. The company reaches year ends until it is dissolved, idle or not.',
    ),
    (
      'One Ticket Is Enough to Change the Year',
      'There is no small amount here. An hour billed to anybody is revenue of the company in the year the ticket was written.',
    ),
    (
      'Certifications Are Checked Against Standing',
      'A procedure qualification renewed, or a fabricator taking the company on, is where somebody reads the corporate record.',
    ),
    (
      'Machines Are Worth Real Money',
      'A rig, a welder and a press are substantial assets, and what happens to them has to be reported in the year it happens.',
    ),
  ],
  'notnil_text': (
    'These companies are usually held because the certification took work to get and the tickets are worth keeping current, or because the equipment is too good to let go cheaply. Both are fair, and a held company goes on reaching year ends.',
    'A year with no hours billed is $300.00 plus HST per tax year. A run of open years is worked as one job from the earliest, so the equipment figures agree from year to year.',
  ),
  'sched_h': 'Which T2 Schedules a Welding Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'The rig, the welders, the press and any stock of steel, with share capital and anything owing to a shareholder.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Hours at nil and costs at nil, which is an idle shop in two lines.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'A checklist stating who put the two GIFI schedules together and on what footing.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Each holder of a tenth or more of any class, often one ticketed welder.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'On the opening return and never again after it.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the rig is owned',
      'A rig, a welding machine, a press and a truck are depreciable property for as long as the company holds them.',
    ),
  ],
  'sched_note': 'Source: Canada Revenue Agency material on the schedules a T2 carries, taken against a welding corporation with no hours on it. Reviewed 30 November 2026.',
  'sched_boxes': [
    (
      'An Hour Billed Is Revenue',
      'There is no threshold under which a billed hour stops counting. One afternoon of rig time puts revenue in that year.',
    ),
    (
      'Steel in the Rack Is Stock',
      'Plate and sections bought and never cut are an asset on Schedule 100 until they go into a job or are scrapped.',
    ),
    (
      'Hiring the Rig Out Is Earning',
      'Where the rig goes to another outfit and the company charges for it, that charge is revenue even though nobody from the company welded.',
    ),
  ],
  'chk_yes': [
    'No hour of shop or site work was billed by the corporation',
    'No fabricated or repaired item was sold by it',
    'No rig, machine or equipment of its was hired out for a fee',
    'No machine or truck of its was sold or traded',
    'No interest was credited to anything in its name',
  ],
  'chk_no': [
    'An hour of shop or rig time was billed to anybody',
    'A fabricated or repaired item was sold by the corporation',
    'The rig or a machine was hired out for a charge',
    'Steel or offcuts were sold on for money',
    'A machine, a press or the truck changed hands',
  ],
  'chk_both': [
    'An idle year is still a year with a return behind it',
    'A T183CORP is signed for each year before it is sent',
    'Schedule 50 holds a line for each tenth of the shares',
    'Procedure qualifications and tickets renew on their own cycle',
    'No clearance certificate, no dissolution',
  ],
  'why_h': 'Why Welding Corporations Use This Service',
  'why': [
    (
      'For the Year With No Hours On It',
      'A year on a fabricator’s payroll, a year with the rig parked, a year with the tickets kept current and the shop shut.',
    ),
    (
      'The Hour Count Comes First',
      'A single billed hour is what most often ends one of these years, so the tickets are counted before a price is quoted.',
    ),
    (
      'One Rate for Each Idle Year',
      'An idle year is charged at $300.00 plus HST per tax year and no more than that.',
    ),
    (
      'Billed Years Are Priced as Such',
      'Bill an hour or hire the rig out and the year becomes an ordinary corporate return at the higher fee.',
    ),
  ],
  'strip': [
    (
      'Hood Off, Year End On',
      'An empty shop does not pause a year end.',
    ),
    (
      'Earliest Open Year First',
      'Machine values only carry in sequence.',
    ),
    (
      'Authorised in a Browser',
      'One signature per year, none posted.',
    ),
  ],
  'svc_h': 'What Else a Welding Corporation Tends to Need',
  'proc_h': 'How a Welding Corporation Files an Idle Year',
  'proc_lede': 'Four steps, and the hour count is the first of them.',
  'proc_note': 'Tickets and hire charges are where it gets awkward:',
  'steps': [
    (
      'Count the Hours Billed',
      'Shop hours, site hours and any charge for the rig are counted first, because one of them is enough to take the year out of this fee.',
    ),
    (
      'Settle the Machines and the Steel',
      'Plate in the rack stays an asset. A machine or truck sold, traded or written off belongs to its year, and that year is priced as a full return.',
    ),
    (
      'Build the Return',
      'The T2 with the two GIFI schedules and the notes checklist, the shareholder schedule, Schedule 24 on a first filing, and Schedule 8 while the rig is held.',
    ),
    (
      'Authorise and Transmit Each Year',
      'One authorisation signed per open year. The Agency answers inside 3 business days.',
    ),
  ],
  'price_h': 'The Cost of a Welding Corporation Nil T2',
  'price_eyebrow': 'A Flat Fee Per Year',
  'price_text': 'No hour billed and no hire charged leaves the year at $300.00 plus HST per tax year. Schedule 50 goes in with Schedule 24 on a first return and the GIFI schedules where required, around a T2 a CPA has reviewed before it moves. The T183CORP package is signed securely online, a registered EFILE electronic filer transmits, one corrected transmission covers a rejection by the Agency, and the confirmation from the CRA is emailed within 3 business days. Bill an hour, hire out the rig or part with a machine, and that year belongs at gondaliyacpa.ca, at $350.00 plus HST per year.',
  'geo_h': 'Welding Corporation Filing Across Canada',
  'cta_h': 'File the Years the Shop Stood Idle',
  'faq': [
    (
      'The shop was shut all year. Does the company still file?',
      'Yes, for as long as it stays on the registry. A shut shop changes what the return contains, not that one is due.',
    ),
    (
      'I billed one afternoon of rig time. Does that end the nil year?',
      'It does. There is no amount small enough to ignore, and that year is quoted by gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
    (
      'I welded on staff at a fabricator all year. Does my company report that?',
      'No. Pay from an employer belongs to the welder, and it never touches the corporate return.',
    ),
    (
      'There is plate and section steel in the rack. Is that income?',
      'No. Steel bought and never cut is an asset, held on the books until it goes into a job.',
    ),
    (
      'We let another outfit use the rig for a week and charged them. Nil or not?',
      'Not nil. A hire charge is revenue to the company even though none of its people welded.',
    ),
    (
      'The press was sold partway through the year. Which return?',
      'The year of the sale reports it. What the press fetched is compared with the cost still carried for it.',
    ),
    (
      'The procedure qualification is current and went unused. Does that matter?',
      'No. A qualification held earns nothing, and renewing it is a separate matter from the corporate year.',
    ),
    (
      'A pile of offcuts went for scrap. Does that matter?',
      'If the company was paid, yes. Offcuts weighed in are a sale, and the money lands in that year.',
    ),
    (
      'Six years have gone unfiled. Can they be caught up?',
      'They can. Six years means six returns and six signatures, and the figure per year is the same $300.00 plus HST per tax year.',
    ),
    (
      'What order does closing the company follow?',
      'The returns come first and the clearance certificate last. Between them the machines are reported out in whichever years they went, and the dissolution is followed by a final T2 inside six months.',
    ),
  ],
 },

 'printing-corporations': {
  'name': 'Printing Corporations',
  'short': 'printing corporation',
  'plural': 'printing corporations',
  'kw': 'nil t2 for printing corporation',
  'title': 'Printing Corporation Nil T2 | Years With No Runs',
  'desc': 'A printing corporation files for every tax year it exists. Why a reprint filled from stock ends the nil year, and what the return costs.',
  'h1': 'Nil T2 Filing for Printing Corporations',
  'lede': 'A reprint is the thing that catches these years out. Stock sitting in the warehouse can be drawn on without a press ever running. A year with nothing shipped is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Printing Corporations',
  'intro': (
    'A printing corporation can leave its presses switched off for a year and still ship. Boxes of an earlier run sit in the warehouse, a long-standing customer asks for another thousand, and they go out without anybody plating a job. That shipment is revenue. A year in which nothing was printed and nothing was shipped is $300.00 plus HST per tax year.',
    'The circumstances vary and the test does not. A press sold and the work put out to a trade printer, a shop closed while the customer list was kept, a year spent working for a larger printer, or the company held while a lease ran out: each year is read against work printed or shipped, stock drawn down, artwork or plates charged for, and whether a press or a cutter left the company. Income statement, balance sheet, notes checklist and shareholder schedule are all built, and the finished return is filed electronically. A year with a shipment against it is quoted at the ordinary rate.',
  ),
  'notnil_h': 'What an Unfiled Year Does to a Printing Corporation',
  'notnil_boxes': [
    (
      'A Dark Pressroom Still Has a Year End',
      'Printing nothing settles the figures the return carries. The year end itself arrives on the calendar.',
    ),
    (
      'Finished Stock Is Easy to Forget',
      'Boxes of an earlier run are an asset, and a shipment out of them is revenue, which is a hard thing to reconstruct years later.',
    ),
    (
      'Trade Customers Read the Record',
      'A purchase order from a public body or a large account is where somebody checks that the company’s filings are current.',
    ),
    (
      'Presses Hold Their Value',
      'A press, a cutter and a folder are substantial assets, and their sale or write-off has to land in the right year.',
    ),
  ],
  'notnil_text': (
    'A printing company is often kept because the customer list is worth something and the trade work can be farmed out, or because a press is still worth selling properly. Both are reasonable, and the registry does not care which.',
    'A year with nothing printed and nothing shipped is $300.00 plus HST per tax year. Open years are prepared together and sent oldest first, which is what makes the warehouse figure agree between them.',
  ),
  'sched_h': 'The T2 Schedules a Printing Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'Finished stock and paper in the warehouse, the presses and cutters, share capital and any shareholder balance all appear here.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Sales at nil and costs at nil, which is a year with the presses dark.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'Records how the two GIFI schedules were put together, and by whom.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Every holding at a tenth or more of any class.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'Opening return only',
      'Once, on the company’s first return.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While presses are owned',
      'A press, a guillotine, a folder and a delivery van are depreciable property while the company owns them.',
    ),
  ],
  'sched_note': 'Source: the Canada Revenue Agency on the schedules that travel with a T2, applied to a printing corporation that ran no job during the year. Reviewed on 30 November 2026.',
  'sched_boxes': [
    (
      'A Shipment From Stock Is a Sale',
      'Boxes of an earlier run going out to a customer is revenue in the year they shipped, whether or not a press ran.',
    ),
    (
      'Paper and Finished Work Are Assets',
      'Stock bought or printed and not yet sold sits on Schedule 100 until it ships or is written off.',
    ),
    (
      'Artwork and Plates Can Be Charged For',
      'A setup, a proof or a plate billed separately is revenue in its own right, even where the run itself never happened.',
    ),
  ],
  'chk_yes': [
    'No job was printed, finished or shipped by the corporation',
    'No finished stock was drawn down and sent to a customer',
    'No artwork, proof or plate was charged for by it',
    'It sold no press, no cutter and no van',
    'No balance held in its name was credited with interest',
  ],
  'chk_no': [
    'Boxes of an earlier run were shipped to a customer',
    'A job was printed, finished or billed to anybody',
    'Artwork, a proof, a plate or a setup was invoiced',
    'Paper or finished stock was sold to another printer',
    'A press, a guillotine or the van was sold or scrapped',
  ],
  'chk_both': [
    'A dark year is a year with a return standing behind it',
    'One T183CORP per year, signed before transmission',
    'Schedule 50 shows every tenth of the shares and above',
    'Any licence or lease on the premises runs on its own terms',
    'A clearance certificate is the last thing before a dissolution',
  ],
  'why_h': 'Why Printing Corporations Come Here',
  'why': [
    (
      'For the Year the Presses Were Dark',
      'A year working for a larger printer, a year with the shop shut and the list kept, a year waiting out a lease.',
    ),
    (
      'Stock Movements Are Checked First',
      'A shipment out of finished stock is the usual reason one of these years is not nil, so the warehouse is read before a price.',
    ),
    (
      'A Single Rate Per Dark Year',
      'Each year with nothing shipped is $300.00 plus HST per tax year.',
    ),
    (
      'Shipping Years Go Elsewhere',
      'Ship a box or bill a plate and that year is prepared as a full return at the higher fee.',
    ),
  ],
  'strip': [
    (
      'Presses Off, Year End On',
      'A dark pressroom does not stop a year closing.',
    ),
    (
      'From the Oldest Open Year',
      'Stock only reconciles taken in order.',
    ),
    (
      'No Paperwork to Post',
      'Each year is signed in a browser.',
    ),
  ],
  'svc_h': 'What a Printing Corporation Usually Wants Next',
  'proc_h': 'How a Printing Corporation Files a Dark Year',
  'proc_lede': 'Four steps from the filing form, and the warehouse is read at the first.',
  'proc_note': 'Shipping records settle the first step:',
  'steps': [
    (
      'Check What Shipped as Well as What Printed',
      'Boxes going out of finished stock count as much as a press running, so the shipping records are read before anything else.',
    ),
    (
      'Value the Stock and the Presses',
      'Paper and finished work stay assets until they ship. A press sold, traded or scrapped belongs to its year, and that year is a full return.',
    ),
    (
      'Draw Up the Return',
      'Two GIFI schedules and the notes checklist sit behind the T2, with the shareholder schedule, Schedule 24 on an opening return and Schedule 8 while a press is held.',
    ),
    (
      'Sign Each Year and Send It',
      'A year, a signature, a transmission. The Agency confirms by email in 3 business days.',
    ),
  ],
  'price_h': 'What a Printing Corporation Pays for a Dark Year',
  'price_eyebrow': 'One Rate, Each Tax Year',
  'price_text': 'A year with nothing printed and nothing shipped costs $300.00 plus HST per tax year. A registered EFILE electronic filer makes the transmission, with one more if the Agency bounces the first, and the CRA confirmation follows by email within 3 business days. What is transmitted is the T2 with the GIFI schedules where required, Schedule 50 and Schedule 24 on a first return, reviewed by a CPA and authorised through the T183CORP package with secure e-signing. Ship from stock, bill a plate or sell a press, and the year moves to gondaliyacpa.ca, at $350.00 plus HST per year.',
  'geo_h': 'Filing a Printing Corporation Anywhere in Canada',
  'cta_h': 'File the Years Nothing Came Off the Press',
  'faq': [
    (
      'The presses did not run once. Is a return still owed?',
      'It is owed for every year the company stays registered. A dark year changes the contents of the return and not the duty to file it.',
    ),
    (
      'We shipped boxes from an old run. Does that end the nil year?',
      'It does. Goods going out are a sale in the year they shipped, and such a year is handled at gondaliyacpa.ca for $350.00 plus HST per year.',
    ),
    (
      'I ran a press for another printer on wages. Does my company report that?',
      'No. Wages belong to the pressman, and they do not appear on the corporate return at all.',
    ),
    (
      'There is paper and finished stock in the warehouse. Is it income?',
      'Not while it sits there. Stock is an asset, counted at each year end and brought forward.',
    ),
    (
      'We billed a customer for artwork and the job never ran. Nil or not?',
      'Not nil. A setup or a plate billed on its own is revenue in the year it was invoiced.',
    ),
    (
      'The guillotine and a press were sold. Where do they go?',
      'Each goes into the year it left, with the money received weighed against the written-down figure.',
    ),
    (
      'Our trade work goes out to another printer now. Who reports it?',
      'Whoever invoices the customer. Where the company still bills, the year has revenue in it even though its own presses stood still.',
    ),
    (
      'A skid of spoiled stock was written off. Does that change the year?',
      'Not into an earning year. The asset comes off the balance sheet and no money comes in.',
    ),
    (
      'Five years are outstanding. How is that handled?',
      'Five returns, filed earliest first so the stock carries properly. Each one is $300.00 plus HST per tax year.',
    ),
    (
      'What has to be done to close the company?',
      'Returns, then stock and presses reported out, then the dissolution itself, with a final T2 due six months after it. No clearance is issued until all of that is in.',
    ),
  ],
 },

 'signage-corporations': {
  'name': 'Signage Corporations',
  'short': 'signage corporation',
  'plural': 'signage corporations',
  'kw': 'nil t2 for signage corporation',
  'title': 'Signage Corporation Nil T2 | Years With No Signs',
  'desc': 'A signage corporation files a T2 for every year it exists. Why a sign leased on monthly rent ends the nil year, and the cost per year.',
  'h1': 'Nil T2 Filing for Signage Corporations',
  'lede': 'A leased sign is the one to watch. A face still up on a client’s building can pay the company every month without anybody fabricating anything. A year with no rent and no work is $300.00 plus HST per tax year.',
  'intro_h': 'Flat-Fee Nil T2 Filing for Signage Corporations',
  'intro': (
    'A signage corporation can fabricate nothing for a year and still be paid every month, because signs are often leased rather than sold. A pylon or a channel-letter set left up under an old agreement earns rent while it stands there, and that rent is the company’s revenue whether or not a single new sign was made. A year with no rent and no work is $300.00 plus HST per tax year.',
    'The reason the shop went quiet changes nothing. A fabricator taking the installer on staff, a sign shop closed while the permits and the client list were kept, work moved into a newer company, or jobs now billed personally: the year is read against signs made, installed or serviced and invoiced, rent received on leased signs, permit and engineering work charged on, and whether a bucket truck or a router left. The shareholder schedule, the notes checklist and both GIFI schedules are drawn, and the return is filed electronically. A year with rent or work against it is quoted as an ordinary return.',
  ),
  'notnil_h': 'Where a Missed Year Leaves a Signage Corporation',
  'notnil_boxes': [
    (
      'A Shut Shop Reaches Year Ends Anyway',
      'Fabricating nothing fixes what the figures say, and the company keeps meeting year ends until it is dissolved.',
    ),
    (
      'Leased Signs Pay Without Anyone Working',
      'A face still up under an old agreement can pay rent every month of a year in which the shop did nothing at all.',
    ),
    (
      'Permits and Landlords Check the Record',
      'A sign permit application, or a landlord approving an installation, is where somebody looks at whether the filings are current.',
    ),
    (
      'A Bucket Truck Is a Real Asset',
      'A bucket truck, a router and a bender are worth money, and what becomes of them has to land in the right year.',
    ),
  ],
  'notnil_text': (
    'Sign companies are often kept registered because the municipal permit history sits with the company and the leased signs are still standing. Both are good reasons to hold it, and neither of them stops a year end.',
    'A year with no rent received and no sign made is $300.00 plus HST per tax year. Open years go in from the earliest so the equipment and the rent receivable agree between them.',
  ),
  'sched_h': 'Schedules a Signage Corporation Has to File',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'Leased signs the company still owns, the bucket truck and the router, aluminium and acrylic stock, share capital and any shareholder balance.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Rent and fabrication both at nil against costs at nil.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'A checklist naming whoever prepared the financial figures and the basis they used.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Anybody at a tenth of the shares or more, usually whoever keeps the permit history.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'Filed with the opening return and not repeated.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While signs and plant are owned',
      'A bucket truck, a CNC router and a leased sign the company still owns are all depreciable property while it holds them.',
    ),
  ],
  'sched_note': 'Source: Canada Revenue Agency guidance on the make-up of a T2, read against a signage corporation that fabricated nothing in the year. Reviewed 30 November 2026.',
  'sched_boxes': [
    (
      'Rent on a Leased Sign Is Revenue',
      'A sign still up and still invoiced monthly earns the company money in that year, and the year is not nil no matter how quiet the shop was.',
    ),
    (
      'A Sign on Lease Stays the Company’s Asset',
      'Where a sign is leased rather than sold, it remains on Schedule 100 and keeps running down through capital cost allowance.',
    ),
    (
      'Permit Work Can Be Billed Alone',
      'A permit application or a drawing charged to a client is revenue in itself, even where no sign was ever built.',
    ),
  ],
  'chk_yes': [
    'No sign was made, installed or serviced by the corporation',
    'No rent was received on a sign it leases to anybody',
    'No permit, drawing or engineering work was charged on by it',
    'No bucket truck, router or bender of its was sold',
    'No interest reached any account the corporation holds',
  ],
  'chk_no': [
    'Rent arrived on a sign the company leases out',
    'A sign was made, installed, repaired or relamped for a fee',
    'A permit application or a drawing was billed to a client',
    'Aluminium, acrylic or a finished face went to another shop',
    'The bucket truck, the router or the bender was sold',
  ],
  'chk_both': [
    'A quiet year is a year that still ends in a return',
    'Every return goes out behind a signed T183CORP',
    'Schedule 50 carries a line per tenth of the shares held',
    'Sign permits and municipal approvals run on their own clock',
    'A clearance certificate precedes any dissolution',
  ],
  'why_h': 'Why Signage Corporations Choose This',
  'why': [
    (
      'For the Year Nothing Was Fabricated',
      'A year on a fabricator’s payroll, a year with the shop shut and the permit history kept, a year with the truck standing.',
    ),
    (
      'Lease Income Is Looked For First',
      'Rent on a sign still standing is the usual reason one of these years is not nil, so the lease list is read before a price is quoted.',
    ),
    (
      'One Amount for a Quiet Year',
      'A year with no rent and no fabrication is $300.00 plus HST per tax year.',
    ),
    (
      'Earning Years Are Handled Properly',
      'Take rent or make a sign and the year is prepared as an ordinary corporate return at the higher fee.',
    ),
  ],
  'strip': [
    (
      'Shop Dark, Year End Unmoved',
      'A closed shop does not postpone a year end.',
    ),
    (
      'Starting at the Oldest Year',
      'Equipment and rent only tie up in order.',
    ),
    (
      'Signed Without Printing',
      'A browser is the whole of the paperwork.',
    ),
  ],
  'svc_h': 'What a Signage Corporation Commonly Needs Too',
  'proc_h': 'How a Signage Corporation Files a Quiet Year',
  'proc_lede': 'Four steps, beginning with a look down the lease list.',
  'proc_note': 'Lease agreements and permit invoices need care:',
  'steps': [
    (
      'Read the Lease List First',
      'Any sign still standing under an agreement is checked for rent, because rent received in a year takes that year out of this fee.',
    ),
    (
      'Account for the Plant and the Stock',
      'Aluminium and acrylic stay assets. A truck, a router or a leased sign sold or written off belongs to its year, which is priced as a full return.',
    ),
    (
      'Draw the Return Up',
      'Two GIFI schedules with the notes checklist and the shareholder schedule, Schedule 24 on a first filing, and Schedule 8 while plant and leased signs are held.',
    ),
    (
      'Authorise Each Year and File',
      'Each year authorised separately, then sent. Confirmation reaches you in 3 business days.',
    ),
  ],
  'price_h': 'The Price of a Signage Corporation Nil Return',
  'price_eyebrow': 'The Same Fee Every Year',
  'price_text': 'No rent received and no sign made settles the year at $300.00 plus HST per tax year. A CPA reads the figures first. After that come the T183CORP package with secure e-signing, transmission by a registered EFILE electronic filer, a corrected transmission if the Agency rejects the first, and the CRA confirmation by email within 3 business days. The return itself is the T2, Schedule 50, Schedule 24 on a first return and the GIFI schedules where required. Take rent, bill a permit or sell the truck, and that year belongs at gondaliyacpa.ca, at $350.00 plus HST per year.',
  'geo_h': 'Signage Corporations Filed Coast to Coast',
  'cta_h': 'File the Years No Sign Was Made',
  'faq': [
    (
      'The shop made nothing all year. Is a return still due?',
      'One is due for as long as the company is on the registry. A quiet shop changes the figures and leaves the filing where it was.',
    ),
    (
      'We still collect rent on signs we put up years ago. Is the year nil?',
      'It is not. A leased sign earns the company rent, and rent received in a year puts revenue in it, so that year goes to gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
    (
      'I install for a bigger sign company on wages now. Does my company file?',
      'It files until it is dissolved, and an installer’s wages stay off its return entirely.',
    ),
    (
      'There is aluminium and acrylic sitting in the shop. Is that income?',
      'No. Until it is cut and installed it is stock, and stock is not revenue at any point.',
    ),
    (
      'We charged a client for a permit application and built nothing. Nil or not?',
      'Not nil. Permit or drawing work billed on its own is revenue in the year of the invoice.',
    ),
    (
      'A sign we lease out is still on the books. Where does it show?',
      'On Schedule 100 as the company’s own asset, running down through Schedule 8 for as long as it is held.',
    ),
    (
      'The bucket truck was sold mid-year. Which return reports it?',
      'That year’s return. The sale price is matched to whatever cost had not yet been claimed on it.',
    ),
    (
      'A client bought out the sign they had been leasing. What then?',
      'That is a sale in the year of the buyout, and the sign comes off the company’s books as a disposition.',
    ),
    (
      'Four years have gone unfiled. What does that take?',
      'Four years, four returns, four authorisations. The fee is $300.00 plus HST per tax year whichever year it is.',
    ),
    (
      'What is the sequence for closing the company?',
      'The leased signs have to be sold or taken out first, then the open returns, then the dissolution, with a final T2 inside six months and clearance after it.',
    ),
  ],
 },


 'drywall-corporations': {
  'name': 'Drywall Corporations',
  'short': 'drywall corporation',
  'plural': 'drywall corporations',
  'kw': 'nil t2 for drywall corporation',
  'title': 'Drywall Corporation Nil T2 | Years With No Board Hung',
  'desc': 'A drywall corporation files a T2 for every year it stays registered. Where a holdback released late belongs, and what a year with no work costs.',
  'h1': 'Nil T2 Filing for Drywall Corporations',
  'lede': 'The holdback ledger decides this one. Money released long after the boarding was finished usually belongs to the year the work was done, not the year the cheque cleared. A year with nothing hung and nothing taped is $300.00 plus HST per tax year.',
  'intro_h': 'What a Drywall Corporation Pays to File a Quiet Year',
  'intro': (
    u'Boarding and taping are billed in progress, and a slice of every contract is held back by whoever is above the company in the chain until the job reaches substantial performance. That slice can be released a year or two after the last sheet went up, which is why a drywall corporation often sees money arrive in a year it did no work. A year with nothing hung, taped or sanded is $300.00 plus HST per tax year.',
    u'Where the money belongs is settled by when it was earned rather than by when it landed. A holdback on finished work was earned in the year the boarding was done, so it sits on the balance sheet as a receivable and does not turn a later quiet year into an active one. What does put revenue in the quiet year is a lien settled for more than the recorded amount, interest credited on the holdback, a patching or repair call taken for a fee, or sheets and compound sold on to another crew. The shareholder schedule, the notes checklist and both GIFI schedules are drawn and the return goes out electronically.',
  ),
  'notnil_h': 'What an Unfiled Year Does to a Drywall Corporation',
  'notnil_boxes': [
    (
      u'A Crew Stood Down Still Meets Year Ends',
      u'Hanging nothing changes the figures on the return. It does not move the year end, and those keep arriving until the company is dissolved.',
    ),
    (
      u'Holdbacks Arrive Out of Sequence',
      u'A release two years after substantial performance looks like income in a quiet year and usually is not. Getting it into the right year is the work.',
    ),
    (
      u'Generals Check Standing Before They Award',
      u'A general contractor prequalifying subtrades, or a surety looking at a bond, is where an unfiled year is noticed.',
    ),
    (
      u'Stilts and Screw Guns Are Assets',
      u'A bench, a panel lift, a taping set and a van have value, and whatever becomes of them has to land in the correct year.',
    ),
  ],
  'notnil_text': (
    u'Drywall companies are often kept on the registry because the prequalification history and the WSIB clearance sit with the company rather than with the person. Both are fair reasons to keep it, and neither of them pauses a year end.',
    u'Where no boarding, taping or patching was billed, the year costs $300.00 plus HST per tax year. Catching up starts at the earliest year so the holdback receivable and the plant tie from each year into the one after it.',
  ),
  'sched_h': 'The Schedules Behind a Drywall Corporation Return',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      u'Holdback still receivable on finished jobs, board and compound in the yard, the panel lift and the van, plus the issued shares and whatever the shareholder account shows.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      u'Contract revenue and labour both at nil where nothing was hung in the year.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      u'Who put the financial figures together, and on what footing, recorded on the checklist.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      u'One line per holder of 10 per cent or more, which on a subtrade is normally whoever the prequalification follows.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      u'Goes in with the opening return and is not repeated after that.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      u'While plant is still owned',
      u'A panel lift, a taping bench, scaffold and the van are depreciable property for as long as the company holds them.',
    ),
  ],
  'sched_note': u'Source: Canada Revenue Agency guidance on what a T2 return has to carry, taken against a drywall corporation that hung nothing in the year. Reviewed 30 November 2026.',
  'sched_boxes': [
    (
      u'A Released Holdback Is Rarely the New Year’s Revenue',
      u'It was earned when the boarding was finished, so it belongs to that year. In the year it is paid out it reduces a receivable instead.',
    ),
    (
      u'Board and Compound Are Stock, Not Income',
      u'Sheets stacked in the yard and buckets of compound on the shelf are inventory. They become revenue only when they are installed and invoiced, or sold on.',
    ),
    (
      u'A Lien Settled Above the Recorded Figure Is',
      u'Where a claim settles for more than the books carried, the difference is income in the year of the settlement and the year stops being nil.',
    ),
  ],
  'chk_yes': [
    u'No board was hung, taped or sanded by the corporation',
    u'No patching or repair call was billed by it',
    u'No sheets, compound or beads were sold on to another crew',
    u'No panel lift, scaffold or van of its was disposed of',
    u'No interest was credited on a holdback or any account it holds',
  ],
  'chk_no': [
    u'A patch, a repair or a small boarding job was invoiced',
    u'A lien or a claim settled above the figure on the books',
    u'Interest arrived on a holdback or a trust balance',
    u'Stock went out the gate to another subtrade for money',
    u'The van, the lift or the scaffold was sold',
  ],
  'chk_both': [
    u'A year with no work in it still finishes with a return',
    u'Nothing is transmitted before a T183CORP is signed',
    u'Schedule 50 lists each holder at a tenth or more',
    u'WSIB clearance and prequalification run on their own clocks',
    u'Dissolution waits on a clearance certificate',
  ],
  'why_h': 'What Brings Drywall Corporations Here',
  'why': [
    (
      u'The Year the Boards Stayed Stacked',
      u'A season on another outfit’s payroll, a year with the company held for its prequalification, a year waiting on a holdback.',
    ),
    (
      u'The Holdback Ledger Is Read First',
      u'Which year a release belongs to is the question that decides the price, so it is answered before any figure is quoted.',
    ),
    (
      u'One Figure for a Year With No Work',
      u'Nothing hung, nothing taped and nothing patched comes to $300.00 plus HST per tax year.',
    ),
    (
      u'Working Years Go Through Properly',
      u'Invoice a patch or settle a lien above the books and that year is drawn as a full corporate return at the higher fee.',
    ),
  ],
  'strip': [
    (
      u'Crew Off, Year End On',
      u'A stood-down crew does not defer a year end.',
    ),
    (
      u'Oldest Year Opens the Run',
      u'Receivables only reconcile in sequence.',
    ),
    (
      u'Signed in a Browser',
      u'No printer and no courier anywhere in it.',
    ),
  ],
  'svc_h': 'What a Drywall Corporation Usually Needs Alongside',
  'proc_h': 'Filing a Quiet Year for a Drywall Corporation',
  'proc_lede': u'Four steps, and the holdback ledger is read before anything is priced.',
  'proc_note': u'Holdback releases and lien settlements need care:',
  'steps': [
    (
      u'Place Every Holdback in Its Year',
      u'Each release is traced back to the job it came off and the year that job was finished, because that is the year it belongs to.',
    ),
    (
      u'Count the Stock and the Plant',
      u'Board and compound stay on the balance sheet. A lift, scaffold or van sold or written off belongs to its own year, which is priced as a full return.',
    ),
    (
      u'Assemble the Return',
      u'Schedules 100 and 125 for the figures, the notes checklist, the shareholder schedule, Schedule 8 while the plant is held, and Schedule 24 if this is the opening return.',
    ),
    (
      u'Authorise Each Year, Then Transmit',
      u'One authorisation per year, then the returns go. Confirmation from the Agency arrives inside 3 business days.',
    ),
  ],
  'price_h': 'What a Drywall Corporation Nil Return Costs',
  'price_eyebrow': 'A Single Figure, Year After Year',
  'price_text': u'A year with nothing hung and nothing invoiced settles at $300.00 plus HST per tax year. What that buys, in the order it happens: a CPA reads the figures and places any holdback in its proper year; the return is drawn as the T2 with Schedule 50, the GIFI schedules where they are required and Schedule 24 on a first filing; the T183CORP package comes to you for secure e-signing; a registered EFILE electronic filer transmits it; a second transmission follows at no charge if the Agency turns the first one back; and the CRA confirmation reaches you by email within 3 business days. Bill a patch, settle a lien above the books or take interest on a holdback, and that year is handled at gondaliyacpa.ca at $350.00 plus HST per year.',
  'geo_h': 'Drywall Corporations Filed Across Canada',
  'cta_h': 'File the Years No Board Was Hung',
  'faq': [
    (
      u'Nothing was hung all year. Does the company still file?',
      u'Yes. What decides it is the registration rather than the work, so an idle crew alters the figures and nothing more.',
    ),
    (
      u'A holdback from two years ago was released this year. Is this year active?',
      u'Usually not. The money was earned when the boarding was finished, so it belongs to that earlier year and the release only clears a receivable.',
    ),
    (
      u'What if the holdback came in with interest on top?',
      u'The interest is income in the year it is credited, however small, and that year is quoted at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
    (
      u'I hang board on wages for a bigger sub now. Does my company file?',
      u'It files until it is dissolved. Your own wages are personal income and have no place on the company’s return.',
    ),
    (
      u'There is board and compound sitting in the yard. Is that income?',
      u'No. Stock is stock until it is installed and billed, or sold to somebody else. Holding it reports nothing.',
    ),
    (
      u'We took one patching call for a few hundred dollars. Nil or not?',
      u'Not nil. A patch invoiced is revenue in that year whatever the amount, so that year is prepared as an ordinary return.',
    ),
    (
      u'A lien claim settled for more than we had on the books. What happens?',
      u'The difference is income in the year it settled, and that year leaves this fee.',
    ),
    (
      u'The panel lift and the van went last spring. Which return shows it?',
      u'The return for the year they left. What they fetched is compared with the cost still unclaimed on them, and the difference falls into that year.',
    ),
    (
      u'Five years have gone by unfiled. What is involved?',
      u'One return per year, five of them, worked from the oldest forward so each year’s holdback position opens the next. Every still year is $300.00 plus HST per tax year.',
    ),
    (
      u'What order do things go in if we are closing the company?',
      u'Holdbacks are collected or written off and the plant dealt with, then every open return goes in. Dissolution is last, and the closing return falls due six months after the final year end with a clearance certificate behind it.',
    ),
  ],
 },

 'machine-shop-corporations': {
  'name': 'Machine Shop Corporations',
  'short': 'machine shop corporation',
  'plural': 'machine shop corporations',
  'kw': 'nil t2 for machine shop corporation',
  'title': 'Machine Shop Corporation Nil T2 | Years With No Cutting',
  'desc': 'A machine shop corporation owes a T2 for every year on the registry. Why a skid of scrap sold ends the nil year, and what a quiet year is priced at.',
  'h1': 'Nil T2 Filing for Machine Shop Corporations',
  'lede': u'Scrap is what usually catches a shop out. A skid of offcuts and swarf weighed in at the metal dealer is revenue in a year when not one part was cut. A year with no cutting and no scrap sold is $300.00 plus HST per tax year.',
  'intro_h': 'Nil T2 Returns for Shops That Cut Nothing',
  'intro': (
    u'A shop can go a full year without taking a job and still put money through the books. Offcuts, swarf and failed parts accumulate whether or not anybody is cutting, and a skid weighed in at a metal dealer pays the company for them. Renting a mill or a lathe out by the hour to a neighbouring shop does the same thing. A year with nothing cut and nothing weighed in is $300.00 plus HST per tax year.',
    u'The year is read against what moved rather than against whether the lights were on. Parts machined and invoiced, scrap or offcuts sold, machine time hired out, tooling or a fixture sold on, and a lathe, mill or machining centre disposed of are the things that end a quiet year. Material bought and still racked is not one of them, and neither is part-finished work sitting on the floor. Both GIFI schedules are drawn with the notes checklist and the shareholder schedule, and the return is transmitted electronically.',
  ),
  'notnil_h': 'Where a Missed Year Leaves a Machine Shop Corporation',
  'notnil_boxes': [
    (
      u'A Cold Shop Still Reaches Its Year End',
      u'Cutting nothing settles what the figures show. The year end arrives on its own schedule and keeps arriving until dissolution.',
    ),
    (
      u'Scrap Pays Without Anyone Working',
      u'Swarf and offcuts have a price per pound. Weighing a skid in is a sale, and it lands in whatever year the dealer paid for it.',
    ),
    (
      u'Customer Approvals Get Audited',
      u'A shop holding an approval with an aerospace or automotive customer is a shop whose paperwork gets looked at, filings included.',
    ),
    (
      u'A Machining Centre Is Serious Money',
      u'A CNC centre, a surface grinder and a tool and cutter grinder carry real value, and their disposal has to fall in the right year.',
    ),
  ],
  'notnil_text': (
    u'Machine shops are often kept registered because the customer approvals and the quality registration are held in the company name and are slow to rebuild. That is a sound reason to keep it, and it does not hold off a year end.',
    u'A year with nothing machined and no scrap weighed in is $300.00 plus HST per tax year. Unfiled years are prepared from the earliest so that the material on hand and the plant reconcile from one year to the next.',
  ),
  'sched_h': 'Schedules Behind a Machine Shop Corporation Return',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      u'Bar stock and plate on the racks, part-finished work on the floor, the lathes and machining centres, tooling and fixtures, with the issued shares and any balance owed to or by the owner.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      u'Machining revenue and scrap proceeds both at nil, against material and labour at nil.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      u'A short declaration of who assembled the figures and how they were arrived at.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      u'Each shareholder at 10 per cent or above, in a shop generally the toolmaker who opened it.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      u'Accompanies the first return and is not filed again afterwards.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      u'For as long as the plant is held',
      u'A machining centre, a manual lathe, a grinder and a compressor are all depreciable property while the company owns them.',
    ),
  ],
  'sched_note': u'Source: what the Canada Revenue Agency requires a T2 to include, set against a machine shop that cut nothing all year. Reviewed 30 November 2026.',
  'sched_boxes': [
    (
      u'Scrap Weighed In Is a Sale',
      u'Offcuts and swarf sold to a dealer are proceeds in the year the dealer paid, and that year stops being a nil one however cold the shop was.',
    ),
    (
      u'Part-Finished Work Is Not Revenue Yet',
      u'A job half machined and sitting on the floor at the year end is work in process on the balance sheet. It becomes revenue when it ships and is invoiced.',
    ),
    (
      u'Hiring Out Machine Time Counts',
      u'Letting another shop run its own work on your mill for an hourly rate is revenue, whether or not your own people touched the part.',
    ),
  ],
  'chk_yes': [
    u'No part was machined or invoiced by the corporation',
    u'No scrap, swarf or offcuts were weighed in or sold',
    u'No machine time was hired out to anybody',
    u'No lathe, mill, grinder, tooling or fixture of its was sold',
    u'Not a dollar of interest was credited to any account in its name',
  ],
  'chk_no': [
    u'A part was cut, finished or inspected for a fee',
    u'A skid of scrap or offcuts was sold to a dealer',
    u'A mill, a lathe or machine time was hired out by the hour',
    u'Bar stock or plate was sold on to another shop',
    u'A machining centre, grinder or set of tooling was disposed of',
  ],
  'chk_both': [
    u'A cold year still ends in a filed return',
    u'A signed T183CORP comes before any transmission',
    u'Schedule 50 carries each holder at a tenth or more',
    u'Quality registrations and customer approvals renew separately',
    u'No dissolution proceeds without a clearance certificate',
  ],
  'why_h': 'Why Machine Shop Corporations Come Here',
  'why': [
    (
      u'The Year the Spindles Never Turned',
      u'A year contracting into somebody else’s shop, a year holding the company for its approvals, a year with the machines under covers.',
    ),
    (
      u'Scrap and Machine Time Are Checked First',
      u'Those two are the usual reason one of these years is not nil, so both are looked for before a figure is given.',
    ),
    (
      u'One Amount for a Cold Year',
      u'Nothing cut and no scrap sold comes to $300.00 plus HST per tax year.',
    ),
    (
      u'Trading Years Are Done in Full',
      u'Machine a part, weigh in a skid or hire out a mill and that year is prepared as an ordinary return at the higher fee.',
    ),
  ],
  'strip': [
    (
      u'Spindles Idle, Year End Arriving',
      u'Covered machines do not delay a year end.',
    ),
    (
      u'From the Oldest Year Forward',
      u'Stock and plant only tie together in order.',
    ),
    (
      u'Authorised On Screen',
      u'Nothing to print and nothing to post.',
    ),
  ],
  'svc_h': 'What a Machine Shop Corporation Often Needs Too',
  'proc_h': 'How a Machine Shop Corporation Files a Cold Year',
  'proc_lede': u'Four steps, and the scrap dealer’s receipts are checked at the start.',
  'proc_note': u'Scrap tickets and machine hire need attention:',
  'steps': [
    (
      u'Check the Scrap Tickets',
      u'Dealer receipts for the year are read first, because a single skid weighed in puts revenue in the year and takes it out of this fee.',
    ),
    (
      u'Value the Stock and the Plant',
      u'Bar, plate and part-finished work stay on the balance sheet. A machine or a set of tooling sold belongs to its own year, priced as a full return.',
    ),
    (
      u'Put the Return Together',
      u'Schedule 8 for the machines, the two GIFI schedules for the figures, the notes checklist, the shareholder schedule, and Schedule 24 on an opening return.',
    ),
    (
      u'Sign Off Year by Year and Send',
      u'Each year is authorised on its own and then transmitted. The Agency confirms inside 3 business days.',
    ),
  ],
  'price_h': 'The Price of a Machine Shop Corporation Nil Return',
  'price_eyebrow': 'The Same Amount Each Year',
  'price_text': u'Nothing machined and no scrap weighed in puts the year at $300.00 plus HST per tax year. The CRA confirmation reaches you by email within 3 business days; before that, a registered EFILE electronic filer transmits the return; before that, the T183CORP package comes to you for secure e-signing; before that, the return is built as the T2 with the GIFI schedules where required, Schedule 50 and Schedule 24 on a first filing; and before any of it, a CPA reads the figures and the scrap tickets. A rejected first transmission is corrected and sent again at no extra charge. Cut a part, weigh in a skid or hire out machine time, and that year goes to gondaliyacpa.ca at $350.00 plus HST per year.',
  'geo_h': 'Machine Shop Corporations Filed in Every Province',
  'cta_h': 'File the Years Nothing Was Cut',
  'faq': [
    (
      u'The shop was shut all year. Is a return still required?',
      u'Yes, while the company remains registered. Idle machines settle what the figures say and leave the obligation to file exactly where it was.',
    ),
    (
      u'We weighed in a skid of swarf for a few hundred dollars. Still nil?',
      u'No. Scrap sold is proceeds in that year whatever it came to, so the year is drawn up as an ordinary corporate return instead.',
    ),
    (
      u'There is bar stock on the racks we never touched. Is that income?',
      u'No. Material sits on the balance sheet as stock and reports nothing until it is machined and invoiced, or sold on.',
    ),
    (
      u'A job was half finished at the year end. How is it reported?',
      u'As work in process on the balance sheet. It becomes revenue in the year the part ships and the invoice goes out.',
    ),
    (
      u'I run a mill for another shop on wages now. Does my company file?',
      u'Yes, right up to dissolution. What you earn on somebody else’s payroll belongs on your personal return rather than the company’s.',
    ),
    (
      u'We let a neighbour run parts on our lathe for an hourly rate. Nil?',
      u'Not nil. Hiring out machine time is revenue even though your own people never touched the work.',
    ),
    (
      u'The machining centre was sold in March. Which return carries it?',
      u'Whichever year the sale fell in. What the machine fetched is weighed against the cost remaining unclaimed on it.',
    ),
    (
      u'Tooling and fixtures went with the machine. Does that matter?',
      u'They are part of the same disposal and are reported in the same year, which is priced as a full return.',
    ),
    (
      u'Six years are outstanding. How does that work?',
      u'Six years means six returns, prepared in date order because the stock and the plant figures have to carry through. A cold year is $300.00 plus HST per tax year.',
    ),
    (
      u'What has to happen before we can wind the company up?',
      u'The machines and the material are disposed of, then every outstanding return is filed. Only after that is the company dissolved, and the closing return is due six months from the last year end.',
    ),
  ],
 },
 'wholesale-corporations': {
  'name': 'Wholesale Corporations',
  'short': 'wholesale corporation',
  'plural': 'wholesale corporations',
  'kw': 'nil t2 for wholesale corporation',
  'title': 'Wholesale Corporation Nil T2 | Years With No Sales',
  'desc': 'Every year a wholesale corporation stays registered needs its own T2. Why a supplier rebate arriving late ends the nil year, and the cost per year.',
  'h1': 'Nil T2 Filing for Wholesale Corporations',
  'lede': u'Supplier money is the thing to look for. A volume allowance or a rebate agreed on purchases already made can turn up long after the last case went out the door. Where that happens the year stops being a nil one. A year with no sales and no supplier settlement is $300.00 plus HST per tax year.',
  'intro_h': 'Nil T2 Filing When a Distributor Stops Shipping',
  'intro': (
    u'A distributor that stops selling does not stop being owed things. Volume allowances, co-operative advertising money and rebates are settled on purchases already made, and a supplier can pay them a year or more after the warehouse went quiet. Those amounts belong to whichever year earned them, which is why a distributor’s empty year so often proves to be an active one after all. A year with no sales and nothing from a supplier is $300.00 plus HST per tax year.',
    u'Everything else about the year is read the same way. Cases shipped and invoiced, stock cleared out to another distributor, a rebate or allowance settled, duty recovered on a customs adjustment, and racking or a forklift sold are the entries that end a quiet year. Stock sitting in the warehouse is not, and neither is stock written down because it will not sell. The return carries both GIFI schedules, the notes checklist and the shareholder schedule, and it is filed electronically.',
  ),
  'notnil_h': 'What an Unfiled Year Costs a Wholesale Corporation',
  'notnil_boxes': [
    (
      u'An Empty Warehouse Still Hits Year Ends',
      u'Shipping nothing decides the figures and nothing else. Year ends keep coming round until the company is wound up.',
    ),
    (
      u'Supplier Money Lands Late',
      u'A rebate on purchases made two years ago can be settled this year, and working out which year earned it is the whole job.',
    ),
    (
      u'Suppliers and Lenders Look at the Record',
      u'A distribution agreement being renewed, or a line of credit being reviewed, is where an unfiled year surfaces.',
    ),
    (
      u'Racking and Forklifts Are Assets',
      u'Pallet racking, a forklift and a pallet wrapper carry value, and their disposal has to be reported in the right year.',
    ),
  ],
  'notnil_text': (
    u'Wholesalers are often kept registered because the distribution rights and the supplier account numbers belong to the company and are hard to get back once released. Keeping it is reasonable, and it does not postpone a year end.',
    u'Where nothing shipped, no stock was cleared and no supplier settled anything, the year costs $300.00 plus HST per tax year. Catching up runs from the earliest year forward, so the closing stock of one year opens the next.',
  ),
  'sched_h': 'Schedules a Wholesale Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      u'Stock still in the warehouse, rebates and allowances receivable, racking and the forklift, alongside the issued shares and the shareholder account.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      u'Sales and rebate income both at nil, against cost of goods and warehouse costs at nil.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      u'The preparer is identified here, along with the footing the figures rest on.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      u'Holders of 10 per cent or more, normally whoever the distribution rights sit with.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      u'Filed once, with the opening return.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      u'While the equipment is owned',
      u'Pallet racking, a forklift, a wrapper and warehouse shelving are depreciable property for as long as they are held.',
    ),
  ],
  'sched_note': u'Source: the Agency’s published requirements for the make-up of a T2, applied to a distributor with no sales in the year. Reviewed 30 November 2026.',
  'sched_boxes': [
    (
      u'A Rebate Settled Is Income',
      u'A volume allowance or co-operative advertising credit agreed with a supplier is revenue in the year it is earned, and that year is not nil.',
    ),
    (
      u'Unsold Stock Reports Nothing',
      u'Cases on the shelf are inventory on the balance sheet. They produce no revenue until they are shipped and invoiced, or sold to another distributor.',
    ),
    (
      u'Writing Stock Down Is Not a Sale',
      u'Reducing the carrying value of stock that will not move changes the balance sheet. It is not revenue and it does not make the year active.',
    ),
  ],
  'chk_yes': [
    u'No goods were shipped or invoiced by the corporation',
    u'No rebate, allowance or supplier credit was settled',
    u'No stock was cleared out to another distributor',
    u'No racking, forklift or shelving of its was sold',
    u'No bank or supplier account of its earned interest in the year',
  ],
  'chk_no': [
    u'A case, a pallet or a container was sold and invoiced',
    u'A volume allowance or rebate was agreed or received',
    u'Old stock was cleared to another distributor for money',
    u'Duty or tax was recovered on a customs adjustment',
    u'The forklift, the racking or the wrapper was sold',
  ],
  'chk_both': [
    u'A year with no sales still ends in a return',
    u'Every transmission follows a signed T183CORP',
    u'Schedule 50 shows each holder at a tenth or more',
    u'Import accounts and distribution rights renew on their own terms',
    u'A clearance certificate comes before dissolution',
  ],
  'why_h': 'Why Wholesale Corporations Choose This',
  'why': [
    (
      u'The Year Nothing Shipped',
      u'A year with the distribution rights held and the warehouse sublet, a year selling through a different company, a year waiting on a supplier.',
    ),
    (
      u'Supplier Settlements Are Traced First',
      u'A late rebate is the common reason one of these years is not nil, so the supplier statements are read before a price is quoted.',
    ),
    (
      u'A Flat Figure for a Year With No Sales',
      u'Nothing shipped and nothing settled with a supplier is $300.00 plus HST per tax year.',
    ),
    (
      u'Selling Years Are Prepared in Full',
      u'Where a case shipped, stock moved or a rebate landed, the year is written up in full at the higher fee.',
    ),
  ],
  'strip': [
    (
      u'Shelves Full, Year End Due',
      u'Unsold stock does not hold back a year end.',
    ),
    (
      u'Earliest Year First',
      u'Stock figures only agree in sequence.',
    ),
    (
      u'E-Signed and Gone',
      u'The whole authorisation happens in a browser.',
    ),
  ],
  'svc_h': 'What a Wholesale Corporation Commonly Needs Alongside',
  'proc_h': 'How a Wholesale Corporation Files a Year With No Sales',
  'proc_lede': u'Four steps, and the supplier statements are read before anything else.',
  'proc_note': u'Rebates, allowances and customs adjustments need care:',
  'steps': [
    (
      u'Read the Supplier Statements',
      u'Allowances and rebates are traced to the purchases that earned them, because that is the year they belong in and it decides the price.',
    ),
    (
      u'Count the Stock and the Equipment',
      u'Unsold cases stay on the balance sheet and a write-down is not a sale. Racking or a forklift disposed of belongs to its year, priced as a full return.',
    ),
    (
      u'Build the Return',
      u'The balance sheet schedule with the income statement schedule, the notes checklist, Schedule 50, Schedule 8 for the racking and the forklift, and Schedule 24 where the return is a first one.',
    ),
    (
      u'Authorise and Transmit Each Year',
      u'A separate authorisation for every year, then transmission. Confirmation comes back within 3 business days.',
    ),
  ],
  'price_h': 'What a Wholesale Corporation Nil Return Costs',
  'price_eyebrow': 'One Figure, Every Year',
  'price_text': u'No sales and nothing settled with a supplier puts the year at $300.00 plus HST per tax year. Included: a CPA reading the figures and the supplier statements; the T2 itself with Schedule 50, the GIFI schedules where required and Schedule 24 on a first return; the T183CORP package for secure e-signing; transmission by a registered EFILE electronic filer; one corrected transmission where the Agency rejects the first; and the CRA confirmation by email within 3 business days. Ship goods, clear stock or settle a rebate and that year is prepared at gondaliyacpa.ca, at $350.00 plus HST per year.',
  'geo_h': 'Wholesale Corporations Filed Coast to Coast',
  'cta_h': 'File the Years Nothing Shipped',
  'faq': [
    (
      u'The warehouse sat empty all year. Does the company file?',
      u'Yes. The obligation runs with the registration, not with the trading, so an empty warehouse changes the figures and nothing else.',
    ),
    (
      u'A supplier paid us a rebate on purchases from two years ago. Is this year nil?',
      u'Not if the rebate was earned this year. Which year earned it is the question, and where it is this year the year is prepared at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
    (
      u'There is stock on the shelves we could not sell. Is that income?',
      u'No. Unsold stock is inventory on the balance sheet and reports no revenue at all.',
    ),
    (
      u'We wrote the stock down because it is obsolete. Does that end the nil year?',
      u'A write-down changes the balance sheet rather than putting revenue in the year, so on its own it does not.',
    ),
    (
      u'Old stock went to another distributor for whatever they would pay. Nil?',
      u'Not nil. That is a sale in the year it happened, however far below cost the price was.',
    ),
    (
      u'We recovered duty on a customs adjustment. Where does that land?',
      u'In the year the adjustment was settled, and it takes that year out of this fee.',
    ),
    (
      u'I sell the same lines through a new company now. Does the old one file?',
      u'Until it is dissolved, yes, and the new company’s sales appear only on the new company’s return.',
    ),
    (
      u'The forklift and the racking were sold with the lease. Which year?',
      u'The year they were sold. The proceeds are matched against the cost not yet claimed on them.',
    ),
    (
      u'Three years are unfiled. What does catching up involve?',
      u'Three returns, each authorised on its own, beginning with the earliest so the closing stock of one becomes the opening stock of the next. A year with no sales is $300.00 plus HST per tax year.',
    ),
    (
      u'What is the order for closing the company down?',
      u'Stock and equipment first, supplier accounts settled next, then the outstanding returns. The dissolution follows, and the Agency wants a clearance certificate before it will release the company.',
    ),
  ],
 },

 'mortgage-brokerage-corporations': {
  'name': 'Mortgage Brokerage Corporations',
  'short': 'mortgage brokerage corporation',
  'plural': 'mortgage brokerage corporations',
  'kw': 'nil t2 for mortgage brokerage corporation',
  'title': 'Mortgage Brokerage Nil T2 | Years With No Deals Placed',
  'desc': 'A brokerage corporation owes a return for each year it keeps its licence. Why a trailer commission ends the nil year, and what a quiet year costs.',
  'h1': 'Nil T2 Filing for Mortgage Brokerage Corporations',
  'lede': u'Trailer money is the trap. A renewal commission on a mortgage placed three years ago can arrive in a year with no deals at all, and it is revenue when it does. A year with no commission of any kind is $300.00 plus HST per tax year.',
  'intro_h': 'Nil T2 Returns for Brokerages Between Deals',
  'intro': (
    u'A brokerage can place nothing for a year and still be paid. Many lender agreements carry a trailing or renewal commission, so a file closed years ago keeps paying the corporation that placed it for as long as the borrower stays. That payment is revenue in the year it is earned, and it is the single most common reason a broker’s quiet year turns out not to be a nil one. A year with no commission at all is $300.00 plus HST per tax year.',
    u'What the year is read against is money earned rather than deals written. A commission on a new placement, a trailer or renewal payment, a referral fee passed on from another brokerage, a volume bonus settled by a lender, and interest credited on a trust or operating balance all end a quiet year. A licence held but unused does not, and neither does an errors-and-omissions premium paid out. The shareholder schedule, the notes checklist and both GIFI schedules are prepared and the return goes in electronically.',
  ),
  'notnil_h': 'Where a Missed Year Leaves a Mortgage Brokerage Corporation',
  'notnil_boxes': [
    (
      u'No Deals Does Not Mean No Year End',
      u'Placing nothing settles the figures on the return. The year end arrives regardless and keeps arriving until the company is dissolved.',
    ),
    (
      u'Trailers Arrive Years Later',
      u'A renewal commission on an old file can land in a year with no activity in it, and that payment is what decides whether the year is nil.',
    ),
    (
      u'The Regulator and the Lenders Audit',
      u'A brokerage licence renewal, or a lender reviewing its agreement, is where an unfiled year is likely to be raised.',
    ),
    (
      u'A Book of Business Has Value',
      u'A client list or a book sold or transferred to another brokerage is a disposal, and it belongs in the year it happened.',
    ),
  ],
  'notnil_text': (
    u'Brokerage corporations are often kept registered because the lender agreements and the licence history sit with the company, and rebuilding either takes time. That is a fair reason to keep it and it does not defer a year end.',
    u'A year with no commission, no trailer and no referral fee is $300.00 plus HST per tax year. Unfiled years are done oldest first so that commissions receivable agree from each year into the next.',
  ),
  'sched_h': 'Schedules a Mortgage Brokerage Corporation Has to File',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      u'Commissions and trailers still receivable, the client book if it is carried, office equipment, the issued shares and any loan standing between company and broker.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      u'Commission and trailer income both at nil, against brokerage and office costs at nil.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      u'States the person behind the figures and the footing they were drawn on.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      u'Each holder of a tenth of the shares or more, usually the broker the licence follows.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      u'Goes in with the opening return and is not repeated.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      u'While the assets are held',
      u'Office furniture, computers and a purchased client book are depreciable property for as long as the company holds them.',
    ),
  ],
  'sched_note': u'Source: Canada Revenue Agency requirements for what accompanies a T2, read against a brokerage that placed nothing in the year. Reviewed 30 November 2026.',
  'sched_boxes': [
    (
      u'A Trailer Payment Is Commission Income',
      u'A renewal or trailing commission is earned by the corporation that placed the file, and the year it is earned in is not a nil year.',
    ),
    (
      u'Holding a Licence Reports Nothing',
      u'A brokerage licence kept current without a single deal written puts no revenue in the year. The licence fee is a cost, not income.',
    ),
    (
      u'Trust Money Is Not the Company’s Income',
      u'Funds held on behalf of others are not revenue. Interest credited to the corporation on any balance it holds is, however small.',
    ),
  ],
  'chk_yes': [
    u'No mortgage was placed or arranged by the corporation',
    u'No trailer or renewal commission reached it',
    u'No referral fee came in from another brokerage',
    u'No client book, list or file was sold or transferred',
    u'No interest arrived on any balance standing in its name',
  ],
  'chk_no': [
    u'A commission was earned on a placement of any size',
    u'A trailer or renewal payment arrived from a lender',
    u'A referral fee was received from another brokerage',
    u'A volume bonus or lender incentive was settled',
    u'The client book or a block of files was sold on',
  ],
  'chk_both': [
    u'A year with no deals still ends in a filed return',
    u'No return is transmitted without a signed T183CORP',
    u'Schedule 50 lists every holder at a tenth or more',
    u'The brokerage licence and the E and O cover renew separately',
    u'Dissolution follows a clearance certificate, not the other way round',
  ],
  'why_h': 'Why Mortgage Brokerage Corporations Come Here',
  'why': [
    (
      u'The Year No File Was Placed',
      u'A year broking under another brokerage, a year with the licence parked, a year living on a salary somewhere else.',
    ),
    (
      u'Trailers Are the First Thing Checked',
      u'A renewal commission is the usual reason one of these years is not nil, so lender statements are read before any figure is quoted.',
    ),
    (
      u'A Set Amount for a Year With No Commission',
      u'No placement, no trailer and no referral fee is $300.00 plus HST per tax year.',
    ),
    (
      u'Earning Years Get the Full Treatment',
      u'Take a commission of any kind and that year is drawn as an ordinary corporate return at the higher fee.',
    ),
  ],
  'strip': [
    (
      u'Licence Parked, Year End Live',
      u'A dormant licence does not pause a year end.',
    ),
    (
      u'Oldest Year Leads',
      u'Receivables reconcile only in sequence.',
    ),
    (
      u'Signed Without Paper',
      u'Authorisation happens entirely on screen.',
    ),
  ],
  'svc_h': 'What a Mortgage Brokerage Corporation Often Needs Too',
  'proc_h': 'How a Mortgage Brokerage Corporation Files a Quiet Year',
  'proc_lede': u'Four steps, and the lender statements are read at the very start.',
  'proc_note': u'Trailers and referral fees need tracing:',
  'steps': [
    (
      u'Read Every Lender Statement',
      u'Each lender is checked for a trailer or renewal payment in the year, because one of those puts commission income in it and ends this fee.',
    ),
    (
      u'Settle the Receivables and the Book',
      u'Commissions still owed stay on the balance sheet. A client book sold or transferred belongs to its own year, priced as a full return.',
    ),
    (
      u'Draw Up the Return',
      u'The two figure schedules, the notes checklist, Schedule 50, Schedule 8 where assets are carried, and Schedule 24 on an opening return.',
    ),
    (
      u'Authorise Year by Year and File',
      u'Every year authorised separately, then transmitted. The Agency confirms within 3 business days.',
    ),
  ],
  'price_h': 'The Price of a Mortgage Brokerage Nil Return',
  'price_eyebrow': 'A Fixed Amount Per Year',
  'price_text': u'No placement, no trailer and no referral fee settles the year at $300.00 plus HST per tax year. The fee takes in a CPA reading the figures and the lender statements, the return drawn as the T2 with Schedule 50, Schedule 24 on a first return and the GIFI schedules where they are required, the T183CORP package sent to you for secure e-signing, transmission by a registered EFILE electronic filer, a corrected transmission at no charge if the first is rejected, and the CRA confirmation emailed inside 3 business days. Earn a commission, take a trailer or sell the book, and that year belongs at gondaliyacpa.ca at $350.00 plus HST per year.',
  'geo_h': 'Mortgage Brokerage Corporations Filed Nationwide',
  'cta_h': 'File the Years No Deal Was Placed',
  'faq': [
    (
      u'I placed no mortgages all year. Does the company still file?',
      u'It does, while it stays on the registry. Writing no business decides the figures and leaves the filing obligation untouched.',
    ),
    (
      u'A lender paid a renewal commission on an old file. Is the year nil?',
      u'It is not. A trailer is commission income in the year it is earned, so that year is quoted as an ordinary corporate return instead.',
    ),
    (
      u'I hold the licence but broker under another brokerage now. What then?',
      u'Your company files until it is dissolved. Commission earned through the other brokerage appears on whichever company earned it.',
    ),
    (
      u'We paid the licence fee and the E and O premium and earned nothing. Nil?',
      u'Those are costs rather than income. A year with costs and no revenue is not a nil year though, so it is prepared as a return with a loss at the higher fee.',
    ),
    (
      u'A referral fee came in from another brokerage. Does that count?',
      u'Yes. A referral fee received is revenue in the year it arrived, whatever its size.',
    ),
    (
      u'Does money held on behalf of a client count as our income?',
      u'No. Funds held for others are not the corporation’s revenue. Interest credited to the corporation itself is, however.',
    ),
    (
      u'We sold our book of business to another brokerage. Which year reports it?',
      u'The year of the sale, as a disposal, and that year is prepared as a full corporate return.',
    ),
    (
      u'A lender settled a volume bonus after we stopped trading. Where does it go?',
      u'Into the year it was earned. If that is a year you were treating as nil, the year is no longer nil.',
    ),
    (
      u'Four years are unfiled. What is the process?',
      u'Four separate returns, authorised one at a time. Any year without a commission in it is $300.00 plus HST per tax year.',
    ),
    (
      u'What is the order if we are closing the brokerage corporation?',
      u'Receivables and the client book come first, then the outstanding returns. Dissolution is last of all, and clearance has to be obtained before it can complete.',
    ),
  ],
 },
 'franchise-corporations': {
  'name': 'Franchise Corporations',
  'short': 'franchise corporation',
  'plural': 'franchise corporations',
  'kw': 'nil t2 for franchise corporation',
  'title': 'Franchise Corporation Nil T2 | Years After the Outlet Closed',
  'desc': 'A franchisee corporation owes a T2 for every year it outlives the outlet. Why royalties paid after the outlet closed stop a year being nil, and what it costs.',
  'h1': 'Nil T2 Filing for Franchise Corporations',
  'lede': u'The agreement usually outlives the outlet. Royalties and advertising fund contributions can stay payable after the doors shut, and a year with money going out is not a year in which nothing moved. A genuinely still year is $300.00 plus HST per tax year.',
  'intro_h': 'Nil T2 Filing After a Franchise Outlet Closes',
  'intro': (
    u'Closing an outlet and ending a franchise agreement are two different events, and they rarely happen in the same month. A franchisee that has stopped serving customers can still owe royalties, a contribution to the advertising fund or a minimum fee under a term that runs for years yet. That matters for filing because a year in which money moved out is not a year in which nothing moved, so it is not a nil year even with no sales in it.',
    u'The distinction decides the price. A year with no sales and no payments either way is $300.00 plus HST per tax year. A year with royalties or fund contributions going out and no revenue coming in is a return with a loss in it, which is prepared as an ordinary return. What also ends a still year: a transfer or renewal fee, a rebate from the franchisor, equipment sold back or on, and a territory right assigned. Both GIFI schedules go in with the notes checklist and the shareholder schedule.',
  ),
  'notnil_h': 'Where an Unfiled Year Leaves a Franchise Corporation',
  'notnil_boxes': [
    (
      u'The Doors Shut, the Term Runs On',
      u'An outlet can be closed for years while the agreement is still in force, and the corporation meets a year end in every one of them.',
    ),
    (
      u'Money Going Out Still Counts as Movement',
      u'Royalties and fund contributions paid in a year with no sales make that year a loss year rather than a nil one.',
    ),
    (
      u'The Franchisor Checks Before It Consents',
      u'A franchisor asked to consent to a transfer, or to release an indemnity, is where unfiled years get noticed.',
    ),
    (
      u'The Franchise Right Is Itself Property',
      u'What was paid for the franchise is property of the corporation, and what becomes of it has to be reported in the right year.',
    ),
  ],
  'notnil_text': (
    u'Franchise corporations are often kept registered because the agreement, the indemnities and sometimes a territory right are all in the company name and cannot be walked away from. Keeping it is sensible and it does not stop a year end.',
    u'A year with no sales and nothing paid under the agreement is $300.00 plus HST per tax year. Open years are filed oldest first so the franchise right and any balance owing carry forward correctly.',
  ),
  'sched_h': 'Schedules a Franchise Corporation Files',
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      u'What was paid for the franchise right, equipment and fit-out still owned, royalties still owing, the issued shares and the owner’s account.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      u'Sales at nil, with royalties and fund contributions shown where any were paid in the year.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      u'Identifies whoever drew the figures up and the footing they used.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      u'Anyone with 10 per cent or more of the shares, typically the person who signed the agreement and the indemnity.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      u'Accompanies the opening return and is filed once.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      u'While the right and the fit-out are held',
      u'What was paid for the franchise right, together with equipment and leasehold improvements, is depreciable property while the company holds it.',
    ),
  ],
  'sched_note': u'Source: the schedules the Agency expects to accompany a T2, applied to a franchisee whose outlet did not trade. Reviewed 30 November 2026.',
  'sched_boxes': [
    (
      u'Royalties Paid Make It a Loss Year',
      u'A year with contributions going out and no sales coming in is not nil. It is a year with a loss in it, and it is prepared as an ordinary return.',
    ),
    (
      u'A Transfer or Renewal Fee Is an Event',
      u'A fee charged on transferring or renewing the franchise falls into the year it was charged and has to be reported there.',
    ),
    (
      u'The Franchise Right Does Not Vanish',
      u'What was paid for the right stays on the balance sheet until the agreement ends or the right is sold, and it is written down over time rather than at once.',
    ),
  ],
  'chk_yes': [
    u'The outlet made no sales at all in the year',
    u'No royalty, minimum fee or fund contribution was paid',
    u'No transfer, renewal or assignment fee was charged',
    u'No equipment, fit-out or territory right was sold or assigned',
    u'No interest was credited to any account the corporation holds',
  ],
  'chk_no': [
    u'Sales of any amount went through the outlet',
    u'A royalty or advertising fund contribution was paid out',
    u'A transfer, renewal or assignment fee changed hands',
    u'A rebate or allowance came back from the franchisor',
    u'Equipment, the fit-out or a territory right was disposed of',
  ],
  'chk_both': [
    u'A closed outlet still reaches a year end every year',
    u'Nothing is transmitted before the T183CORP is signed',
    u'Schedule 50 carries a line for each tenth of the shares',
    u'The agreement, the indemnities and the lease run on their own terms',
    u'Clearance comes before the company can be dissolved',
  ],
  'why_h': 'Why Franchise Corporations Choose This',
  'why': [
    (
      u'The Year the Outlet Was Dark',
      u'A year after the doors shut with the agreement still running, a year waiting on the franchisor to consent, a year holding a territory.',
    ),
    (
      u'The Agreement Is Read Before a Price',
      u'Whether anything was still payable under the term is what decides nil against loss, so the agreement is checked before any figure is quoted.',
    ),
    (
      u'One Amount for a Year With No Movement',
      u'No sales and nothing paid under the agreement comes to $300.00 plus HST per tax year.',
    ),
    (
      u'Loss Years Are Prepared Properly',
      u'Royalties paid with no sales is a loss year, and it is drawn as an ordinary corporate return at the higher fee.',
    ),
  ],
  'strip': [
    (
      u'Outlet Closed, Term Running',
      u'A shut outlet does not end the agreement or the year.',
    ),
    (
      u'Earliest Open Year First',
      u'Balances only carry forward in order.',
    ),
    (
      u'Authorised in a Browser',
      u'No printing and nothing in the post.',
    ),
  ],
  'svc_h': 'What a Franchise Corporation Commonly Needs Alongside',
  'proc_h': 'How a Franchise Corporation Files a Year With No Trading',
  'proc_lede': u'Four steps, and the agreement is read before the year is priced.',
  'proc_note': u'Royalties and fund contributions decide nil against loss:',
  'steps': [
    (
      u'Read What Was Still Payable',
      u'The agreement and the bank statements are checked for royalties, minimum fees and fund contributions, because a payment out makes the year a loss year.',
    ),
    (
      u'Place the Right and the Fit-Out',
      u'What was paid for the franchise and the equipment stays on the balance sheet. Anything sold or assigned belongs to its year, priced as a full return.',
    ),
    (
      u'Assemble the Return',
      u'Schedule 100 with Schedule 125, the notes checklist and Schedule 50, plus Schedule 8 for the franchise right and the fit-out, and Schedule 24 if this is the first return.',
    ),
    (
      u'Authorise Each Year and Transmit',
      u'One authorisation per year, then the returns are sent. Confirmation arrives inside 3 business days.',
    ),
  ],
  'price_h': 'What a Franchise Corporation Nil Return Costs',
  'price_eyebrow': 'One Charge for Each Still Year',
  'price_text': u'A year with no sales and nothing paid under the agreement is $300.00 plus HST per tax year. For that: a CPA reads the figures and the agreement to settle nil against loss; the return is drawn as the T2 with the GIFI schedules where required, Schedule 50 and Schedule 24 on a first filing; the T183CORP package reaches you for secure e-signing; a registered EFILE electronic filer transmits it; a rejected first transmission is corrected and resent for nothing; and the CRA confirmation arrives by email within 3 business days. Pay a royalty, take a rebate or trade at all, and that year is handled as a full corporate return instead.',
  'geo_h': 'Franchise Corporations Filed Across Every Province',
  'cta_h': 'File the Years the Outlet Was Closed',
  'faq': [
    (
      u'The outlet closed two years ago. Does the company still file?',
      u'It does, for every year it stays on the registry. Closing the outlet does not end the corporation or its year ends.',
    ),
    (
      u'We still pay royalties under the term. Is the year nil?',
      u'No. Money going out is movement, so that year is a loss year rather than a nil one and is prepared at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
    (
      u'Nothing at all moved, in or out. Is that the flat-fee year?',
      u'That is exactly the year this fee is for: no sales, no royalty, no fee and no interest, at $300.00 plus HST per tax year.',
    ),
    (
      u'What happened to the money we paid for the franchise itself?',
      u'It stays on the balance sheet as property of the corporation and is written down over time rather than deducted in one year.',
    ),
    (
      u'The franchisor charged a transfer fee when we sold. Which year?',
      u'The year it was charged. That year is reported as an ordinary return.',
    ),
    (
      u'A rebate came back from the franchisor after we closed. Nil or not?',
      u'Not nil. A rebate received is revenue in the year it arrived, however modest.',
    ),
    (
      u'The fit-out and the equipment went back to the landlord. Does that report?',
      u'It does, in the year it happened, as a disposal set against whatever cost had not yet been claimed.',
    ),
    (
      u'We are still named on an indemnity. Does that change the filing?',
      u'An indemnity is an obligation rather than income or expense, so on its own it does not change whether the year is nil.',
    ),
    (
      u'Three years have gone unfiled since the outlet shut. What now?',
      u'Three returns and three authorisations, oldest first. Any year with nothing moving is $300.00 plus HST per tax year, and any year with royalties paid is quoted as a return with a loss.',
    ),
    (
      u'What has to happen before the corporation can be dissolved?',
      u'The agreement is brought to an end and the right and fit-out dealt with before the outstanding returns go in. Dissolution is the final step, and it waits on a clearance certificate.',
    ),
  ],
 },





 'event-planning-corporations': {
  'name': (
    'Event Planning Corporations'
  ),
  'short': (
    'event planning corporation'
  ),
  'plural': (
    'event planning corporations'
  ),
  'kw': (
    'event planning corporation nil t2'
  ),
  'title': (
    'Event Planning Nil T2 | The Season Nothing Was Booked'
  ),
  'desc': (
    'Planners incorporate and then go a season without work. What makes an empty-diary year a nil year, which deposits break it, and the flat fee for each one.'
  ),
  'h1': (
    'Nil T2 Filing for Event Planning Corporations'
  ),
  'lede': (
    'A diary with nothing in it still reaches a year end. Where no event ran, no deposit was kept and no vendor was paid, the return for that year is $300.00 plus HST per tax year.'
  ),
  'intro_h': (
    'Nil T2 Filing for a Planner With an Empty Diary'
  ),
  'intro': [
    'Event work stops and starts. A corporation can run eleven weddings one year and nothing the next, and the quiet year still carries a year end and a return. What decides whether the return is a nil one is narrower than whether any event actually took place: a deposit the corporation was allowed to keep when a client cancelled is revenue, in the year the cancellation was settled, even though nobody ever walked into a room.',
    'So the test is the bank and the client file rather than the calendar. Where no event ran, no deposit was forfeited to the corporation and nothing was invoiced, the year is nil and the return is $300.00 plus HST per tax year. Where a kept deposit, a planning retainer drawn down or a commission from a venue landed in the year, it is a year with revenue and goes in as an ordinary return.',
  ],
  'notnil_h': (
    'What an Unfiled Year Does to an Event Planning Corporation'
  ),
  'notnil_boxes': [
    (
      'An Empty Calendar Is Still a Tax Year',
      'A year with no bookings reaches its year end on the same date as a busy one, and the return for it falls due six months later.',
    ),
    (
      'A Kept Deposit Is Revenue',
      'When a client cancels and the corporation keeps the deposit, that money is earned in the year the cancellation was settled.',
    ),
    (
      'Venues and Vendors Ask for Filings',
      'A hotel or venue extending credit on a large booking often asks to see that the corporation\'s returns are up to date.',
    ),
    (
      'Equipment Does Not Stop Depreciating',
      'Staging, lighting and sound kit sitting in storage still has to be carried and claimed year by year.',
    ),
  ],
  'notnil_text': [
    'Planners rarely dissolve. The insurance, the vendor accounts and the trading name all live in the company, and a season off is an ordinary part of the trade rather than the end of it. None of that pauses a filing obligation.',
    'Where the diary was empty and no deposit turned into the corporation\'s money, the fee is $300.00 plus HST per tax year. Several open seasons are worked from the oldest forward, because deposits held at one year end are the opening figure of the next.',
  ],
  'sched_h': (
    'Schedules an Event Planning Corporation Files'
  ),
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Always',
      'Client deposits still held, what is owed to venues and vendors, the staging and lighting, the shares and the planner\'s own account.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Always',
      'Fees at nil. A deposit the corporation kept on a cancellation is shown here, in the season the cancellation was settled.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Always',
      'Who drew the figures up, and on what footing.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Always',
      'Anyone at a tenth of a class or more. One planner, one line.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'Opening return',
      'Once only, with the company\'s first T2.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'If the kit is owned',
      'Staging, lighting, sound and a van, written down for as long as the company keeps them.',
    ),
  ],
  'sched_note': (
    'Source: Canada Revenue Agency material on what a T2 carries, read against a planner who ran no events in the year. Reviewed 1 December 2026.'
  ),
  'sched_boxes': [
    (
      'A Held Deposit Is Not Yet Earned',
      'Money taken for an event still to come sits on the balance sheet as a liability. It becomes revenue when the event runs or when the client cancels and the corporation keeps it.',
    ),
    (
      'A Venue Commission Counts',
      'A rebate or commission paid by a hotel or venue on a booking is revenue in the year it was credited, however small the figure.',
    ),
    (
      'Storage Rent Makes It a Loss Year',
      'Paying to store staging through a year with no events is an expense, which makes that year a loss year rather than a nil one.',
    ),
  ],
  'chk_yes': [
    'Not one event went ahead, paid or unpaid',
    'Every deposit held was either refunded or still owed to the client',
    'No retainer was taken into fees',
    'No venue, hotel or caterer credited a commission',
    'Staging and lighting stayed in storage, unhired and unsold',
  ],
  'chk_no': [
    'An event ran, however small the fee',
    'A client cancelled and the corporation kept the deposit',
    'A retainer held from an earlier year was taken into fees',
    'A venue, hotel or caterer credited a commission',
    'Staging, lighting or a vehicle was sold or traded',
  ],
  'chk_both': [
    'A season off still produces a year end and a return behind it',
    'Deposits held at the year end are reported whether or not they are earned',
    'Each year transmitted needs its own signed T183CORP',
    'Public liability cover and vendor accounts renew on their own dates',
    'The company cannot be struck off while a year is outstanding',
  ],
  'why_h': (
    'Why Planners Use This for a Dead Season'
  ),
  'why': [
    (
      'A Season Is a Normal Thing to Lose',
      'Weddings move, corporate budgets get cut, a planner takes a year out. The service assumes the diary was empty rather than treating it as unusual.',
    ),
    (
      'The Deposit Ledger Comes Before the Quote',
      'Whether a cancelled client\'s money became the corporation\'s is the whole question, so that ledger is read before any figure is put in writing.',
    ),
    (
      'Flat, However Many Seasons Are Open',
      'An empty diary year is $300.00 plus HST per tax year, and four of them cost four times that with nothing added.',
    ),
    (
      'A Kept Deposit Is Sent to the Right Service',
      'Where a forfeited deposit or a commission landed, the year is a revenue year and is drawn at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
  ],
  'strip': [
    (
      'A Dead Season Still Closes',
      'The year end does not wait for a booking.',
    ),
    (
      'Oldest Season Leads',
      'Deposits held open one year start the next.',
    ),
    (
      'All of It in a Browser',
      'Nothing to print, nowhere to be.',
    ),
  ],
  'svc_h': (
    'What an Event Planning Corporation Usually Needs Alongside'
  ),
  'proc_h': (
    'Filing a Season With Nothing in the Diary'
  ),
  'proc_lede': (
    'Four steps. The deposit ledger decides the price, so it is read first.'
  ),
  'proc_note': (
    'Where a cancellation went in the corporation\'s favour, the year has revenue:'
  ),
  'steps': [
    (
      'Follow Every Deposit to Its End',
      'Each deposit on the books at the start of the season is traced to an event, a refund, or a cancellation the corporation profited from. Only the last of those is revenue.',
    ),
    (
      'Say Where the Staging Stands',
      'Lighting, staging and a van stay on the books and are written down each year. One sold mid-season belongs to the season it left in.',
    ),
    (
      'Put the Return Together',
      'The balance sheet and income statement schedules, the notes checklist and the shareholder schedule, with Schedule 8 for the kit and Schedule 24 if this is the company\'s first return.',
    ),
    (
      'Sign Per Season, Then Transmit',
      'One T183CORP a season, signed in the portal. A registered EFILE electronic filer sends them and the CRA confirmation follows inside 3 business days.',
    ),
  ],
  'price_h': (
    'The Fee for a Planner\'s Empty Year'
  ),
  'price_eyebrow': (
    'Flat, Per Season'
  ),
  'price_text': (
    'The deposit ledger and the bank are read first, and where the diary was empty the year is $300.00 plus HST per tax year. The work behind that figure: the T2 itself; the balance sheet and income statement schedules where they are required, with Schedule 141 and Schedule 50 alongside; Schedule 8 while the kit is owned; Schedule 24 if the company has never filed; a T183CORP signed securely online; a registered EFILE electronic filer to transmit it; a second attempt at no charge if the Agency rejects the first; and an emailed CRA confirmation inside 3 business days. A kept deposit or a venue commission puts the season at $350.00 plus HST per year, handled at gondaliyacpa.ca.'
  ),
  'geo_h': (
    'Event Planning Corporations Filed in Every Province'
  ),
  'cta_h': (
    'Close Off the Seasons With Nothing in Them'
  ),
  'faq': [
    (
      'We ran no events at all last year. Is a return still due?',
      'Yes. The company was on the registry for the whole twelve months, which is what creates the year end and the return behind it.',
    ),
    (
      'A couple cancelled and we kept the deposit. Is the year nil?',
      'It is not. The moment that money stopped being refundable it became the corporation\'s, and it belongs to the season the cancellation was settled in.',
    ),
    (
      'We refunded every deposit and ran nothing. What then?',
      'Then nothing was earned and nothing kept, and the season is charged at $300.00 plus HST per tax year.',
    ),
    (
      'Deposits for next year are sitting in the account. Does that count?',
      'Not as revenue. Until the event runs or the client walks away, that money is owed back to them and sits as a liability on the balance sheet.',
    ),
    (
      'A hotel paid us a commission on one booking. Which year?',
      'The year the credit was taken. A commission is a fee by another name and it puts revenue in the season it arrived.',
    ),
    (
      'Our staging is in a storage unit we pay for. Nil or not?',
      'Rent going out means a loss, not a nil year, and a loss year is drawn as a full corporate return rather than this one.',
    ),
    (
      'We sold the lighting rig to another planner. Does that report?',
      'It does. The sale is set against whatever cost was still unclaimed on the rig, in the season it was sold.',
    ),
    (
      'Three years went by with no events and no filings. What now?',
      'Three returns and three signatures, working from the oldest forward so the deposit balances line up. Empty years are $300.00 plus HST per tax year each.',
    ),
    (
      'Does the insurance we carry change whether the year is nil?',
      'Premiums are an expense, so a year where the only movement was insurance going out is a loss year rather than a nil one.',
    ),
    (
      'We want to close the company. What has to happen first?',
      'Client deposits are settled, the kit is accounted for and every outstanding year goes in. A clearance certificate is the last thing before dissolution.',
    ),
  ],
 },

 'catering-corporations': {
  'name': (
    'Catering Corporations'
  ),
  'short': (
    'catering corporation'
  ),
  'plural': (
    'catering corporations'
  ),
  'kw': (
    'catering corporation nil t2'
  ),
  'title': (
    'Catering Nil T2 | The Years After the Kitchen Closed'
  ),
  'desc': (
    'A caterer\'s company usually outlives its kitchen. Why binned stock earns nothing but a late cheque does, and the flat fee for a year with no functions.'
  ),
  'h1': (
    'Nil T2 Filing for Catering Corporations'
  ),
  'lede': (
    'Kitchens go quiet before companies close. Where nothing was served, nothing invoiced and nothing collected in the year, the return for it is $300.00 plus HST per tax year.'
  ),
  'intro_h': (
    'Nil T2 Filing for a Catering Company That Served Nobody'
  ),
  'intro': [
    'A catering corporation often stops trading a long while before anyone gets round to winding it up. The kitchen lease ends, the staff move on, and the company sits there holding a name, a vehicle and perhaps a walk-in cooler. Each of those years has a year end and a return behind it, and the return has to be filed whether or not a single tray left the building.',
    'Food thrown out is not a sale, and that catches people out in both directions. Writing off spoiled or donated stock does not create revenue, so it does not end a nil year on its own. Collecting the last invoice from a function served the previous year does, because the fee was earned by this corporation. A year with nothing served and nothing collected is $300.00 plus HST per tax year.',
  ],
  'notnil_h': (
    'Where an Unfiled Year Leaves a Catering Corporation'
  ),
  'notnil_boxes': [
    (
      'The Year Ends With the Kitchen Closed',
      'A corporation that served nobody still reaches its fiscal year end, and the return for that year is due six months after it.',
    ),
    (
      'A Late Payment Lands in Its Own Year',
      'An invoice from an earlier function paid this year is revenue now, which takes the year out of nil.',
    ),
    (
      'Health and Licensing Files Outlive the Trading',
      'A public health permit or a liquor endorsement held in the corporation\'s name keeps the company visible after it stops cooking.',
    ),
    (
      'Equipment Carries On the Books',
      'Ovens, a walk-in cooler and a van stay on the balance sheet and are claimed year by year until they go.',
    ),
  ],
  'notnil_text': [
    'The kitchen goes before the company does. A lease ends, the staff scatter, and what remains is a corporation holding a van, a cooler and a name somebody may yet want to buy. That is a sensible thing to hold on to, and it comes with a return every year.',
    'Served nothing and collected nothing, and the year is $300.00 plus HST per tax year. Where several are outstanding, the oldest is drawn first so the equipment written down in one year opens the next at the right figure.',
  ],
  'sched_h': (
    'Schedules a Catering Corporation Files'
  ),
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Required',
      'Ovens, refrigeration and the van, deposits taken for functions not yet served, anything still owed to the company, the shares and the chef\'s account.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Required',
      'Sales at nil. A late payment on an old function appears here as revenue of the year it came in.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Required',
      'Who assembled the figures, and on what basis.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Required',
      'Anyone holding 10 per cent or more, usually the chef who incorporated.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return only',
      'Filed with the company\'s first T2 and never again.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the kit is held',
      'Ovens, refrigeration, serving equipment and the vehicle, claimed year by year until disposal.',
    ),
  ],
  'sched_note': (
    'Source: the T2 schedule requirements the Canada Revenue Agency sets, taken against a caterer who served no functions in the tax year. Reviewed 1 December 2026.'
  ),
  'sched_boxes': [
    (
      'Spoiled Stock Is Not a Sale',
      'Food written off, donated or binned produces no revenue. On its own it does not take a year out of nil, though it can create a deductible loss.',
    ),
    (
      'The Last Invoice Decides the Year',
      'A fee collected for a function served earlier is revenue in the year the money came in, and that is enough to end the nil year.',
    ),
    (
      'Selling the Kitchen Out Is an Event',
      'Ovens, refrigeration or a van sold to another operator is a disposal, reported in the year it happened against the cost not yet claimed.',
    ),
  ],
  'chk_yes': [
    'No function was served, including anything done as a favour',
    'Nothing arrived on an invoice from an earlier year',
    'No booking was cancelled with the deposit kept',
    'The van and the cooler were neither hired out nor sold',
    'No supplier sent a credit note or a rebate',
  ],
  'chk_no': [
    'A function was served, including one done at cost',
    'A payment arrived on an invoice from an earlier year',
    'A booking was cancelled and the deposit kept',
    'Kitchen equipment or the van changed hands',
    'A supplier rebate or credit note came back to the corporation',
  ],
  'chk_both': [
    'A shut kitchen does not stop the company meeting a year end',
    'Equipment still owned is reported every year until it goes',
    'A T183CORP is signed once for each year sent',
    'Health permits and the vehicle plate run to their own renewal dates',
    'No clearance certificate is issued while a return is outstanding',
  ],
  'why_h': (
    'Why Caterers Use This After the Kitchen Goes'
  ),
  'why': [
    (
      'Written for the Company After the Kitchen',
      'A year holding the van and the name, a year while a buyer is looked for, a year nobody has got round to closing. That is the year this is priced for.',
    ),
    (
      'What Came Into the Bank Decides It',
      'A function served is obvious. A payment on a function served two years ago is the one people miss, so the receipts are read before a price is quoted.',
    ),
    (
      'Flat for Every Closed Year',
      'Nothing served and nothing collected is $300.00 plus HST per tax year, and the figure does not change with the number of years outstanding.',
    ),
    (
      'A Collected Invoice Goes Elsewhere',
      'Money in makes it a trading year, drawn as a full return at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
  ],
  'strip': [
    (
      'Stove Cold, Year Still Ends',
      'Trading stops on its own schedule. The year does not.',
    ),
    (
      'Oldest Closed Year First',
      'Written-down equipment opens the next year.',
    ),
    (
      'Signed From Anywhere',
      'No paperwork in the post.',
    ),
  ],
  'svc_h': (
    'What a Catering Corporation Commonly Needs Alongside'
  ),
  'proc_h': (
    'Filing a Year With the Kitchen Shut'
  ),
  'proc_lede': (
    'Four steps. What came into the bank is what sets the price.'
  ),
  'proc_note': (
    'An old function paid late is the usual thing that breaks a quiet year:'
  ),
  'steps': [
    (
      'Read the Bank Against the Invoice List',
      'Every deposit is matched to a function. One that matches a function served in an earlier year is still revenue, and it is revenue of the year the money landed.',
    ),
    (
      'Write the Stock Off Properly',
      'Food binned or given away earns nothing but can support a loss. The ovens, the cooler and the van stay on the books until the day they are sold.',
    ),
    (
      'Build the Return',
      'The two GIFI schedules with Schedule 141 and Schedule 50, Schedule 8 while the kitchen kit is held, and Schedule 24 if the company has never filed.',
    ),
    (
      'Authorise Each Year and Send',
      'A T183CORP per year, signed in the portal, then a registered EFILE electronic filer transmits. Confirmation from the CRA lands inside 3 business days.',
    ),
  ],
  'price_h': (
    'The Fee for a Year With No Functions'
  ),
  'price_eyebrow': (
    'One Price, Per Closed Year'
  ),
  'price_text': (
    'Nothing served and nothing collected leaves the year at $300.00 plus HST per tax year. A CPA reads the bank against the invoice list and settles the nil question before anything is drawn. The return is the T2 with the GIFI schedules required of it, Schedule 141 with Schedule 50, Schedule 8 while the kitchen kit is held, and Schedule 24 on a first filing. Signing happens online on a T183CORP. A registered EFILE electronic filer transmits, a rejected first attempt is corrected and resent for nothing, and the CRA confirmation is emailed inside 3 business days. Serve a function or bank an old invoice and the year moves to gondaliyacpa.ca at $350.00 plus HST per year.'
  ),
  'geo_h': (
    'Catering Corporations Filed Across Canada'
  ),
  'cta_h': (
    'File the Closed Years and Be Done'
  ),
  'faq': [
    (
      'Our kitchen closed two years ago. Do we still file?',
      'Yes, once for each year the company stays registered. Shutting the kitchen ended the trading and nothing else.',
    ),
    (
      'We served nothing but collected an old invoice. Is that nil?',
      'No. The cheque is revenue of the year it cleared, even though the work behind it was done long before.',
    ),
    (
      'We threw out the walk-in stock. Does that make revenue?',
      'Binned food earns nothing. It can support a loss, and a loss year is drawn as a full return rather than this one.',
    ),
    (
      'Nothing was served and nothing came in. What is the cost?',
      '$300.00 plus HST per tax year, charged once for each year like it.',
    ),
    (
      'Deposits for spring functions are in the account. Nil or not?',
      'Still nil on that account alone. Money taken for a function nobody has served yet is owed back, and it sits as a liability.',
    ),
    (
      'We sold the ovens to another caterer. Which year does that fall in?',
      'In the year the ovens went out of the door. What you were paid for them is weighed against the part of their cost still sitting unclaimed.',
    ),
    (
      'Our public health permit is still active. Does that matter?',
      'Not to the nil question. It does keep the company visible, and visible companies with gaps in their filings get noticed.',
    ),
    (
      'We catered one family event at cost. Still nil?',
      'No. Charging nothing above cost is still a function served, and the year is reported as a trading year.',
    ),
    (
      'Four years are unfiled since the kitchen shut. Where do we start?',
      'At the oldest, working forward. Each year with nothing in it is $300.00 plus HST per tax year.',
    ),
    (
      'What has to be done before we can dissolve the company?',
      'Deposits settled, equipment accounted for, every open year filed. Then the clearance certificate, which is the last step.',
    ),
  ],
 },

 'brewery-corporations': {
  'name': (
    'Brewery Corporations'
  ),
  'short': (
    'brewery corporation'
  ),
  'plural': (
    'brewery corporations'
  ),
  'kw': (
    'brewery corporation nil t2'
  ),
  'title': (
    'Brewery Nil T2 | Idle Years, and Why Duty Is Separate'
  ),
  'desc': (
    'Brewing stops long before a licence is given up. How a nil T2 year differs from the duty returns, and what an idle brewing year is charged at.'
  ),
  'h1': (
    'Nil T2 Filing for Brewery Corporations'
  ),
  'lede': (
    'Tanks can stand idle for a year while the licence stays live. Where no beer was brewed, packaged or removed, the corporate return for that year is $300.00 plus HST per tax year.'
  ),
  'intro_h': (
    'Nil T2 Filing for a Brewery That Brewed Nothing'
  ),
  'intro': [
    'A brewing year can come to nothing and the company still be very much alive: an excise licence held open, tanks and a canning line standing in a leased building, a brand nobody has decided what to do with. Every one of those years ends and carries a T2 behind it. The corporate return is due on the year, not on the output.',
    'One point matters more here than on most quiet companies. The excise duty return is a separate filing on its own schedule, and holding a licence can keep it coming due whether or not a litre was brewed. A nil year on the T2 therefore settles nothing about excise, and the two should never be read as one obligation. Where nothing was brewed, nothing removed from the premises and nothing sold, the T2 for that year is $300.00 plus HST per tax year.',
  ],
  'notnil_h': (
    'What an Unfiled Year Costs a Brewery Corporation'
  ),
  'notnil_boxes': [
    (
      'Idle Tanks Still Reach a Year End',
      'A brewery that produced nothing meets its fiscal year end on the usual date, and the T2 for that year falls due six months later.',
    ),
    (
      'Excise Is a Separate Obligation',
      'Duty returns run on their own schedule under the licence. A nil corporate year does not answer them and the T2 does not include them.',
    ),
    (
      'The Licence Keeps the Company Visible',
      'A live brewing licence and the registrations behind it make an unfiled corporate year straightforward to notice.',
    ),
    (
      'Tanks and the Line Keep Depreciating',
      'Fermenters, a canning or bottling line, kegs and cold storage stay on the balance sheet and are claimed year by year.',
    ),
  ],
  'notnil_text': [
    'Brewers hold on to the company because the licence, the lease, the recipes and the mark are all inside it, and handing a licence back is a decision nobody takes early. Holding it is reasonable. It also means a return every year.',
    'Nothing brewed, nothing removed and nothing sold puts the year at $300.00 plus HST per tax year. Outstanding years are drawn oldest first, so the stock counted at one year end becomes the opening stock of the next.',
  ],
  'sched_h': (
    'Schedules a Brewery Corporation Files'
  ),
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Every year',
      'Fermenters, the packaging line, kegs and cold storage, beer and ingredients on hand, the shares and the founders\' accounts.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Every year',
      'Sales at nil, with taproom, keg or merchandise takings shown wherever there were any.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Every year',
      'Who compiled the figures, and the footing they used.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Every year',
      'Shareholders at 10 per cent or above, which in a brewery is often several founders and an investor.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First T2 only',
      'Goes with the first T2 the company ever files.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the plant is owned',
      'Fermenters, the line, kegs, chillers and the taproom fit-out, written down until they are sold.',
    ),
  ],
  'sched_note': (
    'Source: Canada Revenue Agency material on the schedules a T2 carries, read against a licensed brewery with no production in the year. Duty returns under the licence are a separate filing. Reviewed 1 December 2026.'
  ),
  'sched_boxes': [
    (
      'Beer Removed From the Premises Is an Event',
      'Duty attaches when packaged beer leaves the premises. A removal in the year is activity, and the year is reported as a trading year.',
    ),
    (
      'Unsold Beer in Tank Is Inventory',
      'Finished or fermenting beer the corporation still holds is stock on Schedule 100, not a sale, so holding it leaves a nil year intact.',
    ),
    (
      'Spoiled or Dumped Beer Is a Loss',
      'Product poured out produces no revenue. It can support a deductible loss, which makes the year a loss year rather than a nil one.',
    ),
  ],
  'chk_yes': [
    'No wort was made and no tank was filled',
    'Nothing was packaged and nothing left the premises',
    'The taproom took no money and no growler was filled',
    'No contract or collaboration batch was invoiced',
    'No kegs, plant or brand rights changed hands',
  ],
  'chk_no': [
    'Beer was packaged and removed from the premises',
    'The taproom, a festival or a growler fill took money',
    'A contract or collaboration brew was invoiced',
    'Equipment, kegs or a recipe was sold or licensed out',
    'A supplier allowance or a grant was received in the year',
  ],
  'chk_both': [
    'An idle year still ends and still carries a corporate return',
    'Duty returns run under the licence and are nothing to do with the T2',
    'Stock in tank is counted at every year end, sold or not',
    'Each year sent needs its own signed T183CORP',
    'Dissolution is blocked while any return is outstanding',
  ],
  'why_h': (
    'Why Brewers Use This for an Idle Year'
  ),
  'why': [
    (
      'Built for the Year the Tanks Stood Empty',
      'A licence held open while a buyer is found, a lease carried through a pause, a brand waiting on somebody to decide. None of that is brewing, and all of it still ends a year.',
    ),
    (
      'Duty Is Named, Never Absorbed',
      'The duty returns under a brewing licence are a separate obligation on their own schedule. This fee covers the corporate return and says so plainly.',
    ),
    (
      'One Figure for a Year of Nothing',
      'No brewing, no removals and no sales comes to $300.00 plus HST per tax year, whatever the plant is worth.',
    ),
    (
      'A Pallet Out Changes the Price',
      'Anything removed or sold makes it a trading year, drawn as a full return at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
  ],
  'strip': [
    (
      'Licence Live, Tanks Empty',
      'Holding a licence is not brewing, and the year ends anyway.',
    ),
    (
      'Oldest Idle Year First',
      'Closing stock in one year opens the next.',
    ),
    (
      'Authorised Electronically',
      'No couriers and no appointments.',
    ),
  ],
  'svc_h': (
    'What a Brewery Corporation Usually Needs Alongside'
  ),
  'proc_h': (
    'Filing a Year With Nothing Through the Tanks'
  ),
  'proc_lede': (
    'Four steps. What left the premises is what sets the price.'
  ),
  'proc_note': (
    'A removal is the line between an idle year and a trading one:'
  ),
  'steps': [
    (
      'Read the Production and Removal Log',
      'Brews, packaging runs and anything that left the premises are checked. A removal is what duty attaches to and it is what turns an idle year into a trading one.',
    ),
    (
      'Count What Is Still in Tank',
      'Finished beer, beer still fermenting and the ingredients on hand are stock at the year end. Anything poured away is recorded as a loss, not a sale.',
    ),
    (
      'Draw Up the Return',
      'Balance sheet and income statement schedules, the notes checklist, the shareholder schedule, Schedule 8 for the plant and kegs, and Schedule 24 if this is the opening return.',
    ),
    (
      'Sign and Transmit, Year by Year',
      'A T183CORP for each year, signed online. A registered EFILE electronic filer transmits and the CRA confirmation arrives within 3 business days.',
    ),
  ],
  'price_h': (
    'The Charge for an Idle Brewing Year'
  ),
  'price_eyebrow': (
    'Per Year, Flat'
  ),
  'price_text': (
    'An idle year is $300.00 plus HST per tax year, and the duty returns under the brewing licence are no part of it. For the corporate return: the production and sales records are read by a CPA to settle whether the year was nil, then the T2 is drawn with the GIFI schedules it requires, the notes checklist, the shareholder list, Schedule 8 for the plant, and Schedule 24 where this is a first filing. The T183CORP is signed online and transmitted by a registered EFILE electronic filer, with a corrected resend at no charge if the Agency rejects it, and the CRA confirmation inside 3 business days. Brew or sell anything and the year becomes a full return at $350.00 plus HST per year at gondaliyacpa.ca.'
  ),
  'geo_h': (
    'Brewery Corporations Filed in Every Province'
  ),
  'cta_h': (
    'File the Years the Line Never Ran'
  ),
  'faq': [
    (
      'We brewed nothing last year but kept the licence. Is a T2 due?',
      'Yes. The company existed for the full twelve months, and that is what puts a year end and a return behind it.',
    ),
    (
      'Does the nil T2 deal with our excise duty returns?',
      'No, and it is worth being clear about. Duty returns are made under the brewing licence on their own schedule, and nothing in a T2 answers them.',
    ),
    (
      'We have finished beer sitting in tank. Does holding it end the nil year?',
      'Holding it does not. Beer in tank is stock at the year end, and it is the removal or the sale that produces revenue.',
    ),
    (
      'One pallet went out to a bar in December. Still nil?',
      'No. Something left the premises, so the year is a trading year and the return is drawn accordingly.',
    ),
    (
      'We dumped a spoiled batch. Does that create revenue?',
      'Nothing is earned by pouring beer away. It can support a loss, and a loss makes the year a full return rather than a nil one.',
    ),
    (
      'Nothing brewed, nothing sold, nothing removed. What is the fee?',
      'Then the licence was held and nothing was made under it. That is $300.00 plus HST per tax year, and the duty returns still stand on their own.',
    ),
    (
      'Our fermenters are leased, not owned. Does that change the schedules?',
      'Lease payments are an expense rather than plant, so Schedule 8 may not apply and a year with rent going out is a loss year.',
    ),
    (
      'We sold the brand and the recipes. Which year does that land in?',
      'The year the sale went through, reported as a disposal in a full return for that year.',
    ),
    (
      'Three years are unfiled while we decided what to do. Where do we start?',
      'Oldest first, so the stock and plant figures carry correctly. Idle years are $300.00 plus HST per tax year.',
    ),
    (
      'We want to close the brewery company. What comes first?',
      'The licence is surrendered properly, the plant and stock are accounted for and the outstanding returns go in. Clearance comes last.',
    ),
  ],
 },

 'import-corporations': {
  'name': (
    'Import Corporations'
  ),
  'short': (
    'import corporation'
  ),
  'plural': (
    'import corporations'
  ),
  'kw': (
    'import corporation nil t2'
  ),
  'title': (
    'Import Nil T2 | Years Between Containers'
  ),
  'desc': (
    'An importer\'s company can hold stock and accounts for years without a sale. Why warehoused goods earn nothing but a duty refund does, and the fee per year.'
  ),
  'h1': (
    'Nil T2 Filing for Import Corporations'
  ),
  'lede': (
    'An importer can hold accounts, a licence and a container of stock and still trade nothing all year. Where nothing was sold and nothing refunded, that year is $300.00 plus HST per tax year.'
  ),
  'intro_h': (
    'Nil T2 Filing for an Importer With No Shipments'
  ),
  'intro': [
    'Importing stops faster than the paperwork behind it. A corporation can keep its import and export account open, its broker on file and a pallet of unsold goods in a warehouse for years after the last container cleared. Each of those years reaches a year end, and the T2 for it is due regardless of whether anything moved.',
    'Two things are easy to misread. Goods sitting in a warehouse, bonded or not, are inventory and not a sale, so holding them does not end a nil year. A duty or tax refund arriving from an earlier shipment does end it, because money came back to the corporation in that year. A year with nothing sold, nothing cleared and no refund received is $300.00 plus HST per tax year.',
  ],
  'notnil_h': (
    'Where an Unfiled Year Leaves an Import Corporation'
  ),
  'notnil_boxes': [
    (
      'No Containers Does Not Mean No Year',
      'A year in which nothing was imported or sold ends on the usual date and carries a corporate return with it.',
    ),
    (
      'A Duty Refund Is Money Received',
      'A drawback or a refund of duty or tax on an earlier shipment is received in a year, and that year is not a nil one.',
    ),
    (
      'Import Accounts Keep the File Open',
      'An import and export account left active keeps the corporation on the record long after the last shipment cleared.',
    ),
    (
      'Warehoused Stock Has to Be Carried',
      'Unsold goods remain the corporation\'s inventory and are reported on the balance sheet year after year.',
    ),
  ],
  'notnil_text': [
    'Importers keep the company because the supplier relationships, the account numbers and often a pallet of unsold goods all sit in it, and closing it means dealing with the goods first. Reasonable enough, and it leaves a return due each year.',
    'No sale, no clearance and no refund puts the year at $300.00 plus HST per tax year. Outstanding years are drawn from the oldest forward, because stock counted at one year end is the opening figure of the next.',
  ],
  'sched_h': (
    'Schedules an Import Corporation Files'
  ),
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'In every return',
      'Unsold goods wherever they are stored, duty and tax recoverable, what is owed to suppliers, the shares and the importer\'s account.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'In every return',
      'Sales at nil, with any refund of duty or tax shown as income of the year it was paid.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'In every return',
      'Who prepared the figures, and on what basis.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'In every return',
      'Whoever holds a tenth or more, often one importer or a pair of partners.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'Once, at the start',
      'Filed once, with the company\'s very first T2.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'If racking or a forklift is owned',
      'Racking, a forklift and office equipment, written down for as long as they are held.',
    ),
  ],
  'sched_note': (
    'Source: the schedules the Canada Revenue Agency expects a T2 to carry, applied to an importer with no shipments and no sales in the year. Reviewed 1 December 2026.'
  ),
  'sched_boxes': [
    (
      'Stock in a Warehouse Is Not Revenue',
      'Goods held, in free circulation or in bond, are inventory on Schedule 100. The sale, not the arrival, is what produces revenue.',
    ),
    (
      'A Drawback Received Ends the Nil Year',
      'Duty or tax refunded on an earlier import is money in, so the year it arrives is reported as an ordinary return.',
    ),
    (
      'Storage and Broker Fees Make a Loss Year',
      'Warehouse rent and broker charges paid in a year with no sales are expenses, so that year is a loss year rather than a nil one.',
    ),
  ],
  'chk_yes': [
    'Nothing was sold, here or abroad',
    'No entry was made and nothing cleared customs',
    'No duty or tax refund was paid to the company',
    'No stock was written off or abandoned',
    'No supplier sent a credit, allowance or rebate',
  ],
  'chk_no': [
    'Goods were sold, including a clearance sale of old stock',
    'A shipment cleared customs in the year',
    'A drawback or refund of duty or tax came back',
    'A supplier credit, allowance or rebate was received',
    'Racking, a forklift or office equipment was sold',
  ],
  'chk_both': [
    'A year without a container still ends and still carries a return',
    'Unsold goods are counted at every year end wherever they sit',
    'A T183CORP is signed for each year before it is sent',
    'An import account stays open until it is closed, on its own terms',
    'A clearance certificate comes before the company can be wound up',
  ],
  'why_h': (
    'Why Importers Use This Between Containers'
  ),
  'why': [
    (
      'For the Year Between Containers',
      'A year after the last shipment cleared, a year sitting on stock that will not move, a year keeping the accounts alive while a new supplier is found.',
    ),
    (
      'Refunds Are Hunted Before Anything Is Quoted',
      'A drawback or a duty refund is the one thing that quietly turns an empty year into a revenue year, so the bank and the broker\'s statements are read first.',
    ),
    (
      'One Figure, However Much Stock Sits There',
      'Nothing sold, nothing cleared and no refund received is $300.00 plus HST per tax year. The size of the inventory does not move the price.',
    ),
    (
      'A Sale or a Refund Goes Elsewhere',
      'Either one makes the year a trading year, drawn as a full return at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
  ],
  'strip': [
    (
      'No Containers, Still a Year',
      'The registry sets the year end, not the port.',
    ),
    (
      'Oldest Year Leads',
      'Closing stock becomes opening stock.',
    ),
    (
      'Done in a Browser',
      'Nothing printed and nothing couriered.',
    ),
  ],
  'svc_h': (
    'What an Import Corporation Commonly Needs Alongside'
  ),
  'proc_h': (
    'Filing a Year With No Containers'
  ),
  'proc_lede': (
    'Four steps. The broker\'s paperwork and the bank set the price.'
  ),
  'proc_note': (
    'A refund coming back is what breaks a quiet year:'
  ),
  'steps': [
    (
      'Hunt for Refunds and Credits',
      'The bank and the broker\'s file are read for a drawback, a duty or tax refund or a supplier credit. Any of those is money in, and money in ends the nil year.',
    ),
    (
      'Count the Goods, Wherever They Are',
      'Stock still held is reported at the year end whether it sits in a warehouse or in bond. Goods written off or abandoned are a loss rather than a sale.',
    ),
    (
      'Prepare the Return',
      'The two GIFI schedules with Schedules 141 and 50, Schedule 8 where racking or a forklift is owned, and Schedule 24 on a first return.',
    ),
    (
      'Sign Each Year, Then Transmit',
      'One T183CORP a year, signed online, and a registered EFILE electronic filer sends them. The CRA confirmation follows inside 3 business days.',
    ),
  ],
  'price_h': (
    'The Fee for a Year With No Shipments'
  ),
  'price_eyebrow': (
    'Flat, Per Year'
  ),
  'price_text': (
    'Three parts to it, and $300.00 plus HST per tax year covers all three. First, a CPA reads the bank and the broker\'s file and establishes whether anything came back to the company. Second, the return is drawn: the T2, its GIFI schedules, Schedules 141 and 50, Schedule 8 where racking or a forklift is owned, and Schedule 24 on a first filing. Third, you sign the T183CORP online. Transmission is by a registered EFILE electronic filer. If the Agency bounces the first attempt it is put right and sent again at no cost, and the confirmation from the CRA follows by email inside 3 business days. Sell goods or take a refund and that year is a full return at $350.00 plus HST per year at gondaliyacpa.ca.'
  ),
  'geo_h': (
    'Import Corporations Filed Across Canada'
  ),
  'cta_h': (
    'File the Years Nothing Came Through'
  ),
  'faq': [
    (
      'Not a single container came in last year. Is there still a T2 to file?',
      'There is. The return attaches to the company rather than to its trade, so a year with no freight in it still counts.',
    ),
    (
      'A pallet of old stock is still in the warehouse. Does that count?',
      'Not as revenue. Unsold goods are counted as stock at the year end, and the sale is what produces income.',
    ),
    (
      'A duty refund came back on a shipment from two years ago. Nil?',
      'No. The money arrived this year, so this year is the revenue year, whatever year the shipment belonged to.',
    ),
    (
      'Nothing sold, nothing cleared, no refund. What is the charge?',
      'That is the year this price is built for. It comes to $300.00 plus HST per tax year, whether the warehouse is empty or still stacked with goods nobody has bought.',
    ),
    (
      'We pay monthly warehouse rent and nothing else. Is the year nil?',
      'Rent is money spent, so the year closes at a loss and the fuller return applies to it.',
    ),
    (
      'Our import and export account is still open. Does it have to be closed?',
      'Not for the T2. An open account does keep the company on the record, which is often how a gap in filings surfaces.',
    ),
    (
      'We abandoned goods rather than pay the storage. Does that report?',
      'It does, as stock written off in that year. A write-off is a loss, not a sale.',
    ),
    (
      'We sold the racking and the forklift. Which year?',
      'The year of the sale, set against whatever cost was still unclaimed on them.',
    ),
    (
      'Five years went unfiled after the last shipment. Where do we begin?',
      'Begin at the earliest so the stock figures line up, then work up. Each empty year is $300.00 plus HST per tax year.',
    ),
    (
      'What must happen before the company can be wound up?',
      'The goods are dealt with, the accounts are closed, the outstanding returns go in, and a clearance certificate is the final step.',
    ),
  ],
 },

 'pharmacy-corporations': {
  'name': (
    'Pharmacy Corporations'
  ),
  'short': (
    'pharmacy corporation'
  ),
  'plural': (
    'pharmacy corporations'
  ),
  'kw': (
    'pharmacy corporation nil t2'
  ),
  'title': (
    'Pharmacy Nil T2 | Years After the Last Prescription'
  ),
  'desc': (
    'Drug plans settle long after a dispensary closes. Why a plan payment for old scripts ends a nil year, and what a year with no dispensing is charged at.'
  ),
  'h1': (
    'Nil T2 Filing for Pharmacy Corporations'
  ),
  'lede': (
    'Third-party plans settle long after a dispensary stops filling scripts. Where no plan money arrived and nothing was dispensed or sold, the year is $300.00 plus HST per tax year.'
  ),
  'intro_h': (
    'Nil T2 Filing After a Dispensary Stops Filling Scripts'
  ),
  'intro': [
    'A pharmacy corporation usually survives the dispensary by a good while. The prescription records are transferred to another pharmacist, the stock goes back or across to a buyer, and the company is left holding an accreditation, a lease assignment and whatever the plans have not yet paid. Each remaining year ends and carries a corporate return.',
    'The thing that most often ends a quiet year here is a drug plan. A payment from a public or private plan for prescriptions filled before the doors closed belongs to the year the money was received, and a reconciliation or clawback settled in the year does the same. So a year with no dispensing can still be a revenue year. Where no plan money came in, nothing was dispensed and nothing sold, the return is $300.00 plus HST per tax year.',
  ],
  'notnil_h': (
    'What an Unfiled Year Costs a Pharmacy Corporation'
  ),
  'notnil_boxes': [
    (
      'A Closed Dispensary Still Has a Year End',
      'The corporation reaches its fiscal year end whether or not a single prescription was filled, and the return falls due six months after.',
    ),
    (
      'Plan Settlements Arrive Late',
      'Public and private plans pay and reconcile months behind the dispensing, and money received in a year makes that year a revenue year.',
    ),
    (
      'Accreditation Keeps the Company on File',
      'A pharmacy accreditation or a licence held in the corporation\'s name keeps it visible well after the dispensing has stopped.',
    ),
    (
      'Fixtures and Robotics Stay on the Books',
      'Dispensing robotics, shelving, a safe and refrigeration remain the corporation\'s property and are claimed year by year.',
    ),
  ],
  'notnil_text': [
    'Pharmacists keep the company after a sale or a closure because the accreditation, the lease and the plan accounts are inside it and the remittances are still running off. That is prudence rather than neglect. It is also a return every year.',
    'Nothing dispensed, no plan money and no sale leaves the year at $300.00 plus HST per tax year. Where years have stacked up, the oldest is drawn first so what the plans still owed at one year end opens the next.',
  ],
  'sched_h': (
    'Schedules a Pharmacy Corporation Files'
  ),
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Each year',
      'What the drug plans still owe, stock on hand or returned, fixtures and robotics, the shares and the pharmacist\'s account.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Each year',
      'Dispensing at nil, with any plan settlement or adjustment shown in the year it was settled.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Each year',
      'Who put the figures together, and the basis used.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Each year',
      'Anyone at 10 per cent or above, commonly the pharmacist and sometimes a holding company.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'Opening year',
      'Filed once, with the company\'s first T2.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While fixtures are held',
      'Dispensing robotics, shelving, refrigeration, a safe and the fit-out, claimed until they go.',
    ),
  ],
  'sched_note': (
    'Source: Canada Revenue Agency material on what accompanies a T2, read against a pharmacy company that dispensed nothing in the year. Reviewed 1 December 2026.'
  ),
  'sched_boxes': [
    (
      'A Plan Payment Ends the Nil Year',
      'Money from a public or private drug plan for earlier prescriptions is revenue of the year it was received, so that year is an ordinary return.',
    ),
    (
      'A Clawback Is Also an Event',
      'A plan recovering an overpayment moves money in the year it is settled, which puts figures on the income statement either way.',
    ),
    (
      'Returned Stock Is Not a Sale',
      'Drugs returned to a wholesaler for credit reduce inventory rather than produce sales, though a credit received is money in.',
    ),
  ],
  'chk_yes': [
    'Not one prescription was filled',
    'No plan paid, reconciled or recovered anything',
    'The front shop sold nothing at all',
    'Fixtures, robotics and stock stayed where they were',
    'No account in the company name was credited with interest',
  ],
  'chk_no': [
    'A prescription was dispensed, however few',
    'A public or private plan paid, reconciled or clawed back',
    'Front-shop stock or a cosmetic line was sold',
    'A wholesaler credit for returned stock was received',
    'Robotics, shelving or refrigeration changed hands',
  ],
  'chk_both': [
    'A closed dispensary does not stop the company meeting a year end',
    'What the plans still owe is reported at each year end',
    'Each year sent carries its own signed T183CORP',
    'An accreditation lapses or is surrendered on its own terms',
    'Winding up waits on a clearance certificate',
  ],
  'why_h': (
    'Why Pharmacists Use This After a Closure'
  ),
  'why': [
    (
      'For the Years the Plans Are Still Settling',
      'Records transferred, doors shut, and remittances still trickling in. The company has to stay filed through all of it, and this is the fee for the years nothing arrives.',
    ),
    (
      'Remittances Read Before a Price',
      'A plan settling an old claim is the usual reason a closed pharmacy\'s year is not nil, so the remittance history is checked before anything is quoted.',
    ),
    (
      'Flat for Each Year With No Dispensing',
      'Nothing filled, nothing paid and nothing sold is $300.00 plus HST per tax year, however long the run of years.',
    ),
    (
      'A Settlement Sends the Year Elsewhere',
      'Plan money or a front-shop sale makes it a revenue year, drawn as a full return at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
  ],
  'strip': [
    (
      'Counter Closed, Year Open',
      'The registry, not the dispensary, sets the year end.',
    ),
    (
      'Oldest Year Leads',
      'What the plans owed carries forward in order.',
    ),
    (
      'Signed Online',
      'Nothing to print and nothing to post.',
    ),
  ],
  'svc_h': (
    'What a Pharmacy Corporation Usually Needs Alongside'
  ),
  'proc_h': (
    'Filing a Year With Nothing Dispensed'
  ),
  'proc_lede': (
    'Four steps. The plan remittances are read before any price is given.'
  ),
  'proc_note': (
    'Plan money arriving late is what breaks a quiet year:'
  ),
  'steps': [
    (
      'Work Through the Remittances',
      'Every deposit is matched to a plan statement, because a settlement, an adjustment or a recovery all put figures into the year they were settled in.',
    ),
    (
      'Place the Stock and the Fixtures',
      'Drugs returned for credit reduce stock, and a credit received is money in. Robotics, shelving and refrigeration stay on the books until sold.',
    ),
    (
      'Make Up the Return',
      'Balance sheet and income statement schedules, the notes checklist plus Schedule 50, Schedule 8 while the fixtures are held, and Schedule 24 on an opening return.',
    ),
    (
      'Authorise and Transmit Each Year',
      'A T183CORP for every year, signed in the portal, then a registered EFILE electronic filer sends them. CRA confirmation arrives inside 3 business days.',
    ),
  ],
  'price_h': (
    'The Fee for a Year With No Dispensing'
  ),
  'price_eyebrow': (
    'One Price Per Year'
  ),
  'price_text': (
    'The charge for a year with nothing dispensed is $300.00 plus HST per tax year. A CPA goes through the remittance history and the bank to settle the nil question. The return is drawn as the T2, with the GIFI schedules where they are required, the notes checklist plus Schedule 50, Schedule 8 while fixtures are held, and Schedule 24 on a first filing. You sign one T183CORP in the portal. A registered EFILE electronic filer transmits it, any rejection is corrected and resent at no charge, and the CRA confirmation is emailed inside 3 business days. Plan money or a front-shop sale moves the year to gondaliyacpa.ca at $350.00 plus HST per year.'
  ),
  'geo_h': (
    'Pharmacy Corporations Filed in Every Province'
  ),
  'cta_h': (
    'File the Years Since the Doors Closed'
  ),
  'faq': [
    (
      'The dispensary closed last year. Does the company still file?',
      'Yes, for every year it stays registered. Transferring the prescription records ended the dispensing and nothing more.',
    ),
    (
      'A plan paid us for scripts filled before we closed. Is the year nil?',
      'No. That money is income of the year it arrived, however long ago the prescriptions were filled.',
    ),
    (
      'A plan clawed back an overpayment. Does that end the nil year?',
      'It puts a figure on the income statement for that year, so the return is a full one rather than a nil one.',
    ),
    (
      'Nothing dispensed, nothing received, nothing sold. What is the fee?',
      'Then there was nothing in the year at all, and the charge is $300.00 plus HST per tax year, with each earlier year the same.',
    ),
    (
      'We still hold the accreditation. Does that change anything?',
      'Not the nil question. It does keep the company visible, and that is often how an unfiled year gets picked up.',
    ),
    (
      'Stock went back to the wholesaler for credit. Nil or not?',
      'Returning stock is not a sale, but a credit paid to the company is money in, and that ends the nil year.',
    ),
    (
      'We sold the dispensing robot. Which year does it fall in?',
      'In the year the robot was handed over. The proceeds come off whatever of its cost had not yet been written down.',
    ),
    (
      'Does transferring patient records create any revenue?',
      'The transfer by itself does not. A payment for goodwill or for the file is revenue of the year it was received.',
    ),
    (
      'Two years are unfiled while the plans settled. Where do we start?',
      'Earliest first, then up through the run. A year with no plan money in it is $300.00 plus HST per tax year.',
    ),
    (
      'What has to happen before the pharmacy company is dissolved?',
      'The accreditation and plan accounts are closed off, stock and fixtures are dealt with, outstanding years are filed, and clearance is last.',
    ),
  ],
 },

 'physiotherapy-corporations': {
  'name': (
    'Physiotherapy Corporations'
  ),
  'short': (
    'physiotherapy corporation'
  ),
  'plural': (
    'physiotherapy corporations'
  ),
  'kw': (
    'physiotherapy corporation nil t2'
  ),
  'title': (
    'Physiotherapy Nil T2 | Years With the Room Unused'
  ),
  'desc': (
    'A physiotherapy company can hold its certificate through a year with no treatment. Why an unused prepaid block becomes income, and the fee for a quiet year.'
  ),
  'h1': (
    'Nil T2 Filing for Physiotherapy Corporations'
  ),
  'lede': (
    'Insurers pay weeks behind the treatment and prepaid blocks go unredeemed. Where no patient was seen and no insurer paid, the year\'s return is $300.00 plus HST per tax year.'
  ),
  'intro_h': (
    'Nil T2 Filing for a Clinic That Treated Nobody'
  ),
  'intro': [
    'A physiotherapy professional corporation can hold its certificate of authorization through a year in which nobody was treated: a practitioner on leave, a clinic between premises, a corporation kept while a partnership is unwound. The year still ends on its usual date and the T2 behind it is still due.',
    'Two patterns decide whether that year is nil. Insurers and extended health plans settle behind the treatment, so a payment landing this year for sessions given last year is revenue now. And a block of treatments a patient paid for in advance but never used stops being a liability and becomes revenue when the clinic treats it as forfeited. A year with nobody seen, no insurer payment and no forfeited block is $300.00 plus HST per tax year.',
  ],
  'notnil_h': (
    'Where an Unfiled Year Leaves a Physiotherapy Corporation'
  ),
  'notnil_boxes': [
    (
      'A Year Without Patients Still Ends',
      'The fiscal year arrives on schedule whether or not the treatment room was used, and the return is due six months later.',
    ),
    (
      'Insurers Settle in Arrears',
      'Direct billing is paid behind the treatment, so money for last year\'s sessions can be the only thing that lands in this one.',
    ),
    (
      'The Certificate Keeps the Corporation Visible',
      'A certificate of authorization held with the regulator keeps the company on the record after the practice pauses.',
    ),
    (
      'Clinic Equipment Keeps Being Claimed',
      'Tables, modalities, exercise equipment and the fit-out remain on the balance sheet and are written down year by year.',
    ),
  ],
  'notnil_text': [
    'A pause is common in this work: parental leave, a move between premises, a partnership being unwound. The certificate, the lease and the billing arrangements all stay in the company, because reinstating them is harder than holding them.',
    'Nobody treated, no insurer payment and no forfeited prepayment leaves the year at $300.00 plus HST per tax year. Stacked years are drawn oldest first, so blocks owed to patients at one year end open the next.',
  ],
  'sched_h': (
    'Schedules a Physiotherapy Corporation Files'
  ),
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Goes in',
      'What insurers still owe, treatment blocks paid for and not used, tables and equipment, the shares and the practitioner\'s account.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Goes in',
      'Treatment at nil, with any settlement or released prepayment shown in the year it was taken to income.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Goes in',
      'Who compiled the figures, and on what footing.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Goes in',
      'Shareholders of a tenth or more, which in a professional corporation is limited to the practitioner and permitted family holders.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First filing',
      'Accompanies the first T2 and is not repeated.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the equipment is held',
      'Treatment tables, modalities, exercise equipment and leasehold improvements, claimed until disposal.',
    ),
  ],
  'sched_note': (
    'Source: the schedules the Canada Revenue Agency expects with a T2, applied to a physiotherapy professional corporation that treated nobody in the year. Reviewed 1 December 2026.'
  ),
  'sched_boxes': [
    (
      'An Unused Prepaid Block Becomes Revenue',
      'Sessions paid for and never taken sit as a liability until the clinic treats them as forfeited, at which point they are revenue of that year.',
    ),
    (
      'An Insurer Payment Lands in Its Own Year',
      'A direct-billed settlement received this year for treatment given earlier is revenue now, which ends the nil year.',
    ),
    (
      'A Locum Fee Paid Out Is an Expense',
      'Paying a locum or a contractor in a year with no patient revenue is spending, so the year is a loss year rather than a nil one.',
    ),
  ],
  'chk_yes': [
    'No patient was seen, billed or otherwise',
    'No insurer or health plan paid anything at all',
    'No prepaid block was treated as forfeited',
    'No braces, supports or supplies were sold',
    'Nothing in the treatment room was sold or hired out',
  ],
  'chk_no': [
    'A patient was treated, including a single assessment',
    'An insurer settled a claim from any year',
    'An unused prepaid block was treated as forfeited',
    'Braces, supports or supplies were sold to a patient',
    'Treatment equipment or the fit-out was sold or assigned',
  ],
  'chk_both': [
    'A pause in practice does not pause the company\'s year end',
    'Treatment blocks patients have paid for are reported until used or released',
    'A T183CORP is signed once for each year sent',
    'The certificate of authorization renews on the regulator\'s timetable',
    'Dissolution is blocked while any year is outstanding',
  ],
  'why_h': (
    'Why Physiotherapists Use This for a Pause'
  ),
  'why': [
    (
      'For the Year the Room Was Not Used',
      'A year on leave, a year between premises, a year holding the certificate while a partnership is untangled. The company still meets a year end in each one.',
    ),
    (
      'Two Things Are Checked First',
      'An insurer settling an old claim, and a prepaid block nobody came back to use. Either one makes the year a revenue year, so both are checked before a price.',
    ),
    (
      'Flat, However Long the Pause',
      'Nobody treated, nothing paid and nothing forfeited is $300.00 plus HST per tax year, and a three-year pause is three of those.',
    ),
    (
      'A Settlement Is Priced as a Revenue Year',
      'Insurer money or a released block makes it a full return, drawn at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
  ],
  'strip': [
    (
      'Practice Paused, Year Not',
      'A year end arrives whether or not the room is used.',
    ),
    (
      'Oldest Year First',
      'Blocks owed carry forward in sequence.',
    ),
    (
      'Authorised in a Browser',
      'No printing and nowhere to be.',
    ),
  ],
  'svc_h': (
    'What a Physiotherapy Corporation Commonly Needs Alongside'
  ),
  'proc_h': (
    'Filing a Year With No Treatment Given'
  ),
  'proc_lede': (
    'Four steps. Insurer receipts and prepaid blocks come before the price.'
  ),
  'proc_note': (
    'A settlement, or a block nobody came back for, breaks a quiet year:'
  ),
  'steps': [
    (
      'Match Deposits to Claims',
      'An insurer paying this year for treatment given last year is income now. Every deposit is traced back to the claim behind it before the year is called nil.',
    ),
    (
      'Look at the Unused Blocks',
      'Sessions paid for and never taken are owed to the patient until the company releases them. The release is what turns them into income, in that year.',
    ),
    (
      'Prepare the Return',
      'The two GIFI schedules, Schedule 141, Schedule 50, Schedule 8 while the equipment is held, and Schedule 24 if this is a first return.',
    ),
    (
      'Sign Per Year and Send',
      'One T183CORP a year, signed online, then a registered EFILE electronic filer transmits. Confirmation from the CRA follows inside 3 business days.',
    ),
  ],
  'price_h': (
    'The Fee for a Year With No Treatment'
  ),
  'price_eyebrow': (
    'Flat for the Year'
  ),
  'price_text': (
    'For $300.00 plus HST per tax year: the insurer receipts and the unused blocks are read to settle whether the year was nil; the T2 is prepared with the GIFI schedules it requires, Schedule 141, Schedule 50, Schedule 8 while the equipment is held, and Schedule 24 where the company has not filed before; the T183CORP comes to you for secure online signing; a registered EFILE electronic filer sends it; a rejected transmission is corrected and resent for nothing; and the CRA confirmation is emailed within 3 business days. Treatment given or a settlement received makes it a full return at $350.00 plus HST per year at gondaliyacpa.ca.'
  ),
  'geo_h': (
    'Physiotherapy Corporations Filed Across Canada'
  ),
  'cta_h': (
    'File the Years Nobody Was Treated'
  ),
  'faq': [
    (
      'Nobody was treated last year. Is the corporate return still due?',
      'Yes. The company existed through the year, and that is enough to create the year end and the return behind it.',
    ),
    (
      'An insurer paid in March for treatment given in November. Which year?',
      'The year the money arrived. Receipts fall into their own year regardless of when the treatment happened.',
    ),
    (
      'Patients prepaid for blocks they never used. Does that count?',
      'Not while the sessions are still owed to them. Once the company releases them they are income of the year of the release.',
    ),
    (
      'Nothing treated, nothing received, nothing released. What is the charge?',
      'A pause with nothing moving through it comes to $300.00 plus HST per tax year, for each year the pause lasted.',
    ),
    (
      'We paid a locum but saw no patients ourselves. Is the year nil?',
      'A fee going out makes it a loss year, which is drawn as a full return rather than under this fee.',
    ),
    (
      'We hold the certificate but did not practise. Does it matter?',
      'Not to whether the year is nil. It does keep the company visible to anyone looking at its filings.',
    ),
    (
      'We sold the tables and modalities. Does that report?',
      'It reports in the year the equipment left the room. The proceeds are set against whatever part of the tables\' and modalities\' cost had not yet been written down.',
    ),
    (
      'Does rent on an empty clinic space change the year?',
      'It does. Rent is an expense, so a year with rent and no treatment income is a loss year.',
    ),
    (
      'Three years are unfiled while the practice was paused. Where do we start?',
      'At the oldest and forward. Years with nothing in them are $300.00 plus HST per tax year.',
    ),
    (
      'What comes first if we want to close the professional corporation?',
      'The certificate is dealt with, prepaid blocks are settled with patients, every open year is filed, and clearance is the last step.',
    ),
  ],
 },

 'architecture-corporations': {
  'name': (
    'Architecture Corporations'
  ),
  'short': (
    'architecture corporation'
  ),
  'plural': (
    'architecture corporations'
  ),
  'kw': (
    'architecture corporation nil t2'
  ),
  'title': (
    'Architecture Nil T2 | Years Waiting on Approvals'
  ),
  'desc': (
    'Practices go a year without billing while projects wait on approvals. Why finished drawings earn nothing until invoiced, and the fee for an unbilled year.'
  ),
  'h1': (
    'Nil T2 Filing for Architecture Corporations'
  ),
  'lede': (
    'Projects stall for years with the drawings finished and the fee unbilled. Where no fee was billed or collected in the year, that return is $300.00 plus HST per tax year.'
  ),
  'intro_h': (
    'Nil T2 Filing for a Practice With No Live Projects'
  ),
  'intro': [
    'An architectural practice can go a whole year without billing: a development waiting on a rezoning, a client who has stopped answering, a sole practitioner holding the corporation while employed elsewhere. The certificate of practice stays with the regulator, the professional liability cover runs on, and the corporation reaches a year end exactly as it would in a busy year.',
    'What ends the nil year is a billing, not a drawing. Work in progress on a stalled project sits unbilled and produces no revenue, so a year spent finishing drawings nobody has been invoiced for can still be nil. The moment a progress or milestone fee is billed, or a long-outstanding fee is collected, the year has revenue in it. A year with nothing billed and nothing collected is $300.00 plus HST per tax year.',
  ],
  'notnil_h': (
    'What an Unfiled Year Costs an Architecture Corporation'
  ),
  'notnil_boxes': [
    (
      'A Year With No Billings Still Ends',
      'The fiscal year arrives whether or not a fee went out, and the return behind it is due six months after that date.',
    ),
    (
      'A Milestone Fee Ends the Nil Year',
      'A progress billing on a project that finally moves is revenue of the year it was billed, however long the project stalled.',
    ),
    (
      'The Certificate of Practice Is On File',
      'A practice certificate held with the regulator keeps the corporation on the record through a year with no work.',
    ),
    (
      'Software and Plotters Are Still Claimed',
      'Workstations, a plotter and the office fit-out remain the corporation\'s property and are written down year after year.',
    ),
  ],
  'notnil_text': [
    'Practices hold the company through a quiet stretch because the certificate, the professional liability cover and the project files are all inside it, and a lapse costs more to repair than a pause costs to carry.',
    'Nothing invoiced and nothing collected leaves the year at $300.00 plus HST per tax year. Where years have accumulated, the oldest is drawn first so work carried at cost in one year opens the next at that figure.',
  ],
  'sched_h': (
    'Schedules an Architecture Corporation Files'
  ),
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Mandatory',
      'Fees billed and unpaid, work carried at cost, workstations and the plotter, the shares and the principals\' accounts.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Mandatory',
      'Fees at nil, with any milestone billed or old fee collected shown in the year it fell.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Mandatory',
      'Who drew the figures up, and on what basis.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Mandatory',
      'Anyone with a tenth of a class or more, often two or three principals.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'On the first return',
      'Goes in with the first T2 and never again.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'While the studio kit is owned',
      'Workstations, a plotter, model-making and survey equipment and leasehold improvements, claimed until they go.',
    ),
  ],
  'sched_note': (
    'Source: Canada Revenue Agency material on the schedules a T2 carries, read against a practice that invoiced nothing during the year. Reviewed 1 December 2026.'
  ),
  'sched_boxes': [
    (
      'Unbilled Work Is Not Revenue Yet',
      'Drawings completed on a stalled project are work in progress carried at cost. Revenue arises when the fee is billed or becomes receivable.',
    ),
    (
      'Drawings Stay the Corporation\'s Property',
      'The project records and the drawings belong to the corporation, and what becomes of them has to be reported in the year it happens.',
    ),
    (
      'Liability Cover Paid Makes a Loss Year',
      'Professional liability premiums paid in a year with no fees are an expense, so the year is a loss year rather than a nil one.',
    ),
  ],
  'chk_yes': [
    'No invoice went out to anyone',
    'Nothing was collected on an invoice from an earlier year',
    'No review, report or expert opinion was charged for',
    'No design was licensed and no project file was sold',
    'Nothing in the studio was sold or hired out',
  ],
  'chk_no': [
    'A progress or milestone fee was billed',
    'An old fee was collected, in whole or in part',
    'A small review, report or expert opinion was invoiced',
    'A design was licensed or a project file was sold',
    'Workstations, a plotter or the fit-out changed hands',
  ],
  'chk_both': [
    'A year without a single invoice still ends and still needs a return',
    'Work carried at cost is reported at each year end until it is billed',
    'A separate T183CORP is signed for every year that goes in',
    'The practice certificate and the liability cover renew on their own dates',
    'No clearance certificate is issued while a year is outstanding',
  ],
  'why_h': (
    'Why Practices Use This for an Unbilled Year'
  ),
  'why': [
    (
      'For the Year the Approvals Never Came',
      'A rezoning that took eighteen months, a client who stopped answering, a principal who took employment for a year. The practice still reached a year end in each case.',
    ),
    (
      'Drawings Done Are Not Fees Earned',
      'Finishing a set of drawings nobody has been invoiced for does not create revenue, and that distinction is what makes a working year still a nil one.',
    ),
    (
      'One Figure for an Unbilled Year',
      'Nothing invoiced and nothing collected is $300.00 plus HST per tax year, whatever sits unbilled on the books.',
    ),
    (
      'An Invoice Changes the Service',
      'A milestone billed or an old fee collected makes the year a full return, drawn at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
  ],
  'strip': [
    (
      'Projects Stall, Years Do Not',
      'The year end arrives on its own date.',
    ),
    (
      'Oldest Year Leads',
      'Work at cost carries forward in order.',
    ),
    (
      'Signed From Anywhere',
      'No printing and no courier.',
    ),
  ],
  'svc_h': (
    'What an Architecture Corporation Usually Needs Alongside'
  ),
  'proc_h': (
    'Filing a Year With Nothing Invoiced'
  ),
  'proc_lede': (
    'Four steps. The invoice book and the bank set the price.'
  ),
  'proc_note': (
    'A milestone invoice, or an old fee paid late, breaks a quiet year:'
  ),
  'steps': [
    (
      'Read the Invoice Book',
      'Every invoice and every deposit is checked. A milestone billed, or an old fee finally paid, is revenue of the year it happened and settles the question.',
    ),
    (
      'Carry the Unbilled Work at Cost',
      'Drawings finished on a stalled project sit on the balance sheet at cost. They stay there, earning nothing, until a fee actually goes out.',
    ),
    (
      'Put the Return Together',
      'Balance sheet and income statement schedules with the notes checklist and the list of shareholders, Schedule 8 while the studio kit is owned, and Schedule 24 on an opening return.',
    ),
    (
      'Authorise Each Year and Transmit',
      'A T183CORP per year, signed online. A registered EFILE electronic filer sends them and the CRA confirmation lands inside 3 business days.',
    ),
  ],
  'price_h': (
    'The Fee for an Unbilled Year'
  ),
  'price_eyebrow': (
    'Per Year, One Figure'
  ),
  'price_text': (
    'An unbilled year is $300.00 plus HST per tax year; a year with an invoice in it is a full return at $350.00 plus HST per year at gondaliyacpa.ca. For the first of those, the invoice book and the bank go to a CPA, who rules on the nil question before anything is drafted. The T2 then goes out carrying whichever GIFI schedules it needs, the notes checklist and the list of shareholders, Schedule 8 while the studio kit is owned, and Schedule 24 where the practice has never filed. You sign the T183CORP securely online. Only a registered EFILE electronic filer transmits it. A bounced first attempt costs nothing to correct and resend, and the CRA\'s confirmation is emailed within 3 business days.'
  ),
  'geo_h': (
    'Architecture Corporations Filed in Every Province'
  ),
  'cta_h': (
    'File the Years Nothing Was Invoiced'
  ),
  'faq': [
    (
      'We sent out no invoices at all last year. Does that still mean a T2?',
      'It does. What creates the obligation is the practice being on the register, not the work it managed to bill.',
    ),
    (
      'We finished drawings but never invoiced them. Is the year nil?',
      'It can be. Unbilled work sits at cost on the balance sheet, so completing drawings creates no revenue on its own.',
    ),
    (
      'A stalled project restarted and we billed a milestone. Which year?',
      'The year the invoice went out. That year is reported as a full return.',
    ),
    (
      'A client finally paid an invoice from two years ago. Nil or not?',
      'Not nil. The money came in during that year, so that is the year it is reported in.',
    ),
    (
      'Nothing billed and nothing collected. What does the year cost?',
      'An unbilled year of exactly that description is $300.00 plus HST per tax year, no matter how much unbilled work sits behind it.',
    ),
    (
      'We paid our liability insurance and nothing else. Is that nil?',
      'No. Premiums are money leaving, which puts a loss in the year, and a loss year needs the fuller return.',
    ),
    (
      'Do the drawings belong to the company or to us personally?',
      'To the company, where the company did the work. What becomes of them is reported in the year it happens.',
    ),
    (
      'We licensed a house design to a builder. Does that report?',
      'It does. The licence fee is revenue of the year it was earned.',
    ),
    (
      'Four years went unfiled while the practice was dormant. Where do we begin?',
      'Start with the earliest and work up. Each unbilled year in the run is $300.00 plus HST per tax year.',
    ),
    (
      'What has to happen before we can wind the practice up?',
      'The certificate is dealt with, unbilled work and project files are settled, outstanding years are filed, and clearance comes last.',
    ),
  ],
 },

 'bookkeeping-corporations': {
  'name': (
    'Bookkeeping Corporations'
  ),
  'short': (
    'bookkeeping corporation'
  ),
  'plural': (
    'bookkeeping corporations'
  ),
  'kw': (
    'bookkeeping corporation nil t2'
  ),
  'title': (
    'Bookkeeping Nil T2 | Years After the Last Client'
  ),
  'desc': (
    'A bookkeeping company can lose its last client and stay registered for years. Why holding client files earns nothing but a retainer does, and the fee per year.'
  ),
  'h1': (
    'Nil T2 Filing for Bookkeeping Corporations'
  ),
  'lede': (
    'The software renews whether or not a client remains. Where no fee was earned, no retainer drawn down and nothing collected, the year\'s return is $300.00 plus HST per tax year.'
  ),
  'intro_h': (
    'Nil T2 Filing for a Bookkeeping Company With No Clients'
  ),
  'intro': [
    'A bookkeeping corporation can lose its last client and stay registered for years: a bookkeeper taking an employed role, a practice held while a buyer is found, a company kept because the client files and the software licences are inside it. Every one of those years ends and brings a T2 with it.',
    'Holding client records is not income, which surprises people who assume the files themselves are worth something to the Agency. A retainer is different. Money a client left on account becomes revenue in the year it is drawn down against work or treated as forfeited, so a year with no new clients can still have revenue in it. A year with nothing earned, nothing drawn down and nothing collected is $300.00 plus HST per tax year.',
  ],
  'notnil_h': (
    'Where an Unfiled Year Leaves a Bookkeeping Corporation'
  ),
  'notnil_boxes': [
    (
      'No Clients Does Not Mean No Year',
      'A year with no engagements reaches its year end on the usual date, and the corporate return for it is due six months later.',
    ),
    (
      'A Retainer Drawn Down Is Revenue',
      'Money held on account becomes earned when it is applied to work or treated as forfeited, in the year that happens.',
    ),
    (
      'Software Renewals Create a Loss Year',
      'Subscriptions paid through a year with no fees are expenses, which makes the year a loss year rather than a nil one.',
    ),
    (
      'Client Records Stay the Corporation\'s Responsibility',
      'Files held for former clients remain in the company\'s care, which keeps the corporation in use after the work stops.',
    ),
  ],
  'notnil_text': [
    'Bookkeepers hold the company because the client files, the software licences and sometimes a membership sit inside it, and letting it go means dealing with the records first. That is the right instinct, and it carries a return each year.',
    'Nothing earned, nothing drawn down and nothing collected puts the year at $300.00 plus HST per tax year. Stacked years go in oldest first, so retainers held at one year end become the opening figure of the next.',
  ],
  'sched_h': (
    'Schedules a Bookkeeping Corporation Files'
  ),
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Filed',
      'Retainers still held on account, fees billed and unpaid, computers and office equipment, the shares and the owner\'s account.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Filed',
      'Fees at nil, with any retainer applied or old fee collected shown in the year it was taken.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Filed',
      'Who assembled the figures, and the basis used.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Filed',
      'Holders of 10 per cent or more, which in a one-person company is one line.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'Once only',
      'Filed once, with the first T2.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'If the equipment is owned',
      'Computers, monitors, a scanner and office furniture, claimed while the company holds them.',
    ),
  ],
  'sched_note': (
    'Source: the schedules the Canada Revenue Agency expects a T2 to carry, applied to a bookkeeping company with no engagements in the year. Reviewed 1 December 2026.'
  ),
  'sched_boxes': [
    (
      'Holding Client Files Is Not Income',
      'Records kept for former clients create an obligation of care, not revenue, so holding them leaves a nil year intact.',
    ),
    (
      'A Forfeited Retainer Is Revenue',
      'A retainer a client never came back for becomes income in the year the corporation treats it as its own.',
    ),
    (
      'A Referral Fee Counts as Revenue',
      'A payment for passing clients on to another bookkeeper is revenue of the year it was received, however small.',
    ),
  ],
  'chk_yes': [
    'No work was done for anybody',
    'No retainer was applied to work or kept',
    'Nothing came in on an old invoice',
    'No fee was taken for passing a client on',
    'No computer or office equipment was sold',
  ],
  'chk_no': [
    'Work was done for a client, paid or unpaid',
    'A retainer was applied to work or treated as forfeited',
    'An invoice from an earlier year was paid',
    'A referral fee came in for passing a client on',
    'Computers or office equipment were sold',
  ],
  'chk_both': [
    'A year with no engagements still ends and still carries a return',
    'Retainers held on account are reported until applied or refunded',
    'Every year sent carries a T183CORP signed beforehand',
    'Client records stay the company\'s responsibility while it holds them',
    'A clearance certificate comes before dissolution',
  ],
  'why_h': (
    'Why Bookkeepers Use This Between Clients'
  ),
  'why': [
    (
      'For the Year After the Last Client Left',
      'A bookkeeper who took a salaried role, a practice held while a buyer is found, a company kept because the files and licences live in it.',
    ),
    (
      'Holding Files Is Not Earning',
      'Records kept for former clients create a duty of care and nothing else. The year stays nil until money is actually applied or taken.',
    ),
    (
      'One Figure for a Year With No Fees',
      'Nothing earned, nothing applied and nothing collected is $300.00 plus HST per tax year.',
    ),
    (
      'An Applied Retainer Goes Elsewhere',
      'Once a retainer is earned or kept, the year is a revenue year, drawn at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
  ],
  'strip': [
    (
      'No Clients, Year Still Closes',
      'The registry decides the year, not the workload.',
    ),
    (
      'Oldest Year Leads',
      'Retainers held carry forward in order.',
    ),
    (
      'All Online',
      'Nothing printed and nothing posted.',
    ),
  ],
  'svc_h': (
    'What a Bookkeeping Corporation Commonly Needs Alongside'
  ),
  'proc_h': (
    'Filing a Year With No Engagements'
  ),
  'proc_lede': (
    'Four steps. The client ledger decides whether the year was nil.'
  ),
  'proc_note': (
    'A retainer applied, or kept, is what breaks a quiet year:'
  ),
  'steps': [
    (
      'Work Through the Client Ledger',
      'Retainers on the books at the start of the year are traced to work done, a refund, or money the company decided to keep. The last two are what matter.',
    ),
    (
      'Account for the Subscriptions',
      'Software and licence payments in a year with no fees are expenses, which makes the year a loss year rather than a nil one, and that changes the return.',
    ),
    (
      'Prepare the Return',
      'The two GIFI schedules with Schedule 141 together with Schedule 50, Schedule 8 where the equipment is owned, and Schedule 24 on a first return.',
    ),
    (
      'Sign Each Year, Then Send',
      'A T183CORP for each year, signed online, then a registered EFILE electronic filer transmits. The CRA confirmation arrives inside 3 business days.',
    ),
  ],
  'price_h': (
    'The Fee for a Year With No Engagements'
  ),
  'price_eyebrow': (
    'Flat, Each Year'
  ),
  'price_text': (
    '$300.00 plus HST per tax year, for a year with no engagements in it. A CPA reads the client ledger and the bank and settles whether a retainer was applied or kept. Then the T2, the GIFI schedules where required, Schedule 141 together with Schedule 50, Schedule 8 where the equipment is owned, and Schedule 24 on a first filing. The T183CORP is signed online. The transmission itself is made by a registered EFILE electronic filer. Should the Agency reject it, the resend costs nothing, and the CRA confirmation is emailed inside 3 business days. A fee earned or a retainer applied makes it a full return at $350.00 plus HST per year at gondaliyacpa.ca.'
  ),
  'geo_h': (
    'Bookkeeping Corporations Filed Across Canada'
  ),
  'cta_h': (
    'File the Years With No Clients on the Books'
  ),
  'faq': [
    (
      'Our last client left two years ago. Does the company still file?',
      'Yes, for each year it remains registered. Losing the clients ended the work and nothing else.',
    ),
    (
      'We still hold records for former clients. Is that income?',
      'No. Holding files is a duty of care rather than earnings, so it leaves a nil year intact.',
    ),
    (
      'A client\'s retainer was sitting on account and we kept it. Nil?',
      'Not nil. Once the company treats that money as its own it is income of that year.',
    ),
    (
      'Nothing earned, nothing applied, nothing collected. What is the fee?',
      'Each of those years is billed at $300.00 plus HST per tax year.',
    ),
    (
      'We pay for accounting software every month. Does that change the year?',
      'Yes, it does. Licence payments are money out, which leaves a loss in the year rather than a nil position.',
    ),
    (
      'We were paid for handing clients over. Which year?',
      'The year the payment arrived. A fee for a referral is still a fee.',
    ),
    (
      'We sold the computers when we stopped. Does that report?',
      'It does. The computers were the company\'s, so selling them is a disposal reported in that year, set against whatever cost had not been claimed on them yet.',
    ),
    (
      'Does holding a professional membership affect whether the year is nil?',
      'The membership does not, but a membership fee paid out is an expense and makes the year a loss year.',
    ),
    (
      'Three years are unfiled since the practice went quiet. Where do we start?',
      'Work up from the earliest unfiled year. Any year with no fees in it is $300.00 plus HST per tax year.',
    ),
    (
      'What has to be done before the company can be dissolved?',
      'Client records are dealt with properly, retainers are refunded or taken to income, outstanding years are filed, and clearance is last.',
    ),
  ],
 },

 'film-production-corporations': {
  'name': (
    'Film Production Corporations'
  ),
  'short': (
    'film production corporation'
  ),
  'plural': (
    'film production corporations'
  ),
  'kw': (
    'film production corporation nil t2'
  ),
  'title': (
    'Film Production Nil T2 | The Years After a Wrap'
  ),
  'desc': (
    'A single-picture company outlives the shoot by years while credits are audited. Why a refunded credit ends a nil year, and the fee for a year after the wrap.'
  ),
  'h1': (
    'Nil T2 Filing for Film Production Corporations'
  ),
  'lede': (
    'A single-picture company outlives the shoot by years. Where no credit was refunded and no revenue arrived, the return for that year is $300.00 plus HST per tax year.'
  ),
  'intro_h': (
    'Nil T2 Filing for a Production Company After the Wrap'
  ),
  'intro': [
    'Productions are usually run through a corporation of their own, and that corporation does not disappear when the unit wraps. It holds the picture, the chain of title and whatever is still owed to it, often for several years while credits are audited and distribution is negotiated. Each of those years ends and carries a corporate return.',
    'The thing that most often ends a quiet year in this family is a tax credit. A federal or provincial production credit refunded to the corporation is money received in that year, so a year in which nothing was shot and nothing was sold can still be a revenue year. Where no credit was refunded, no distribution money arrived and nothing was sold, the year is $300.00 plus HST per tax year.',
  ],
  'notnil_h': (
    'What an Unfiled Year Costs a Film Production Corporation'
  ),
  'notnil_boxes': [
    (
      'The Company Outlives the Shoot',
      'A production corporation reaches a year end for every year it stays registered, long after the last day of principal photography.',
    ),
    (
      'A Credit Refund Is Money Received',
      'A federal or provincial production credit paid to the corporation is revenue of the year it arrived, whatever year the spending was in.',
    ),
    (
      'Credit Audits Take Years',
      'Certification and audit of a production credit run well past the wrap, and the corporation has to stay filed while they do.',
    ),
    (
      'The Picture Is an Asset on the Books',
      'The completed production and the rights in it are property of the corporation and have to be carried and reported.',
    ),
  ],
  'notnil_text': [
    'A production company cannot be closed when the unit leaves. The chain of title, the guild and union obligations and the credit claims are all inside it, and the picture can only be delivered from there. Holding it is not optional.',
    'No credit refunded, no distribution money and nothing sold leaves the year at $300.00 plus HST per tax year. Where years have accumulated the oldest is drawn first, so the cost of the picture carries forward correctly.',
  ],
  'sched_h': (
    'Schedules a Film Production Corporation Files'
  ),
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Included',
      'The picture and the rights in it, credits claimed and not yet paid, deferments owed to cast and crew, the shares and the producers\' accounts.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Included',
      'Revenue at nil, with any credit refund or distribution receipt shown in the year it was paid.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Included',
      'Who compiled the figures, and on what footing.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Included',
      'Anyone holding a tenth or above, on a single-picture company usually the producers and an investor.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First T2',
      'Filed once, with the company\'s first T2.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'If the company owns kit',
      'Camera, lighting and sound equipment owned outright, claimed for as long as it is held.',
    ),
  ],
  'sched_note': (
    'Source: Canada Revenue Agency material on the schedules a T2 carries, read against a production company with no shooting and no receipts in the year. Reviewed 1 December 2026.'
  ),
  'sched_boxes': [
    (
      'A Refunded Credit Ends the Nil Year',
      'A production credit refunded to the corporation is a receipt of that year, so the year is reported as an ordinary corporate return.',
    ),
    (
      'Deferments Owed Are Not Expenses Yet',
      'Amounts deferred to cast and crew sit on the balance sheet as obligations until they are paid or released.',
    ),
    (
      'A Distribution Advance Is Revenue',
      'An advance or a committed minimum received against future exploitation is money in, in the year it was received.',
    ),
  ],
  'chk_yes': [
    'Nothing was shot, finished or delivered',
    'No production credit was refunded to the company',
    'No distributor, broadcaster or platform paid anything',
    'No rights, footage or script changed hands',
    'No camera, lighting or sound package was sold',
  ],
  'chk_no': [
    'Any shooting, post or delivery work took place',
    'A federal or provincial credit was refunded',
    'A distributor, broadcaster or platform paid anything',
    'Rights, footage or a script were sold or licensed',
    'Camera, lighting or sound equipment was sold',
  ],
  'chk_both': [
    'A year after the wrap still ends and still carries a return',
    'The picture and the rights in it are reported at every year end',
    'One signature per year, on the T183CORP, before anything moves',
    'Guild, union and chain of title obligations run on their own terms',
    'Dissolution waits on a clearance certificate',
  ],
  'why_h': (
    'Why Producers Use This After a Wrap'
  ),
  'why': [
    (
      'For the Years Between Wrap and Delivery',
      'A credit audit that ran eighteen months, a picture waiting on a distributor, a company holding a title nobody has licensed yet.',
    ),
    (
      'A Claim Outstanding Is Not a Receipt',
      'A credit claimed and still being audited is owed to the company rather than received by it, which is what lets a post-wrap year still be nil.',
    ),
    (
      'One Figure for a Year With No Receipts',
      'No credit paid, no distribution money and nothing sold is $300.00 plus HST per tax year.',
    ),
    (
      'A Refund Sends the Year Elsewhere',
      'Once a credit is paid or an advance lands, the year is a receipt year, drawn at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
  ],
  'strip': [
    (
      'Wrapped, Not Finished',
      'The unit leaves; the year ends arrive anyway.',
    ),
    (
      'Oldest Year First',
      'The cost of the picture carries forward in order.',
    ),
    (
      'Authorised Online',
      'No printing and nothing in the post.',
    ),
  ],
  'svc_h': (
    'What a Film Production Corporation Usually Needs Alongside'
  ),
  'proc_h': (
    'Filing a Year With Nothing Received'
  ),
  'proc_lede': (
    'Four steps. The credit claims are read against the bank first.'
  ),
  'proc_note': (
    'A credit actually refunded is what breaks a quiet year:'
  ),
  'steps': [
    (
      'Set the Claims Against the Bank',
      'Each credit claim is traced to a refund or to nothing. A refund received is a receipt of that year; a claim still in audit is not.',
    ),
    (
      'Carry the Picture and the Deferments',
      'The production and the rights in it stay on the balance sheet, and money deferred to cast and crew remains owed until it is paid or released.',
    ),
    (
      'Assemble the Return',
      'Balance sheet and income statement schedules, the notes checklist, then the shareholder schedule, Schedule 8 where the company owns kit, and Schedule 24 on an opening return.',
    ),
    (
      'Sign Per Year and Transmit',
      'A T183CORP for each year, signed online, then a registered EFILE electronic filer sends them. Confirmation from the CRA follows inside 3 business days.',
    ),
  ],
  'price_h': (
    'The Fee for a Year After the Wrap'
  ),
  'price_eyebrow': (
    'One Figure Per Year'
  ),
  'price_text': (
    'A claim still in audit is not a receipt, and a year with none is $300.00 plus HST per tax year. A CPA sets the credit claims against the bank and rules on whether the year was empty. The T2 follows, with the GIFI schedules it requires, the notes checklist, then the shareholder schedule, Schedule 8 where the company owns kit, and Schedule 24 if this is a first filing. The T183CORP is signed online. Filing is done by a registered EFILE electronic filer. Where the Agency refuses the first attempt, the correction and the resend are free, and the CRA confirmation comes by email inside 3 business days. A refunded credit or an advance makes the year a full return at $350.00 plus HST per year at gondaliyacpa.ca.'
  ),
  'geo_h': (
    'Film Production Corporations Filed in Every Province'
  ),
  'cta_h': (
    'File the Years Since the Unit Left'
  ),
  'faq': [
    (
      'We wrapped three years ago. Does the production company still file?',
      'Yes, for each year it stays registered. Wrapping ended the shoot and nothing else.',
    ),
    (
      'A provincial credit was refunded to us last year. Is that year nil?',
      'No. The refund is a receipt of that year, so the return for it is a full one.',
    ),
    (
      'Our credit claim is still being audited. Does that make the year nil?',
      'It can. A claim in audit is owed to the company rather than received, and a year in which nothing was paid can still be nil.',
    ),
    (
      'Nothing shot, nothing refunded, nothing received. What is the charge?',
      'That is an ordinary post-wrap year, and it comes to $300.00 plus HST per tax year however long the credit audit has been dragging on.',
    ),
    (
      'A distributor paid an advance against future sales. Which year?',
      'The year the advance arrived. Money in belongs to its own year whatever it is an advance against.',
    ),
    (
      'Deferments are still owed to the cast. Does that end the nil year?',
      'Not on its own. Money deferred and unpaid is an obligation on the balance sheet, not an expense or a receipt.',
    ),
    (
      'We sold the camera package after the shoot. Does that report?',
      'Yes. The package belonged to the company, and the sale falls in the year it went, netted off against the undepreciated cost of the kit.',
    ),
    (
      'Residuals arrived for a picture finished years ago. Nil or not?',
      'Not nil. Residuals are income of the year they were received, however old the picture.',
    ),
    (
      'Four years went unfiled while distribution was negotiated. Where do we begin?',
      'Earliest year first, so the cost of the picture and the credit position carry properly. Each quiet year is $300.00 plus HST per tax year.',
    ),
    (
      'What has to happen before the production company can be closed?',
      'Credits are settled, deferments and residual obligations are dealt with, outstanding years are filed, and clearance is the last step.',
    ),
  ],
 },

 'esports-corporations': {
  'name': (
    'Esports Corporations'
  ),
  'short': (
    'esports corporation'
  ),
  'plural': (
    'esports corporations'
  ),
  'kw': (
    'esports corporation nil t2'
  ),
  'title': (
    'Esports Nil T2 | Years After the Roster Broke Up'
  ),
  'desc': (
    'A roster disbands while sponsor terms and channel balances run on. Why a platform payout ends a nil year but an unpaid balance does not, and the fee per year.'
  ),
  'h1': (
    'Nil T2 Filing for Esports Corporations'
  ),
  'lede': (
    'Rosters disband while sponsor terms and channel balances run on. Where no prize, payout or sponsor instalment arrived, the year is $300.00 plus HST per tax year.'
  ),
  'intro_h': (
    'Nil T2 Filing for an Esports Company With No Competition'
  ),
  'intro': [
    'Competitive gaming corporations go quiet quickly. A roster disbands, a team stops entering events, and what is left is a corporation holding a brand, a channel and perhaps a sponsorship term that has not run out. The corporation reaches a year end in each of those years and the T2 behind it is due.',
    'What catches people here is the payout threshold. Earnings can sit in a platform or marketplace balance for months and reach the corporation only when a threshold is crossed, and it is the payout, not the view count, that is revenue of a year. Prize money works the same way. A year with no prize, no payout and no sponsor instalment is $300.00 plus HST per tax year.',
  ],
  'notnil_h': (
    'Where an Unfiled Year Leaves an Esports Corporation'
  ),
  'notnil_boxes': [
    (
      'A Disbanded Roster Still Has a Year End',
      'The corporation meets its fiscal year end whether or not a match was played, and the return is due six months after.',
    ),
    (
      'A Platform Payout Is Revenue',
      'Money released from a streaming or marketplace balance is revenue of the year it was paid out to the corporation.',
    ),
    (
      'Sponsor Terms Outlast Rosters',
      'A sponsorship agreement can keep paying instalments after the team stops competing, and each instalment is revenue.',
    ),
    (
      'Gear and the Brand Stay on the Books',
      'Workstations, peripherals and the team brand are property of the corporation and have to be carried and reported.',
    ),
  ],
  'notnil_text': [
    'Organisations keep the company because the brand, the channels, the sponsor contracts and sometimes a league slot all sit in it, and rebuilding any of that is harder than carrying it through a quiet year.',
    'No prize, no payout and no sponsor instalment leaves the year at $300.00 plus HST per tax year. Stacked years are drawn oldest first, so a balance sitting unpaid at one year end opens the next.',
  ],
  'sched_h': (
    'Schedules an Esports Corporation Files'
  ),
  'sched_rows': [
    (
      'Schedule 100',
      'Balance sheet information',
      'Yes',
      'Balances sitting in platform and marketplace accounts, prize money awarded and unpaid, workstations and peripherals, the shares and the founders\' accounts.',
    ),
    (
      'Schedule 125',
      'Income statement information',
      'Yes',
      'Revenue at nil, with any prize, payout or sponsor instalment shown in the year it was received.',
    ),
    (
      'Schedule 141',
      'Notes checklist',
      'Yes',
      'Who compiled the figures, and the basis used.',
    ),
    (
      'Schedule 50',
      'Shareholder information',
      'Yes',
      'Whoever holds 10 per cent or more, often two or three founders.',
    ),
    (
      'Schedule 24',
      'First-time filer information',
      'First return',
      'Goes in with the first T2 and not again.',
    ),
    (
      'Schedule 8',
      'Capital cost allowance',
      'If the gear is owned',
      'Workstations, monitors, peripherals, cameras and streaming equipment, claimed while they are held.',
    ),
  ],
  'sched_note': (
    'Source: the schedules the Canada Revenue Agency expects with a T2, applied to an esports company that entered no events in the year. Reviewed 1 December 2026.'
  ),
  'sched_boxes': [
    (
      'A Balance Held Is Not Yet Received',
      'Money sitting under a platform payout threshold is an amount owed to the corporation on Schedule 100 rather than revenue of that year.',
    ),
    (
      'Prize Money Is Revenue of Its Year',
      'A prize paid to the corporation is income in the year it was received, whatever year the tournament was played in.',
    ),
    (
      'Entry Fees Paid Make a Loss Year',
      'League or tournament entry fees paid in a year with no winnings are expenses, so the year is a loss year rather than a nil one.',
    ),
  ],
  'chk_yes': [
    'No event was entered and no match was played for money',
    'No prize reached the company',
    'No platform or marketplace released a payout',
    'No sponsor, licensing or appearance money arrived',
    'No gear, brand rights or channel was sold',
  ],
  'chk_no': [
    'Prize money was received from any event',
    'A platform released a payout to the corporation',
    'A sponsor paid an instalment or a bonus',
    'Merchandise, skins or digital goods were sold',
    'Workstations, peripherals or a channel changed hands',
  ],
  'chk_both': [
    'A year with no events still ends and still carries a return',
    'Money held under a payout threshold is reported at each year end',
    'No year is sent without its own T183CORP signed first',
    'Sponsor agreements and league slots run to their own terms',
    'Dissolution needs a clearance certificate, and that needs the returns',
  ],
  'why_h': (
    'Why Organisations Use This for a Year Off'
  ),
  'why': [
    (
      'For the Year After the Roster Broke Up',
      'Players gone, the brand and the channels still owned, and somebody still has to decide whether the organisation comes back. That year still ends.',
    ),
    (
      'A Balance Held Is Not a Payout',
      'Earnings sitting under a platform threshold are owed to the company rather than received by it, and that is what can keep a quiet year nil.',
    ),
    (
      'One Figure for a Year Off',
      'No prize, no payout and no sponsor money is $300.00 plus HST per tax year.',
    ),
    (
      'A Release Changes the Service',
      'Once a payout or a prize lands, the year is a revenue year, drawn at gondaliyacpa.ca at $350.00 plus HST per year.',
    ),
  ],
  'strip': [
    (
      'Roster Gone, Year Ends',
      'The registry, not the match calendar, sets the year.',
    ),
    (
      'Oldest Year Leads',
      'An unpaid balance carries forward in order.',
    ),
    (
      'Signed in a Browser',
      'Nothing printed and nowhere to be.',
    ),
  ],
  'svc_h': (
    'What an Esports Corporation Commonly Needs Alongside'
  ),
  'proc_h': (
    'Filing a Year With No Events Entered'
  ),
  'proc_lede': (
    'Four steps. Platform payouts are traced before anything is priced.'
  ),
  'proc_note': (
    'A payout actually released is what breaks a quiet year:'
  ),
  'steps': [
    (
      'Trace Every Platform Account',
      'Each streaming and marketplace account is read for a release. A payout reaching the company is income of the year it was paid, and a balance held is not.',
    ),
    (
      'Place the Balances and the Gear',
      'Money under a threshold is reported as owed to the company. Workstations, peripherals and streaming kit stay on the books until they are sold.',
    ),
    (
      'Prepare the Return',
      'The two GIFI schedules with Schedule 141 and the shareholder list, Schedule 8 where the gear is owned, and Schedule 24 on a first return.',
    ),
    (
      'Authorise and Send, Year by Year',
      'One T183CORP a year, signed online. A registered EFILE electronic filer transmits and the CRA confirmation arrives inside 3 business days.',
    ),
  ],
  'price_h': (
    'The Fee for a Year With No Winnings'
  ),
  'price_eyebrow': (
    'Flat Per Year'
  ),
  'price_text': (
    'Two states, two prices. A year with no prize and no released payout is $300.00 plus HST per tax year; a year with either is a full return at $350.00 plus HST per year at gondaliyacpa.ca. For the quiet one, a CPA works through the platform accounts and the bank and decides whether the year was genuinely empty. The T2 is then built with the GIFI schedules that apply, Schedule 141 and the shareholder list, Schedule 8 where the gear is owned, and Schedule 24 if this is a debut filing. The T183CORP is signed in a browser. A registered EFILE electronic filer does the transmitting. A refusal on the first attempt is fixed and resent without charge, and the CRA confirmation lands by email inside 3 business days.'
  ),
  'geo_h': (
    'Esports Corporations Filed Across Canada'
  ),
  'cta_h': (
    'File the Years With No Events Played'
  ),
  'faq': [
    (
      'Our players all left last season. Does the company still have to file?',
      'Yes, because the company itself carried on existing. A year end arrives for it whether or not anyone competed.',
    ),
    (
      'Our channel balance is below the payout threshold. Is the year nil?',
      'It can be. Money held under a threshold is owed to the company, and income arises when it is actually released.',
    ),
    (
      'A platform released a payout in December. Does that end the nil year?',
      'It does. The payout is income of the year it reached the company.',
    ),
    (
      'Prize money from a tournament arrived a year later. Which year?',
      'The year it was received. When the event was played does not decide it.',
    ),
    (
      'No prize, no payout, no sponsor money. What does the year cost?',
      'Such a year costs $300.00 plus HST per tax year.',
    ),
    (
      'A sponsor is still paying instalments. Nil or not?',
      'Not nil. Each instalment received is income of its year whether or not anyone competed.',
    ),
    (
      'We paid league entry fees and won nothing. Is that nil?',
      'No. Entry fees are money spent, so the year carries a loss and needs the fuller return instead.',
    ),
    (
      'We sold the team brand and the channels. Does that report?',
      'It does, in the year of the sale, as a disposal in a full return for that year.',
    ),
    (
      'Three years are unfiled since the organisation went quiet. Where do we start?',
      'Earliest year first, then upwards. Every year with no winnings in it is $300.00 plus HST per tax year.',
    ),
    (
      'What has to happen before the esports company can be closed?',
      'Platform balances are withdrawn or written off, sponsor terms are dealt with, outstanding years are filed, and clearance is last.',
    ),
  ],
 },
}

# Batch 13's five live in their own module, as Family 6's batches do, so that a
# 557 KB dict literal does not have to be reopened to review five pages. The
# update runs before the length assertions below, so the new entries are held
# to them too.
from batch13_copy import BATCH13   # noqa: E402
VERTICALS.update(BATCH13)

# Batch 14: the five Appendix A industries the site footer already lists.
# Same arrangement as batch 13 -- a separate module per batch, merged before
# the assertions below so the new entries are held to them too.
from batch14_copy import BATCH14   # noqa: E402
VERTICALS.update(BATCH14)

from batch15_copy import BATCH15   # noqa: E402
VERTICALS.update(BATCH15)

from batch16_copy import BATCH16   # noqa: E402
VERTICALS.update(BATCH16)

from batch17_copy import BATCH17   # noqa: E402
VERTICALS.update(BATCH17)

from batch18_copy import BATCH18   # noqa: E402
VERTICALS.update(BATCH18)

from batch19_copy import BATCH19   # noqa: E402
VERTICALS.update(BATCH19)

from batch20_copy import BATCH20   # noqa: E402
VERTICALS.update(BATCH20)

from batch21_copy import BATCH21   # noqa: E402
VERTICALS.update(BATCH21)

# ---- Rank Math title: one pattern for the whole family --------------------
# Until 2026-12-07 each entry carried its own hand-written SEO title with a
# hook after a pipe ("Cannabis Nil T2 | Licence Held, Nothing Sold"). Every
# other name the page gives itself already read "Nil T2 Filing for <name>":
# the WordPress post title, the H1, the slug, the Service schema name and the
# page's own breadcrumb. The title tag was the only one out of step, and it was
# off-plan too, since that string is exactly the plan's F1 H1 exemplar.
#
# The plan's F1 title-tag exemplar is "Nil T2 for Numbered Holding
# Corporations | $300.00 Incl HST". That cannot be used as written: Rule 9
# requires the full "$300.00 plus HST per tax year", and the shortest industry
# name plus that phrase is already past the 60-character cap. So the price
# stays out of the title, and the hook moves to the meta description, which
# has room for it and already carries it. Title answers the query; description
# earns the click.
#
# Derived from 'name' rather than retyped per entry, so it cannot drift from
# the post title and the schema, which are built from the same field.
for _slug, _v in VERTICALS.items():
    _v['title_hook'] = _v['title']          # kept: the old hand-written title
    _v['title'] = 'Nil T2 Filing for %s' % _v['name']

assert len({_v['title'] for _v in VERTICALS.values()}) == len(VERTICALS), \
    'two verticals would share one SEO title'

# ---- Rank Math title and description lengths ------------------------------
# 'desc' goes straight to rank_math_description, and is also the Service schema
# description and the post excerpt. build_f2.py has asserted 70 to 160 on a
# description since Family 2 began; this family had none, and the franchise page
# went live at 167 characters, where Rank Math truncates the snippet. Asserted on
# import, so any F1 build fails on a breach rather than a later gate_rank_math.py
# run finding it after publication.
#
# 'title' is NOT what ships as rank_math_title. It did once, and this comment
# said so until batch 19, which is how batch 19 came to be published with five
# SEO titles in the short '<Name> Nil T2' form while all 79 siblings read
# 'Nil T2 Filing for <Name>'. The whole family was switched to that pattern in
# the sweep logged in decisions.md; every F1 page since has shipped it, batch 18
# included, whatever its entry's 'title' says. So the entry's 'title' now serves
# only as the uniqueness key below, and the SEO title is derived from 'name' at
# publish time. The assertion on the derived form is the one that matters,
# because that string is what Rank Math truncates.
for _slug, _v in VERTICALS.items():
    # The title that actually ships. 18 characters of prefix, so name <= 42.
    _shipped = 'Nil T2 Filing for %s' % _v['name']
    assert len(_shipped) <= 60, (
        '%s: the SEO title that ships is %d characters, over 60: %r. '
        'Shorten name.' % (_slug, len(_shipped), _shipped))
    assert len(_v['title']) <= 60, (
        '%s: title is %d characters, over the 60 Rank Math shows'
        % (_slug, len(_v['title'])))
    assert 70 <= len(_v['desc']) <= 160, (
        '%s: desc is %d characters, outside 70 to 160'
        % (_slug, len(_v['desc'])))

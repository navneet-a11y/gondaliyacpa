# -*- coding: utf-8 -*-
"""Family 1 batch 21: five industry verticals, tokens 90 to 94 of 215.

CHOSEN AGAINST THE SIMILARITY CEILING, NOT AROUND IT.

Across the 89 live verticals the worst page pair sits at 0.5999 (esthetics
against tattoo studio) with ten more between 0.595 and 0.600, against a 0.60
ceiling. Batch 20's first build failed its own gate at 0.666 because three of
its five shared one spine. The cause both times is the same: pages whose
organising IDEA is the same read as the same page however different the
industry noun is. Esthetics and tattoo studio are both "one operator, by
appointment, room full of equipment". The gate measures the spine, not the
subject.

So these five were picked for five DIFFERENT spines, each one absent from the
89 live pages. The industry is the illustration; the spine is the page:

  vending-machine         the assets sit on premises the corporation does not
                          own, and the revenue question is whether any machine
                          took money
  property-management     money moving through the corporation is not the
                          corporation's money; only the fee is revenue
  software-licensing      receipts can arrive with nobody working, so dormant
                          operations and a nil year are different things
  driving-school          two registrations, the regulator's and the Canada
                          Revenue Agency's, and surrendering one does nothing
                          to the other
  scrap-metal             a full yard is inventory, not revenue, until
                          something is sold out of it

Deliberately NOT chosen: any further professional corporation (nine live
already), any further trade, food or personal-service token, and any further
holding, rental or investment token. Batch 20 already carried two rule 8
not-nil pages; stacking more of them is what produced its 0.666.

Each page carries its own six-field schedule requirement row and its own
two-paragraph fact pattern, as plan line 1209 requires, and the rows differ on
substance: what is on Schedule 100 is genuinely different for a route of
machines, a managed portfolio, a licence, a fleet of dual-control cars and a
yard of material.

Hard rules: CRA appears only as "registered EFILE electronic filer"; T183CORP
is never written T183; no penalty wording stands alone; the fee is $300.00
plus HST per tax year and the overflow $350.00 plus HST per year; a property
management corporation earning fees and a licensing corporation receiving
royalties are both stated NOT nil.
"""

FEE = '$300.00 plus HST per tax year'
OVERFLOW = '$350.00 plus HST per year'
REVIEWED = 'Reviewed 24 December 2026.'

BATCH21 = {}

BATCH21['vending-machine-corporations'] = {
 'name': 'Vending Machine Corporations',
 'plural': 'vending machine corporations',
 'short': 'vending machine corporation',
 'kw': 'vending machine corporation nil t2',
 'h1': 'Nil T2 Filing for Vending Machine Corporations',
 'title': 'Vending Machine Corporation Nil T2',
 'desc': ('A route can stop being serviced while every machine stays put. '
          'What decides whether a vending machine corporation had a nil year, '
          'and what the year costs.'),
 'lede': ('Machines left in place on somebody else&rsquo;s floor earn nothing '
          'once the route stops being serviced. Where no mechanism took money '
          'in the year, the year is $300.00 plus HST per tax year.'),
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing When the Machines Are Still Out There',
 'intro': [
   'A vending route winds down differently from a shop. Nothing closes, because '
   'there was never a premises to close. The machines stay bolted to the floor '
   'of a factory lobby, a hospital corridor or a school gym, in buildings the '
   'corporation has never owned and does not control. What stops is the '
   'servicing: nobody restocks them, nobody empties the coin mechanisms, and in '
   'time the site manager unplugs them or pushes them into a back hallway. The '
   'corporation still owns every one of them.',
   'The T2 asks a narrower question than what happened to the route. It asks '
   'whether money reached the corporation inside the tax year. A year in which '
   'no mechanism was emptied, no card reader settled, no site paid a commission '
   'and no machine was sold is a year with no revenue in it, however many units '
   'are still standing in other people&rsquo;s buildings. Where that is the '
   'case the year is $300.00 plus HST per tax year.'],
 'why_h': 'Why Machines Left in Place Do Not Make a Year Active',
 'why': [
   ('Owning a Machine Is Not Operating It',
    'A unit still standing in a lobby is an asset on the balance sheet. It '
    'becomes revenue only when somebody puts money into it and that money '
    'reaches the corporation.'),
   ('The Route Stops Before the Machines Move',
    'Servicing ends months or years before the units are collected, and the '
    'quiet years in between are the ones that go unfiled.'),
   ('A Card Reader Settles Without Anyone Attending',
    'Cashless readers keep settling to the bank account long after the last '
    'restock, and a year with a settlement in it is not a nil year.'),
   ('The Sites Are Not the Corporation&rsquo;s to Close',
    'A host building can unplug or remove a machine without telling the owner, '
    'which is why the asset list and the live route stop matching.')],
 'notnil_h': 'Where an Unfiled Year Leaves a Vending Machine Corporation',
 'notnil_text': [
   'The gap usually opens because there was no closing event to prompt anyone. '
   'A shop locks its door and somebody notices; a route simply stops being '
   'driven. The operator takes other work, the machines stay where they are, '
   'and because no premises was given up and no staff were let go, nothing in '
   'the year marks itself as the end. The fiscal year end still arrives on the '
   'date the registry holds, and a return is still due within six months of it, '
   'for that year and every year after it until the corporation is dissolved.',
   'It tends to surface when somebody wants the machines or the company. A site '
   'manager asks for units to be removed and wants to deal with a company that '
   'exists on paper. A buyer for the route asks what is outstanding before '
   'taking on the contracts. A shareholder wanting out finds the years were '
   'never filed. Any of those can stall, and the Canada Revenue Agency may by '
   'then have demanded the returns and assessed the corporation on figures of '
   'its own.'],
 'notnil_boxes': [
   ('A Year Turns on the Mechanisms, Not the Units',
    'The test is whether money came out of a machine and reached the '
    'corporation, not how many machines the corporation owns.'),
   ('Cashless Settlements Keep Arriving',
    'A reader settling card payments to the bank account puts revenue in that '
    'year even if nobody restocked a single unit.'),
   ('Commission Paid to a Site Is Still Revenue First',
    'Money taken at a machine is the corporation&rsquo;s revenue before the '
    'host building&rsquo;s share is paid out of it.'),
   ('Selling the Route Needs a Filed Company',
    'A buyer for the machines and the site contracts reads the filing history '
    'before anything changes hands.')],
 'sched_h': 'Schedules a Vending Machine Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, every machine still standing wherever it stands, the '
    'service van, any float left in the mechanisms, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with any insurance still carried on the units and the cost '
    'of keeping a licence or permit current shown as the year&rsquo;s '
    'expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, '
    'the usual answer for an owner-operated route.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a route built by one or two '
    'people catches both of them.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a '
    'company was formed and the first machines bought before any site agreed '
    'to host one.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Machines, readers and the service van sit here, and all keep their '
    'written-down value through a year in which nothing was dispensed.')],
 'sched_boxes': [
   ('Stock Sitting in a Machine Is Not a Sale',
    'Product loaded into a unit and never bought is inventory in a machine, not '
    'revenue, and a year can close with every spiral full.'),
   ('A Settlement Is Revenue Wherever It Came From',
    'Card money reaching the bank account is revenue in the year it arrives, '
    'whoever last attended the machine.'),
   ('A Machine Sold Is Not a Nil Year',
    'Selling units to another operator or for scrap puts a receipt in the year '
    'and takes it out of nil.')],
 'sched_note': ('Source: the schedules a T2 carries, applied to a vending '
                'machine corporation whose machines took no money during the '
                'year. ' + REVIEWED),
 'proc_h': 'Filing the Years the Route Stood Still',
 'proc_lede': 'Four steps, and the first is about the bank account rather than the machines.',
 'steps': [
   ('Check What Reached the Bank Account',
    'Every deposit and card settlement in the tax year is listed. If nothing '
    'came in, that is the year the return is built on.'),
   ('Account for Machines That Are Still Out',
    'Units standing in host buildings stay on the balance sheet at their '
    'written-down value, whether or not anyone can still get to them.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at '
    'transmission, so the date on file is checked before anything is '
    'prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed '
    'within 3 business days.')],
 'proc_note': 'What came out of the mechanisms decides the year, not what is still standing:',
 'geo_h': 'Vending Machine Corporations Filed Across Canada',
 'svc_h': 'What a Vending Machine Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year Nothing Was Dispensed',
 'price_text': ('A year in which no machine took money puts the corporation at '
                '$300.00 plus HST per tax year, covering the T2, the GIFI '
                'schedules, Schedule 50, Schedule 24 where it is a first '
                'return, CPA review and electronic filing. A coin collection, '
                'a card settlement, a site commission or a machine sold '
                'anywhere in that year takes it out of nil and over to '
                'gondaliyacpa.ca at $350.00 plus HST per year, even where the '
                'route had not been serviced for years.'),
 'cta_h': 'File the Years the Machines Stood Idle',
 'strip': [
   ('Idle, Not Gone', 'A machine in a lobby is an asset, not revenue.'),
   ('Readers Keep Settling', 'A card settlement puts revenue in the year.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.')],
 'chk_yes': [
   'No coin or note mechanism was emptied at any point in the year',
   'No cashless or card settlement reached the bank account',
   'No host site was invoiced and no commission arrangement paid out',
   'No machine, reader or van was sold during the year',
   'No stocking or servicing work was done for another operator for a fee'],
 'chk_no': [
   'A mechanism was emptied and the cash banked',
   'A card reader settled to the account, however small the amount',
   'A site paid or was charged anything under its hosting arrangement',
   'A machine, a reader or the service van was sold',
   'The corporation serviced or stocked machines belonging to someone else'],
 'chk_both': [
   'Machines keep a written-down value each year end wherever they are standing',
   'Product loaded in a machine is inventory until somebody buys it',
   'The first tax year runs from incorporation, not from the first installed machine',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up'],
 'faq': [
   ('Our machines are still in buildings around town but we stopped servicing '
    'them two years ago. Were those years nil?',
    'On those facts they can be. The T2 asks whether money reached the '
    'corporation in the tax year. Machines standing unserviced in host '
    'buildings are assets on the balance sheet, and a year in which none of '
    'them was emptied and nothing settled has no revenue in it.'),
   ('A card reader we forgot about kept settling small amounts. Does that ruin '
    'the nil year?',
    'It takes that year out of nil. Money reaching the bank account is revenue '
    'in the year it arrives, and it makes no difference that nobody attended '
    'the machine or that the sums were small.'),
   ('The machines are full of stock we never sold. Is that stock revenue?',
    'No. Product sitting in a spiral is inventory held in a machine. It becomes '
    'revenue when somebody buys it, so a year can end with every machine full '
    'and still be a nil year.'),
   ('A building threw our machine in a skip. What does that do to the return?',
    'It is a change to the asset rather than to the revenue. The unit comes off '
    'the balance sheet in the year it was lost. That is not a receipt, so on '
    'its own it does not take the year out of nil.'),
   ('We paid our sites a share of takings. Was the corporation&rsquo;s revenue '
    'only its own share?',
    'No. Money taken at a machine is the corporation&rsquo;s revenue in full, '
    'and the share paid to the host building is an expense out of it. Both '
    'sides belong in the return.'),
   ('We sold the route to another operator. Is the year of the sale nil?',
    'No. A sale of the machines and the site contracts puts proceeds in the '
    'year the deal completed, so that year is not nil. It moves to '
    'gondaliyacpa.ca at $350.00 plus HST per year, where the disposal of the '
    'units and anything paid for the contracts themselves are dealt with '
    'properly.'),
   ('Do we still file if every machine has been scrapped and the company does '
    'nothing?',
    'Yes. A corporation files a T2 every year until it is formally dissolved, '
    'and a final return is due within six months of dissolution. An empty '
    'company with no machines left still has years to file.'),
   ('We have no idea which of the last five years had collections in them. '
    'Where does this start?',
    'With the bank statements rather than with the machines. Each year is '
    'settled by what was deposited and what the readers put through, and that '
    'reconstruction is done once for the whole stretch. The years are then '
    'transmitted oldest first, each at $300.00 plus HST per tax year.'),
   ('Does the owner have to come into an office to sign anything?',
    'No. An authorized signing officer signs one T183CORP for each tax year on '
    'screen, wherever the route was run from. A registered EFILE electronic '
    'filer transmits each year and the confirmation is emailed within 3 '
    'business days.'),
   ('We also rent space to another operator&rsquo;s machines. Still nil?',
    'No. Letting another operator place machines on space the corporation '
    'controls is rent, and a year with rent in it falls outside this service. '
    'It goes to gondaliyacpa.ca at $350.00 plus HST per year.')],
 'fee': FEE,
 'overflow': OVERFLOW,
}

BATCH21['property-management-corporations'] = {
 'name': 'Property Management Corporations',
 'plural': 'property management corporations',
 'short': 'property management corporation',
 'kw': 'property management corporation nil t2',
 'h1': 'Nil T2 Filing for Property Management Corporations',
 'title': 'Property Management Corporation Nil T2',
 'desc': ('Rent collected for owners is not revenue. What decides whether a '
          'property management corporation had a nil year, and what the year '
          'costs.'),
 'lede': ('Hundreds of thousands can pass through the account and the '
          'corporation still earn nothing, because only the fee is its own. '
          'Where no fee was earned, the year is $300.00 plus HST per tax '
          'year.'),
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing When the Money Was Never the Corporation&rsquo;s',
 'intro': [
   'A property manager handles money that belongs to somebody else. Rent comes '
   'in from tenants, sits in an account, and goes out to the owner less what '
   'the manager is owed. The sums moving through can be large, and an owner '
   'reading a bank statement can reasonably think the corporation had a busy '
   'year. What the corporation actually earned is the management fee, and '
   'nothing else on that statement belongs to it.',
   'That distinction decides the return. A tax year in which no management fee '
   'was earned, no leasing or renewal commission was charged and no owner was '
   'billed for anything is a year with no revenue in it, whatever the gross '
   'flow through the account was. Where that is the case the year is $300.00 '
   'plus HST per tax year. The converse also holds: a fee earned on a single '
   'remaining door is revenue, and that year is not nil.'],
 'why_h': 'Why Gross Collections Do Not Decide the Year',
 'why': [
   ('Only the Fee Is the Corporation&rsquo;s',
    'Rent collected on an owner&rsquo;s behalf passes through. The management '
    'fee taken out of it is what the corporation earned.'),
   ('A Large Statement Can Sit Behind a Nil Year',
    'Gross flow through a trust or operating account says nothing about what '
    'the corporation was paid for handling it.'),
   ('The Portfolio Can Go Before the Company Does',
    'Owners move to another manager one at a time, and the quiet years after '
    'the last door leaves are the ones that go unfiled.'),
   ('One Remaining Door Ends the Nil Year',
    'A single fee earned anywhere in the year puts revenue in it, however small '
    'the portfolio had become.')],
 'notnil_h': 'Where an Unfiled Year Leaves a Property Management Corporation',
 'notnil_text': [
   'The gap is often created by the accounts themselves. Where owner money and '
   'the corporation&rsquo;s own money have run through the same account, nobody '
   'can say quickly what the corporation earned in a given year, and the return '
   'waits for an answer that never comes. Sometimes the opposite happens: the '
   'gross figures look so substantial that filing a nil return feels wrong, so '
   'nothing is filed at all. The fiscal year end arrives on the date the '
   'registry holds either way, and a return is due within six months of it '
   'until the corporation is dissolved.',
   'It surfaces when somebody needs the corporation to be in good standing. An '
   'owner asks for proof before renewing a management agreement. A provincial '
   'regulator or a licensing body asks questions on a renewal. A buyer for the '
   'management contracts asks what is outstanding. A bank reviewing the trust '
   'arrangements asks for filed returns. Any of those can stall, and the Canada '
   'Revenue Agency may by then have demanded the returns and assessed the '
   'corporation on figures of its own, which on a gross-versus-fee question it '
   'has no reason to resolve in the corporation&rsquo;s favour.'],
 'notnil_boxes': [
   ('The Year Turns on Fees, Not Flow',
    'What the corporation charged for managing is the revenue. What it '
    'collected for owners is not.'),
   ('Mixed Accounts Hide the Answer',
    'Where owner funds and the corporation&rsquo;s funds shared an account, the '
    'fee has to be separated out before the year can be called.'),
   ('A Renewal Commission Is Revenue',
    'Charging an owner for placing or renewing a tenant is a fee earned, and '
    'the year it was charged in is not nil.'),
   ('Owners and Regulators Read the Company',
    'A management agreement, a licence renewal and a sale of the contracts all '
    'start with the filing history.')],
 'sched_h': 'Schedules a Property Management Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The corporation&rsquo;s own bank balance, any owner funds it still holds '
    'shown with the matching obligation to pay them over, office equipment, and '
    'the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Fee revenue at nil, with any professional liability cover, licensing or '
    'bonding cost still carried shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, '
    'which is separate from any trust reporting a regulator asks for.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on an owner-operated management '
    'company usually catches the principal broker or manager.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a '
    'company was licensed and bonded before it took on its first door.'),
   ('Schedule 8', 'Capital cost allowance', 'Sometimes',
    'Office equipment and vehicles sit here where the corporation bought them, '
    'and keep their written-down value through a year with no fees.')],
 'sched_boxes': [
   ('Money Held for an Owner Is Not Revenue',
    'Rent sitting in the account to be paid over is an obligation on the '
    'balance sheet, not income on the income statement.'),
   ('A Fee Deducted Is Still a Fee Earned',
    'Taking the management fee out of rent collected is the corporation being '
    'paid, and the year it was taken in is not nil.'),
   ('A Disbursement Recharged Is Not Automatically a Fee',
    'Paying a trade on an owner&rsquo;s behalf and recovering the same amount '
    'is a recovery rather than a margin, and it is recorded as what it was.')],
 'sched_note': ('Source: the schedules a T2 carries, applied to a property '
                'management corporation that earned no management fee during '
                'the year. ' + REVIEWED),
 'proc_h': 'Filing a Year Measured by Fees Earned',
 'proc_lede': 'Four steps, and the first separates the corporation&rsquo;s money from everybody else&rsquo;s.',
 'steps': [
   ('Separate Owner Funds From Fee Income',
    'Every receipt is sorted into money collected for an owner and money '
    'charged by the corporation. Only the second is revenue.'),
   ('Identify Every Fee Charged in the Year',
    'Management fees, leasing and renewal commissions and any administration '
    'charge are listed by the date they were charged.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at '
    'transmission, so the date on file is checked before anything is '
    'prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed '
    'within 3 business days.')],
 'proc_note': 'What the corporation charged decides the year, not what it collected:',
 'geo_h': 'Property Management Corporations Filed Across Canada',
 'svc_h': 'What a Property Management Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year No Management Fee Was Earned',
 'price_text': ('A year in which the corporation charged no management fee puts '
                'it at $300.00 plus HST per tax year, covering the T2, the GIFI '
                'schedules, Schedule 50, Schedule 24 where it is a first '
                'return, CPA review and electronic filing. A management fee, a '
                'leasing or renewal commission or an administration charge '
                'anywhere in that year takes it out of nil and over to '
                'gondaliyacpa.ca at $350.00 plus HST per year, however small '
                'the fee and however large the gross collections behind it.'),
 'cta_h': 'File the Years No Fee Was Charged',
 'strip': [
   ('Flow Is Not Income', 'Only the management fee is the corporation&rsquo;s.'),
   ('One Door Ends It', 'A single fee earned puts revenue in the year.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.')],
 'chk_yes': [
   'No management fee was charged to any owner at any point in the year',
   'No leasing, placement or renewal commission was earned',
   'No administration or inspection charge was billed to an owner',
   'No fee was earned for managing property the corporation owns itself',
   'Nothing was charged to another manager for covering a portfolio'],
 'chk_no': [
   'A management fee was charged or deducted from rent collected',
   'A tenant was placed or a lease renewed for a commission',
   'An owner was billed an administration, inspection or set-up charge',
   'The corporation earned rent on property it holds in its own name',
   'Another manager paid the corporation to cover or service a portfolio'],
 'chk_both': [
   'Rent collected for an owner is an obligation to pay it over, not revenue',
   'The fee is revenue in the year it was charged, whether or not it was paid',
   'The first tax year runs from incorporation, not from the first management agreement',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up'],
 'faq': [
   ('Nearly a million dollars of rent went through our account last year and we '
    'charged no fee. Can that year be nil?',
    'On those facts it can. Rent collected for an owner is money the '
    'corporation holds and pays over, which sits on the balance sheet as an '
    'obligation. The revenue is the management fee, and a year in which no fee '
    'was charged has no revenue in it.'),
   ('Our last owner left mid-year and we charged a fee up to that point. Is the '
    'year nil?',
    'No. A fee charged anywhere in the tax year puts revenue in that year, even '
    'if the portfolio was empty for the rest of it. That year goes to '
    'gondaliyacpa.ca at $350.00 plus HST per year.'),
   ('Owner money and our own money ran through one account for years. Does that '
    'stop us filing?',
    'No, but it has to be untangled first. The fee the corporation charged is '
    'separated from the money it was holding, and the return is built on the '
    'fee. That work is part of preparing the year.'),
   ('We paid a plumber for an owner and charged the same amount back. Is that '
    'revenue?',
    'Recovering exactly what was paid out on an owner&rsquo;s behalf is a '
    'recovery rather than a fee. It is recorded as what it was, and on its own '
    'it does not make the year active.'),
   ('We still hold a float of owner money. Does holding it make the year '
    'active?',
    'No. Funds held for an owner appear on the balance sheet with the matching '
    'obligation to pay them over. Holding money is not earning it.'),
   ('We also own one rental property ourselves. Still nil?',
    'No. A corporation receiving rental income is not nil for that year, and '
    'that is true whether the rent comes from its own property or anything '
    'else. That file goes to gondaliyacpa.ca at $350.00 plus HST per year.'),
   ('The regulator asks for a trust report every year. Is the T2 the same '
    'thing?',
    'No. A trust or brokerage report to a provincial regulator is a separate '
    'obligation under separate rules. Filing one does nothing about the T2, and '
    'filing the T2 does nothing about the other.'),
   ('Four years went unfiled while the portfolio wound down. Can they all be '
    'done now?',
    'Yes. The work is separating the fee the corporation charged from the '
    'owner money it was holding, year by year, and that is done once across '
    'the whole period. The returns then go oldest first, each at $300.00 plus '
    'HST per tax year.'),
   ('Who signs for the corporation, and can it be the principal broker?',
    'Whoever holds office as an authorized signing officer signs, which on a '
    'brokerage is commonly the principal broker, and the signature goes on one '
    'T183CORP for each tax year. A registered EFILE electronic filer transmits '
    'it, with the confirmation emailed within 3 business days.'),
   ('We sold our management contracts. Is the year of the sale nil?',
    'No. Consideration for the management contracts is a receipt, and a year '
    'containing one is not nil. It goes to gondaliyacpa.ca at $350.00 plus HST '
    'per year, which is also where any amount attributed to the book of '
    'business itself belongs.')],
 'fee': FEE,
 'overflow': OVERFLOW,
}

BATCH21['software-licensing-corporations'] = {
 'name': 'Software Licensing Corporations',
 'plural': 'software licensing corporations',
 'short': 'software licensing corporation',
 'kw': 'software licensing corporation nil t2',
 'h1': 'Nil T2 Filing for Software Licensing Corporations',
 'title': 'Software Licensing Corporation Nil T2',
 'desc': ('Development can stop while the licence revenue keeps arriving. What '
          'decides whether a software licensing corporation had a nil year, and '
          'what the year costs.'),
 'lede': ('A corporation can ship nothing, employ nobody and still be paid, '
          'because a licence keeps billing itself. Where no payout reached it '
          'in the year, the year is $300.00 plus HST per tax year.'),
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing When Nobody Was Working but Money Still Came In',
 'intro': [
   'Software stops being built long before it stops being sold. A product goes '
   'quiet, the developer takes a salaried job, no feature ships and no support '
   'ticket is answered, and yet a storefront keeps charging subscribers and '
   'paying out every month. The corporation looks dormant from the inside and '
   'looks active in its bank statements. Both impressions are about activity, '
   'and activity is not what the return measures.',
   'The T2 measures receipts. A tax year in which no payout arrived from a '
   'marketplace or storefront, no licence or subscription was billed direct, no '
   'royalty was received and no support or development work was paid for is a '
   'year with no revenue in it, however live the product technically still is. '
   'Where that is the case the year is $300.00 plus HST per tax year. The point '
   'cuts the other way too, and this is the version people get wrong: a year in '
   'which nobody touched the code but a storefront paid out is not a nil '
   'year.'],
 'why_h': 'Why Dormant Development Is Not a Dormant Corporation',
 'why': [
   ('Shipping Nothing Is Not Earning Nothing',
    'A product that is no longer maintained can keep charging subscribers, and '
    'the money that reaches the corporation is revenue.'),
   ('A Storefront Pays Without Being Asked',
    'Marketplace payouts arrive on their own schedule, and a small monthly '
    'remittance is enough to put revenue in the year.'),
   ('Delisting Is Not the Same as Switching Off',
    'A product removed from sale can still have active subscriptions renewing '
    'behind it until they lapse.'),
   ('The Quiet Years Come After the Last Payout',
    'Once the final remittance clears and the account closes, the years that '
    'follow are genuinely empty, and those are the ones left unfiled.')],
 'notnil_h': 'Where an Unfiled Year Leaves a Software Licensing Corporation',
 'notnil_text': [
   'The gap opens because the founder stopped thinking of the company as a '
   'company. Development ended, the product was left running, and the corporate '
   'side became an afterthought behind a salaried job. Small payouts kept '
   'landing in an account nobody reconciled, or stopped landing without anyone '
   'noting when. Either way nobody could say afterwards which years had money '
   'in them, so no return was filed for any of them. The fiscal year end still '
   'arrived on the date the registry holds, and a return was due within six '
   'months of it each time.',
   'It surfaces when the intellectual property has to move. An acquirer doing '
   'diligence on the code asks for the corporation&rsquo;s filing history '
   'first. A marketplace closing an account asks for tax details. A co-founder '
   'wanting out, or an employer asking whether a side company is wound up, '
   'finds the years were never filed. Any of those can stall a transaction, and '
   'the Canada Revenue Agency may by then have demanded the returns and '
   'assessed the corporation on figures of its own.'],
 'notnil_boxes': [
   ('The Year Turns on Payouts, Not Commits',
    'What reached the corporation decides the year. What was or was not built '
    'in it does not.'),
   ('A Small Remittance Is Still Revenue',
    'A storefront paying out a few dollars puts revenue in that year as surely '
    'as a large payment would.'),
   ('Subscriptions Outlive the Product',
    'Renewals can keep charging after a product is pulled from sale, so check '
    'the payout history rather than the listing.'),
   ('Diligence Reads the Company First',
    'Selling the code, closing a marketplace account and buying out a '
    'co-founder all begin with the filing record.')],
 'sched_h': 'Schedules a Software Licensing Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, any payout still owed by a marketplace, development '
    'hardware, the capitalised cost of the software where there is one, and the '
    'shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with hosting, domain renewals, developer programme fees '
    'and any code-signing certificate shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, '
    'the usual answer for a founder-owned licensing company.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a two or three founder company '
    'normally catches all of them.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a '
    'company was formed to hold the code well before the product earned '
    'anything.'),
   ('Schedule 8', 'Capital cost allowance', 'Sometimes',
    'Development machines and servers sit here, and keep their written-down '
    'value through a year in which no code was written.')],
 'sched_boxes': [
   ('A Live Listing Is Not Revenue',
    'A product still available for download earns nothing until somebody buys '
    'or renews, so a year can close with the listing up and nothing taken.'),
   ('A Payout Is Revenue in the Year It Arrives',
    'Marketplace remittances belong to the year they reach the corporation, '
    'whatever period the underlying subscriptions covered.'),
   ('Money Held by a Storefront Is Still Owed to the Corporation',
    'A balance sitting below a payout threshold is an amount receivable on the '
    'balance sheet rather than revenue already banked.')],
 'sched_note': ('Source: the schedules a T2 carries, applied to a software '
                'licensing corporation that received no payout during the '
                'year. ' + REVIEWED),
 'proc_h': 'Filing a Year Measured by What Was Paid Out',
 'proc_lede': 'Four steps, and the first is a payout history rather than a commit history.',
 'steps': [
   ('Pull Every Payout Record for the Year',
    'Marketplace statements, storefront remittances and direct billing records '
    'are listed by the date the money arrived.'),
   ('Check for Balances Still Held',
    'An amount sitting with a storefront below its payout threshold is '
    'recorded as owed to the corporation rather than as revenue received.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at '
    'transmission, so the date on file is checked before anything is '
    'prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed '
    'within 3 business days.')],
 'proc_note': 'What was paid out decides the year, not what was built in it:',
 'geo_h': 'Software Licensing Corporations Filed Across Canada',
 'svc_h': 'What a Software Licensing Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year Nothing Was Paid Out',
 'price_text': ('A year in which no payout reached the corporation puts it at '
                '$300.00 plus HST per tax year, covering the T2, the GIFI '
                'schedules, Schedule 50, Schedule 24 where it is a first '
                'return, CPA review and electronic filing. A marketplace '
                'remittance, a direct licence or subscription payment, a '
                'royalty or paid support work anywhere in that year takes it '
                'out of nil and over to gondaliyacpa.ca at $350.00 plus HST per '
                'year, even where no code was written in it.'),
 'cta_h': 'File the Years Nothing Was Paid Out',
 'strip': [
   ('Paid, Not Built', 'The year goes by payouts, not by what shipped.'),
   ('Listings Keep Billing', 'A renewal can arrive with nobody working.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.')],
 'chk_yes': [
   'No marketplace or storefront payout reached the corporation in the year',
   'No licence, subscription or seat was billed direct to a customer',
   'No royalty or revenue share was received from anyone',
   'No support, maintenance or custom development work was paid for',
   'No source code, domain or product listing was sold'],
 'chk_no': [
   'A storefront or marketplace paid out, however small the amount',
   'A customer paid for a licence, a renewal or additional seats',
   'A royalty or revenue share arrived from a partner or reseller',
   'Someone paid for support, maintenance or a custom build',
   'The code, a domain or a listing was sold'],
 'chk_both': [
   'Revenue belongs to the year the payout reached the corporation',
   'A balance held by a storefront is owed to the corporation, not yet received',
   'The first tax year runs from incorporation, not from the first sale',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up'],
 'faq': [
   ('We stopped developing three years ago but the app store kept paying us '
    'small amounts. Were those years nil?',
    'No. A payout reaching the corporation puts revenue in that year, and it '
    'makes no difference that no code was written and no support was given. '
    'Those years go to gondaliyacpa.ca at $350.00 plus HST per year.'),
   ('The product is still listed but nobody bought anything last year. Is that '
    'year nil?',
    'On those facts it can be. A listing being available is not a receipt. '
    'Where no payout arrived, no licence was billed and nothing else came in, '
    'the year has no revenue in it.'),
   ('A storefront is holding about forty dollars because we never hit the '
    'payout threshold. Is that revenue?',
    'It is an amount owed to the corporation and sits on the balance sheet as '
    'such. It is not money that reached the corporation in the year, so on its '
    'own it does not make that year active.'),
   ('We delisted the product. Does that end the question?',
    'Not by itself. Subscriptions already running can keep renewing after a '
    'product is pulled from sale, so the payout history is what settles each '
    'year rather than the listing status.'),
   ('We paid for hosting and a domain in a year with no income. Does spending '
    'make the year active?',
    'No. Expenses do not create revenue. A year with hosting costs and no '
    'receipts is a year with no revenue in it, and the costs are reported on '
    'the income statement against nil revenue.'),
   ('A partner pays us a revenue share once a year. Which year does it belong '
    'to?',
    'The year the corporation was paid. That is what puts revenue in a year '
    'where nothing else happened, and it is the single most common reason a '
    'quiet year turns out not to be nil.'),
   ('We sold the source code to an acquirer. Is that year nil?',
    'No. Consideration for the code is a receipt in the year the deal closed, '
    'so that year is not nil. It moves to gondaliyacpa.ca at $350.00 plus HST '
    'per year, where a disposal of the intellectual property is treated as '
    'that rather than as ordinary licence income.'),
   ('Can three back years be filed at the same time?',
    'Yes, and the payout statements decide which of them had money in them, so '
    'some may be nil years and some may not. Whatever the mix turns out to be, '
    'they are transmitted oldest year first, each at $300.00 plus HST per tax '
    'year.'),
   ('Both founders live in different cities now. Does that complicate the '
    'signing?',
    'No. One authorized signing officer signs each year&rsquo;s T183CORP, not '
    'every shareholder, and it is signed on screen from wherever that person '
    'is. A registered EFILE electronic filer transmits the return and the '
    'confirmation is emailed within 3 business days.'),
   ('The corporation now only holds the trademark and takes licence fees. Still '
    'nil?',
    'No. Licence and royalty receipts are revenue whether they arise on '
    'software or on a mark, so a year in which they arrived is not a nil year. '
    'That file belongs with gondaliyacpa.ca at $350.00 plus HST per year.')],
 'fee': FEE,
 'overflow': OVERFLOW,
}

BATCH21['driving-school-corporations'] = {
 'name': 'Driving School Corporations',
 'plural': 'driving school corporations',
 'short': 'driving school corporation',
 'kw': 'driving school corporation nil t2',
 'h1': 'Nil T2 Filing for Driving School Corporations',
 'title': 'Driving School Corporation Nil T2',
 'desc': ('Handing back a driving school licence does nothing about the T2. '
          'What a driving school corporation still owes after it stops '
          'teaching, and what the year costs.'),
 'lede': ('Surrendering the school licence closes the file with the regulator '
          'and leaves the corporate one open. Where no lesson was paid for in '
          'the year, the year is $300.00 plus HST per tax year.'),
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing After the School Licence Goes Back',
 'intro': [
   'A driving school lives under two registrations at once. One is with the '
   'provincial authority that licenses driving schools and approves '
   'instructors, and it governs whether the business may teach at all. The '
   'other is with the Canada Revenue Agency, and it governs the corporation as '
   'a taxpayer. They are held by different bodies, renewed on different dates, '
   'and closed by different processes. Owners routinely assume that ending the '
   'first ends the second.',
   'It does not. Handing back a school licence, letting an instructor '
   'certification lapse or taking the signage off the cars tells the Canada '
   'Revenue Agency nothing. The corporation keeps filing a T2 every year until '
   'it is formally dissolved. A tax year in which no lesson, course, road test '
   'package or vehicle rental was paid for is a year with no revenue in it, and '
   'where that is the case the year is $300.00 plus HST per tax year.'],
 'why_h': 'Why Surrendering the Licence Does Not End the Filing',
 'why': [
   ('Two Registrations, Two Processes',
    'The provincial authority that licenses the school and the Canada Revenue '
    'Agency hold separate records, and closing one does not touch the other.'),
   ('Teaching Stops Before the Company Does',
    'The last lesson is taught long before anyone dissolves the corporation, '
    'and every year in between still has a return due.'),
   ('The Cars Outlast the Classroom',
    'Dual-control vehicles stay on the books at a written-down value whether '
    'they are being driven or parked.'),
   ('A Lapsed Certification Is Not a Closed Company',
    'An instructor certification expiring is a personal credential ending. The '
    'corporation it was used by is unaffected.')],
 'notnil_h': 'Where an Unfiled Year Leaves a Driving School Corporation',
 'notnil_text': [
   'The gap comes from a reasonable misreading. The owner deals with the '
   'provincial authority properly, gives the licence back, is told the school '
   'is closed, and treats that as the business being wound up. The word closed '
   'in that letter refers to the authority to teach. Nobody told the Canada '
   'Revenue Agency anything, so as far as the corporate record is concerned the '
   'company carries on, its fiscal year end arrives on the date the registry '
   'holds, and a return falls due within six months of it, that year and every '
   'year after.',
   'It surfaces when the corporation has to prove it is in order. Selling the '
   'dual-control cars to another school raises questions about the company '
   'behind them. Reapplying for a school licence later, or an instructor '
   'seeking certification through a new corporation, draws attention to the old '
   'one. A shareholder wanting out, or a landlord pursuing an old classroom '
   'lease, finds nothing has been filed. Any of those can stall, and the Canada '
   'Revenue Agency may by then have demanded the returns and assessed the '
   'corporation on figures of its own.'],
 'notnil_boxes': [
   ('The Licence and the Return Are Separate',
    'A surrendered school licence closes a provincial file. The T2 obligation '
    'continues until the corporation is dissolved.'),
   ('A Year Turns on Lessons Paid For',
    'The test is whether anybody paid the corporation to teach, not whether it '
    'was still permitted to.'),
   ('Vehicles Stay on the Books',
    'Dual-control cars keep a written-down value each year end, parked or '
    'otherwise.'),
   ('Reapplying Later Reads the Old Company',
    'A new licence application and a sale of the fleet both bring the earlier '
    'corporation into view.')],
 'sched_h': 'Schedules a Driving School Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the dual-control vehicles, classroom equipment, any '
    'course fees taken but not yet taught out, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with vehicle insurance still carried, plate renewals and '
    'any regulatory fee shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, '
    'which is separate from anything the provincial authority required.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on an owner-instructor school '
    'normally catches the person who taught the lessons.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a '
    'company was formed and licensed before it enrolled a single student.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Dual-control cars and classroom equipment sit here, and keep their '
    'written-down value through a year with no lessons given.')],
 'sched_boxes': [
   ('A Prepaid Course Not Yet Taught Is an Obligation',
    'Fees taken for lessons still owed to a student sit on the balance sheet as '
    'something the corporation must deliver or refund.'),
   ('Renting a Car to Another School Is Revenue',
    'Letting a dual-control vehicle out for someone else&rsquo;s lessons or a '
    'road test is the corporation being paid.'),
   ('Selling a Vehicle Is a Receipt',
    'Disposing of a car to another school or a dealer puts money in the year '
    'and takes it out of nil.')],
 'sched_note': ('Source: the schedules a T2 carries, applied to a driving '
                'school corporation that was paid for no instruction during the '
                'year. ' + REVIEWED),
 'proc_h': 'Filing the Years After the Last Lesson',
 'proc_lede': 'Four steps, and the first is about the corporation rather than the licence.',
 'steps': [
   ('Establish What the Corporation Was Paid',
    'Lesson fees, course packages, road test rentals and anything billed to '
    'another school are listed by the date the money arrived.'),
   ('Deal With Fees Taken but Not Taught Out',
    'Money held for lessons a student never took is recorded as owed back or '
    'owed in service, not as revenue the corporation kept.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at '
    'transmission, so the date on file is checked before anything is '
    'prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed '
    'within 3 business days.')],
 'proc_note': 'The corporate year runs on its own, whatever the provincial file says:',
 'geo_h': 'Driving School Corporations Filed Across Canada',
 'svc_h': 'What a Driving School Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year No Lesson Was Paid For',
 'price_text': ('A year in which nobody paid the corporation to teach puts it '
                'at $300.00 plus HST per tax year, covering the T2, the GIFI '
                'schedules, Schedule 50, Schedule 24 where it is a first '
                'return, CPA review and electronic filing. A lesson, a course '
                'package, a road test vehicle rental or a car sold anywhere in '
                'that year takes it out of nil and over to gondaliyacpa.ca at '
                '$350.00 plus HST per year, whatever the school licence '
                'says.'),
 'cta_h': 'File the Years After the Licence Went Back',
 'strip': [
   ('Two Registrations', 'Closing the provincial file leaves the T2 open.'),
   ('Cars Stay on the Books', 'A parked dual-control car is still an asset.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.')],
 'chk_yes': [
   'No lesson, course or package was paid for at any point in the year',
   'No road test vehicle rental was charged to a student or anyone else',
   'No instruction was billed to another school or to an employer',
   'No dual-control vehicle or classroom equipment was sold',
   'No commission was received for referring students elsewhere'],
 'chk_no': [
   'A student paid for a lesson, a course or a package',
   'A car was rented out for a road test or for another school&rsquo;s lessons',
   'Another school or an employer was billed for instruction',
   'A dual-control vehicle or classroom equipment was sold',
   'A referral commission or finder fee was received'],
 'chk_both': [
   'The T2 obligation runs until the corporation is dissolved, not until the licence goes back',
   'Fees taken for lessons not yet given are an obligation, not revenue',
   'The first tax year runs from incorporation, not from the first student',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up'],
 'faq': [
   ('We gave the school licence back and were told the school was closed. Do we '
    'still file a T2?',
    'Yes. That letter closes a provincial file about permission to teach. The '
    'corporation is a separate matter and files a T2 every year until it is '
    'formally dissolved, with a final return due within six months of '
    'dissolution.'),
   ('No lessons were given last year at all. Is that year nil?',
    'On those facts it can be. The test is whether money reached the '
    'corporation. Where nobody paid for instruction, no vehicle was rented out '
    'and nothing was sold, the year has no revenue in it and is $300.00 plus '
    'HST per tax year.'),
   ('Our instructor certification expired. Does that close the company?',
    'No. A certification is a credential held by a person. Its expiry says '
    'nothing about the corporation, which keeps its own filing obligation.'),
   ('We rented a dual-control car to another school for road tests. Still nil?',
    'No. Rental income from the vehicle is the corporation being paid, so that '
    'year has revenue in it and goes to gondaliyacpa.ca at $350.00 plus HST per '
    'year.'),
   ('Students had paid for lessons we never delivered. How is that treated?',
    'Money held for instruction still owed is recorded as an obligation to '
    'deliver or refund rather than as revenue. It belongs on the balance '
    'sheet.'),
   ('The cars are parked on a driveway and insured. Does insuring them make the '
    'year active?',
    'No. Insurance and plate renewals are costs, and costs do not make revenue. '
    'The year is reported with those amounts on the income statement against '
    'nil revenue, which is the normal shape of a return for a school that has '
    'stopped teaching.'),
   ('We want to reapply for a school licence in a few years. Does the old '
    'company matter?',
    'It can. A new application and a new corporation both tend to draw '
    'attention to what came before, which is a reason to have the earlier years '
    'filed rather than outstanding.'),
   ('The school shut six years ago and nothing was ever filed. Is it too '
    'late?',
    'No. An unfiled year does not expire, and six of them are caught up in one '
    'engagement. They are prepared oldest first so the vehicle balances carry '
    'forward correctly from one year to the next, each year at $300.00 plus '
    'HST per tax year.'),
   ('Does the former instructor sign, or does a shareholder?',
    'Whoever holds office as an authorized signing officer of the corporation, '
    'which is a corporate role rather than a teaching one. One T183CORP is '
    'signed for each tax year and transmitted by a registered EFILE electronic '
    'filer, with the confirmation emailed within 3 business days.'),
   ('We sold the fleet to another school. Is the year of the sale nil?',
    'No. Selling the cars is a disposal, and the proceeds measured against their '
    'written-down value belong in that year&rsquo;s return. That makes the year '
    'active, and it goes to gondaliyacpa.ca at $350.00 plus HST per year.')],
 'fee': FEE,
 'overflow': OVERFLOW,
}

BATCH21['scrap-metal-corporations'] = {
 'name': 'Scrap Metal Corporations',
 'plural': 'scrap metal corporations',
 'short': 'scrap metal corporation',
 'kw': 'scrap metal corporation nil t2',
 'h1': 'Nil T2 Filing for Scrap Metal Corporations',
 'title': 'Scrap Metal Corporation Nil T2',
 'desc': ('A yard full of material is stock, not revenue. What decides whether '
          'a scrap metal corporation had a nil year, and what the year '
          'costs.'),
 'lede': ('Metal piled in a yard is worth something and has earned nothing. '
          'Where no load left and nothing was weighed in for payment, the year '
          'is $300.00 plus HST per tax year.'),
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing With the Yard Still Full',
 'intro': [
   'A scrap operation can hold its position for a long time. Prices fall, the '
   'mill tightens its specification, and the sensible thing is to stop selling '
   'and wait. The yard stays full, the material in it is worth real money, and '
   'a year can pass in which not one load goes out. Owners looking at a pile '
   'worth six figures find it hard to accept that the corporation earned '
   'nothing, and that mismatch is what keeps the return unfiled.',
   'The return is built on what was sold, not on what is held. Metal in a yard '
   'is inventory on the balance sheet, and it stays inventory however the '
   'market moves underneath it. A tax year in which no load was shipped to a '
   'mill or broker, nothing was weighed in and paid for, and no equipment was '
   'sold is a year with no revenue in it. Where that is the case the year is '
   '$300.00 plus HST per tax year.'],
 'why_h': 'Why a Full Yard Is Not a Trading Year',
 'why': [
   ('Holding Stock Is Not Selling It',
    'Material in the yard is inventory. It becomes revenue when a load goes out '
    'and the corporation is paid for it.'),
   ('A Rising Price Is Not a Receipt',
    'Metal becoming more valuable while it sits does not put money in the year. '
    'Only a sale does that.'),
   ('Buying Is the Other Half of the Test',
    'Paying a walk-in for material is the corporation spending, not earning, '
    'and a year of buying with no selling can still be nil.'),
   ('The Quiet Years Come While Waiting',
    'Years spent holding for a better price are the ones that go unfiled, '
    'because nothing in them feels like a year of business.')],
 'notnil_h': 'Where an Unfiled Year Leaves a Scrap Metal Corporation',
 'notnil_text': [
   'The gap is created by the pile itself. An owner sitting on a yard of copper '
   'and steel does not believe a nil return describes the position, because the '
   'position looks substantial. Rather than file a return that appears to '
   'understate the company, nothing is filed, often for several years running '
   'while the market is waited out. The fiscal year end arrives on the date the '
   'registry holds each time, and a return falls due within six months of it '
   'whatever the yard is holding.',
   'It surfaces at the point of sale or inspection. A mill or broker taking on '
   'a large consignment asks about the company behind it. A municipal or '
   'provincial licence renewal for the yard raises questions. An environmental '
   'inspection of the site, a buyer for the land, or a lender asked to finance '
   'against the stock all want filed returns. Any of those can stall, and the '
   'Canada Revenue Agency may by then have demanded the returns and assessed '
   'the corporation on figures of its own, which on a yard of visible material '
   'it has no reason to assess conservatively.'],
 'notnil_boxes': [
   ('The Year Turns on Loads Out',
    'What left the yard and was paid for decides the year. What is still '
    'standing in it does not.'),
   ('Inventory Is Not Income',
    'A pile of metal is stock on the balance sheet, carried as stock until '
    'something is sold out of it.'),
   ('Buying Material Is Spending',
    'Paying for scrap brought in is an outflow. It does not make the year a '
    'trading year on its own.'),
   ('A Consignment Needs a Filed Company',
    'Selling the pile, renewing the yard licence and borrowing against the '
    'stock all start with the filing history.')],
 'sched_h': 'Schedules a Scrap Metal Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the material held in the yard at cost, the scale, the '
    'loader and the bins, anything owed by a mill for an earlier load, and the '
    'shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with the yard lease, site insurance, licence fees and any '
    'environmental monitoring shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, '
    'which is separate from any environmental reporting the site requires.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a family-run yard usually '
    'catches more than one generation.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a '
    'company was formed and the site leased before any material was taken in.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'The scale, loader, truck and bins sit here, and keep their written-down '
    'value through a year in which nothing was shipped.')],
 'sched_boxes': [
   ('Material Held Is Carried as Stock',
    'The yard contents sit on the balance sheet at cost rather than at what the '
    'market would pay for them today.'),
   ('A Load Shipped Is Revenue',
    'Metal going to a mill or broker and paid for puts revenue in the year it '
    'was paid, and takes that year out of nil.'),
   ('Equipment Sold Is a Receipt',
    'Selling the loader, the truck or the scale is money arriving, whether or '
    'not any metal moved.')],
 'sched_note': ('Source: the schedules a T2 carries, applied to a scrap metal '
                'corporation that shipped no material during the year. '
                + REVIEWED),
 'proc_h': 'Filing a Year the Yard Did Not Move',
 'proc_lede': 'Four steps, and the first counts loads out rather than tonnes held.',
 'steps': [
   ('List Every Load That Left and Was Paid For',
    'Mill settlements, broker payments and anything weighed in for a customer '
    'are listed by the date the money arrived.'),
   ('Carry the Yard as Stock',
    'Material still held is recorded as inventory at cost, with no account '
    'taken of what the market has done to it in the meantime.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at '
    'transmission, so the date on file is checked before anything is '
    'prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed '
    'within 3 business days.')],
 'proc_note': 'What was sold out of the yard decides the year, not what is in it:',
 'geo_h': 'Scrap Metal Corporations Filed Across Canada',
 'svc_h': 'What a Scrap Metal Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year Nothing Left the Yard',
 'price_text': ('A year in which no material was sold puts the corporation at '
                '$300.00 plus HST per tax year, covering the T2, the GIFI '
                'schedules, Schedule 50, Schedule 24 where it is a first '
                'return, CPA review and electronic filing. A load shipped to a '
                'mill or broker, material weighed in and paid for, or equipment '
                'sold anywhere in that year takes it out of nil and over to '
                'gondaliyacpa.ca at $350.00 plus HST per year, however long the '
                'yard had been standing still.'),
 'cta_h': 'File the Years the Yard Stood Still',
 'strip': [
   ('Stock, Not Income', 'A full yard is inventory until something sells.'),
   ('Price Moves Are Not Receipts', 'Metal gaining value earns nothing.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.')],
 'chk_yes': [
   'No load was shipped to a mill, a broker or another yard during the year',
   'No material was weighed in and paid for on the corporation&rsquo;s account',
   'No equipment, bin, truck or scale was sold',
   'No haulage, shearing or processing was done for anyone else for a fee',
   'No rent was received for space or equipment at the yard'],
 'chk_no': [
   'A load went out and a mill or broker settled for it',
   'Material was bought in and resold at any point in the year',
   'The loader, truck, scale or any bins were sold',
   'The corporation hauled, sheared or processed material for a fee',
   'Anyone paid rent for space or equipment at the yard'],
 'chk_both': [
   'Material held is carried as inventory at cost, not at today&rsquo;s market price',
   'Buying scrap is an outflow and does not on its own make a year active',
   'The first tax year runs from incorporation, not from the first load taken in',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up'],
 'faq': [
   ('Our yard is holding maybe two hundred thousand dollars of copper and we '
    'sold nothing last year. Can that year be nil?',
    'On those facts it can. Metal held in the yard is inventory on the balance '
    'sheet. It becomes revenue when a load is sold and the corporation is paid, '
    'so a year with nothing shipped has no revenue in it.'),
   ('The price of what we are holding went up a lot. Does that count as income?',
    'No. A change in what the market would pay is not money reaching the '
    'corporation. Only a sale does that, so an unrealised gain does not take '
    'the year out of nil.'),
   ('We bought material all year but sold none. Is that a nil year?',
    'It can be. Buying scrap is the corporation spending rather than earning. '
    'Where nothing went out and nothing else came in, there is no revenue in '
    'the year.'),
   ('A mill paid us in January for a load that went out in November. Which year '
    'is that?',
    'It belongs to the year the corporation was paid. That is often what turns '
    'a year the owner remembers as quiet into a year with revenue in it.'),
   ('We sold the loader but no metal. Still nil?',
    'No. Disposing of the loader is measured against its written-down value on '
    'Schedule 8, so the year has something in it even though no metal moved. '
    'It goes to gondaliyacpa.ca at $350.00 plus HST per year.'),
   ('The yard lease and insurance still get paid. Does that make the year '
    'active?',
    'No. Site costs are expenses and belong on the income statement. A year '
    'showing a lease, insurance and no sales at all is a coherent return '
    'rather than a problem, and it is still a nil year.'),
   ('We let someone store equipment on our site for a monthly amount. Still '
    'nil?',
    'No. That is rental income, and it makes no difference that the metal never '
    'moved: a corporation receiving rent sits outside what this service covers '
    'for that year. The file goes to gondaliyacpa.ca at $350.00 plus HST per '
    'year.'),
   ('We held the yard four years without selling. Can those years be done '
    'together?',
    'Yes. The inventory figure has to be carried from each year end into the '
    'next, which is why they are prepared oldest first rather than in any '
    'order. Each year is its own return at $300.00 plus HST per tax year.'),
   ('Can all of this be done without anyone leaving the yard?',
    'Yes. One T183CORP per tax year is signed on screen by an authorized '
    'signing officer of the corporation. A registered EFILE electronic filer '
    'transmits each year and the confirmation is emailed within 3 business '
    'days.'),
   ('If we clear the yard and wind the company up, is that the end of it?',
    'Close. A corporation files a T2 every year until it is formally dissolved, '
    'and a final return is due within six months of dissolution. The years '
    'before it still have to be filed.')],
 'fee': FEE,
 'overflow': OVERFLOW,
}

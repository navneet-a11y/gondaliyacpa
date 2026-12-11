# -*- coding: utf-8 -*-
"""Family 1 batch 17: the next five Appendix A industry tokens.

HOW THE FIVE WERE PICKED. Appendix A lists 215 Family 1 URLs. Sixty-one of
them were live after batch 16, plus eight off-plan pages the footer and the
service pages needed. Taking the uncovered tokens in Appendix A order gives:

   1  real-estate-numbered-corporations   deferred, see below
   2  food-truck-corporations             built here
   3  bakery-corporations                 built here
   4  export-corporations                 built here
   5  chiropractic-corporations           built here
   6  optometry-corporations               built here

So this batch is Appendix A tokens #2 to #6 of the uncovered set, in the
plan's own order. Plan order and lowest-overlap order happen to agree here:
these five are also the first five uncovered tokens whose subject has no live
page at all. Everything above them in the list is either live or a near
duplicate of something live.

WHY real-estate-numbered-corporations IS NOT BUILT. Three live pages already
answer it. real-estate-holding-corporations is a corporation that holds
property; numbered-holding-corporations is a numbered company that holds
assets; numbered-corporations is the bare numbered company. A fourth page
about a numbered company that holds real estate would be the same topic a
third time, and the family already has one documented case of exactly this
(medical-professional vs medicine-professional, batch 16). It is deferred
rather than dropped: if it is built later it needs a hook none of the three
has, and the obvious candidate is the bare-trustee arrangement, where a
numbered company holds title for a beneficial owner. That is a real and
distinct subject, and it is not something to improvise into a page without
Sharad Gondaliya's sign-off, because a page that gets beneficial ownership
wrong is worse than no page.

THE OVERLAP PROBLEM, WHICH IS WHERE THE WORK WENT. Three of the five have a
live sibling close enough that the page could have written itself out of the
sibling's vocabulary:

  export        import-corporations is live and is about goods arriving:
                containers clearing, duty drawback, warehoused stock, a broker
                on file. This page is the other direction and takes none of
                that vocabulary. Its distinctive facts are consignment stock
                sitting with an agent abroad and unsold, a sample order paid
                for, a commission earned brokering someone else's sale, and an
                exclusivity payment from a foreign distributor.

  chiropractic  physiotherapy-corporations is live and already uses insurer
                arrears, forfeited prepaid blocks, a locum fee and the sale of
                tables. This page leads on the two receipts that are specific
                to chiropractic practice instead: an associate's percentage of
                billings reaching the corporation while the owner treats
                nobody, and a treatment room sublet to another practitioner.

  optometry     pharmacy- and physiotherapy-corporations are live. The thing
                neither has is a dispensary: frames, lenses and contact lenses
                are retail stock, and stock on a shelf is not a sale. Its other
                distinctive receipt is a frame-line rebate or co-op
                advertising payment from a supplier.

  food truck    restaurant- and catering-corporations are live. The truck
                itself is what makes this page different: a depreciating
                vehicle that stays plated, insured and financed through a
                season it did not work, plus organiser money (appearance and
                cancellation fees, wrap sponsorship) that reaches the
                corporation without any food being served.

  bakery        restaurant- and catering-corporations again. The distinctive
                facts here are wholesale accounts that settle weeks behind
                delivery, custom-order deposits that become revenue when they
                are forfeited, and a payment from a landlord to surrender the
                lease on a closed shop.

NO NEW STATUTORY CLAIMS. Every figure and rule on these five pages is one the
family already asserts: the schedules a T2 carries, the ten per cent
Schedule 50 threshold, Schedule 24 on a first return, and the six-month
filing deadline implied by the prose. Nothing here needed a new row in
docs/statutory-sources.md. In particular the pages do NOT state how GST/HST
treats baked goods, optical appliances or exported goods: those rules are
real, they are intricate, and none of them decides whether a T2 year is nil,
which is what the page is for.

THE FEE WORDING. As batches 13 to 16: "$300.00 plus HST per tax year", the
family form, in full every time. That string names the wrong tax outside the
five HST jurisdictions, which the 2026-11-26 entry in decisions.md records and
reserves to Sharad Gondaliya, so it is not changed here: changing it on five
of seventy-four pages would put two prices on one site. The 'fee' and
'overflow' keys stay the mechanism that makes the migration one edit for the
whole family when it is approved.
"""

FEE = '$300.00 plus HST per tax year'
OVER = '$350.00 plus HST per year'
REVIEWED = 'Reviewed 11 December 2026.'

BATCH17 = {}

# --------------------------------------------------------------- food truck
BATCH17['food-truck-corporations'] = {
    'name': 'Food Truck Corporations',
    'short': 'food truck corporation',
    'plural': 'food truck corporations',
    'kw': 'food truck corporation nil t2',
    'title': 'Nil T2 Filing for Food Truck Corporations',
    'desc': 'A truck can stay plated, insured and financed through a season it '
            'never worked. Why an appearance fee ends a nil year, and what a '
            'parked one costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Food Truck Corporations',
    'lede': 'A truck can sit through a full twelve months and still cost money '
            'every one of them. Where no food was served and no organiser '
            'paid, the year costs ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Truck That Did Not Open',
    'intro': [
        'Food trucks work a season, and a season can be lost whole. A '
        'transmission goes in May and the parts take until August. A vending '
        'licence lapses and the renewal sits in a queue until the markets have '
        'finished for the year. The operator takes a line job over a winter '
        'and never comes back out. None of that stops the fiscal year, which '
        'ends on the date the registry gave it with the truck still under a '
        'tarp.',
        'Service days are not the test. Money in is. Costs never help: pitch '
        'deposits, commissary months, the licence, storage, the finance '
        'payment. A deposit handed back after an event is cancelled is the '
        'corporation’s own money returning, not income. Four receipts do end '
        'the year, and three of them need no cooking at all. A private '
        'booking. An appearance or cancellation fee from an organiser. A '
        'sponsorship for space on the panels. An insurance settlement after '
        'the truck is damaged. A year clear of all four is ' + FEE + '.',
    ],
    'notnil_h': 'Where an Unfiled Season Leaves a Food Truck Corporation',
    'notnil_boxes': [
        ('A Parked Season Is Still a Tax Year',
         'The fiscal year ends on its registered date whether the truck served '
         'a hundred events or none at all.'),
        ('An Appearance Fee Is Revenue',
         'An organiser paying the corporation to turn up, or paying because an '
         'event fell through, is money received in that year.'),
        ('Plates and Finance Keep Running',
         'A truck kept road-legal through a quiet year costs money monthly and '
         'still reports as an asset at the year end.'),
        ('Pitches Are Granted on Paper',
         'Festival organisers and municipal licensing both look at the '
         'corporation behind the truck before a spot is confirmed.'),
    ],
    'notnil_text': [
        'Seasons with no trading in them are the ones that go unfiled, because '
        'there is nothing in them to file about. No till roll. No event list. '
        'No market Saturdays. The company was alive for all twelve months even '
        'so, the year end landed where it always does, and the return behind '
        'it fell due six months later, round about the time the truck should '
        'have been going in for its spring service.',
        'The bill arrives when the truck is wanted again. Festival '
        'applications ask about the company. So does a vending licence '
        'renewal, a new commissary lease, and anybody asked to refinance the '
        'vehicle. Each of those can sit waiting while old returns are caught '
        'up. The Canada Revenue Agency does not sit waiting: it can demand the '
        'return, and failing that assess the corporation on figures it works '
        'out itself.',
    ],
    'sched_h': 'Schedules a Food Truck Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'The truck, the kitchen fit-out and the generator, whatever finance '
         'is still outstanding on them, the bank balance and the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any booking, appearance fee, cancellation fee '
         'or sponsorship entered against the season it arrived in.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'States who put the figures together and that nobody audited or '
         'reviewed them, which is where an owner-driven truck normally sits.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Needed once a shareholder is at ten per cent or more. On a one-truck '
         'company that is the operator, and sometimes nobody else.'),
        ('Schedule 8', 'Capital cost allowance', 'Usually',
         'The vehicle, the cooking equipment and the generator are the biggest '
         'numbers on the return, and a season without sales depreciates them '
         'exactly like a season with.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Goes on the first return after incorporation. For a truck that is '
         'usually the year it was bought and fitted out, before any trading.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a food '
                  'truck corporation that did not open for a season. ' + REVIEWED,
    'sched_boxes': [
        ('A Refunded Pitch Deposit Is Not Revenue',
         'Money paid to an organiser and handed back when the event collapsed '
         'is the corporation’s own cost returning, not income.'),
        ('A Wrap Sponsorship Ends the Nil Year',
         'Payment for the panels, or for turning up branded, counts in the '
         'year it reached the corporation.'),
        ('Prep-Kitchen Rent Makes a Loss Year',
         'Commissary months, storage and insurance across a dead season give '
         'you a loss to report. A loss year is still a year that files.'),
    ],
    'chk_yes': [
        'The truck served no event, market day or private booking',
        'No organiser paid an appearance or cancellation fee',
        'No sponsorship or wrap advertising money came in',
        'No insurer settled a claim on the truck or its equipment',
        'Nothing the corporation owns was sold, the truck included',
    ],
    'chk_no': [
        'The truck traded for a day, a market or one private function',
        'An organiser paid an appearance or cancellation fee',
        'A sponsor paid for the panels or for a branded appearance',
        'An insurer settled on the truck, the generator or the fit-out',
        'The truck, the trailer or the cooking equipment changed hands',
    ],
    'chk_both': [
        'The truck and its fit-out depreciate every year end, season or none',
        'Finance on the vehicle carries forward until it is paid out',
        'A shareholder loan used to buy the truck sits there until repaid',
        'Every unfiled year stays open until its return is transmitted',
        'Returns go oldest first so the written-down figures carry forward',
    ],
    'why_h': 'Why a Parked Food Truck Corporation Files This Way',
    'why': [
        ('Built for the Season That Did Not Happen',
         'The whole service assumes a truck that served nobody. Nothing about '
         'a return reporting one written-down vehicle needs a meeting first.'),
        ('A Lost Season Can Cross Two Year Ends',
         'Each quiet year is ' + FEE + '. A gearbox or a licence lapse that '
         'eats a summer usually lands either side of a year end, not inside '
         'one.'),
        ('Receipts Are Tested, Not Service Days',
         'Appearance fees, sponsorships and insurance money get checked first. '
         'A season holding any of them goes to the right service instead.'),
        ('Filed Before the Next Pitch Is Applied For',
         'Festival applications and licence renewals both read the corporation '
         'before they read the menu.'),
    ],
    'strip': [
        ('Hatch Shut, Year Still Ends',
         'The year end does not wait for the season.'),
        ('An Organiser’s Cheque Ends It',
         'Money in without food out is still revenue.'),
        ('Signed Without Paper',
         'One T183CORP per tax year, signed on screen.'),
    ],
    'svc_h': 'What a Food Truck Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Seasons the Truck Stayed Parked',
    'proc_lede': 'Four steps, and the first one is a hunt for money that '
                 'arrived without the truck ever opening.',
    'proc_note': 'Money in, not service days, is what ends a dead season:',
    'steps': [
        ('Hunt Down Anything That Paid In',
         'Private bookings, market Saturdays, appearance and cancellation '
         'fees, sponsorship, insurance money. Any one of them turns the season '
         'into a revenue year.'),
        ('Carry the Truck at Its Written-Down Cost',
         'Vehicle, generator and fit-out depreciate through a season with no '
         'sales, and those closing numbers are what the next year opens on.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, or the transmission is rejected.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Season With No Service',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A season in which the truck served nobody is ' + FEE + '. '
                  'T2, GIFI schedules, Schedule 50, Schedule 8 on the vehicle '
                  'and its equipment, CPA review, electronic filing. Put a '
                  'booking, an appearance fee, a sponsorship or an insurance '
                  'settlement into that season and it stops being nil: those '
                  'years go to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Food Truck Corporations Filed Across Canada',
    'cta_h': 'File the Seasons the Truck Did Not Work',
    'faq': [
        ('The truck did not go out at all last year. Still a T2?',
         'Yes. The company was alive the whole twelve months and hit its year '
         'end on the usual date.'),
        ('A festival cancelled and refunded our pitch deposit. Nil?',
         'Still nil. That is your own money coming back. A cancellation fee '
         'paid on top of the refund would be different, because you earned '
         'that.'),
        ('One private party in July, nothing else. Nil?',
         'No. One booking is revenue and the season becomes a full return, '
         'however small the invoice was.'),
        ('A brewery paid to put their name on the panels. Does that count?',
         'It does. Sponsorship is revenue in the year it reached the company, '
         'and it does not care whether the truck ever opened.'),
        ('The truck was in the shop all summer. What does that year cost?',
         'If nobody paid the company, ' + FEE + '. The repair bill is a cost, '
         'so the year is a loss year, and a loss year still files.'),
        ('Insurance paid out after the truck was hit. Which year?',
         'The year the settlement landed. That is money received, so the '
         'season is not nil.'),
        ('We kept paying commissary rent and the plates. Does that help?',
         'No. Costs cannot make a year nil or stop it being nil. Only money '
         'coming in does that.'),
        ('We sold the truck and kept the company. Where does that go?',
         'Into the year of the sale. The truck leaves the balance sheet, the '
         'proceeds are set against its written-down cost, and that year is a '
         'full return.'),
        ('Four seasons unfiled since the licence lapsed. Where do we begin?',
         'At the oldest. The written-down truck at one year end is the opening '
         'figure for the next, so there is only one order that balances.'),
        ('We are not going back out. What happens to the company?',
         'Outstanding seasons get filed, the truck and the equipment are dealt '
         'with in whichever year they leave, and a clearance certificate is '
         'asked for last.'),
    ],
}

# ------------------------------------------------------------------- bakery
BATCH17['bakery-corporations'] = {
    'name': 'Bakery Corporations',
    'short': 'bakery corporation',
    'plural': 'bakery corporations',
    'kw': 'bakery corporation nil t2',
    'title': 'Nil T2 Filing for Bakery Corporations',
    'desc': 'Wholesale accounts settle weeks behind delivery and order '
            'deposits become revenue when they are forfeited. What a year '
            'with cold ovens costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Bakery Corporations',
    'lede': 'Ovens stop before the accounts do. Where nothing was baked, no '
            'wholesale account settled and no deposit was forfeited, the '
            'year’s return is ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Bakery With Cold Ovens',
    'intro': [
        'The ledger outlives the production. A bakery that shut in March still '
        'has invoices out to cafés, grocers and a restaurant group, and those '
        'accounts pay on their own terms, thirty and sixty days behind the '
        'delivery, sometimes later when the account is in dispute. So the '
        'corporation can bake nothing for a full fiscal year and still see '
        'money arrive in it, which is the single thing that decides whether '
        'the year is nil.',
        'The deposit book does the same thing in reverse. A cake ordered for a '
        'wedding that was called off, an event order nobody came back for, a '
        'sum sitting in the accounts as something owed to a customer who has '
        'stopped answering: the day the bakery writes that off as no longer '
        'refundable it stops being a liability and becomes income. A year with '
        'nothing baked, no account settling and no deposit written up is '
        + FEE + '.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Bakery Corporation',
    'notnil_boxes': [
        ('A Year of Cold Ovens Still Ends',
         'The fiscal year end arrives on its registered date whether the '
         'bakery produced every day or not at all.'),
        ('Wholesale Settles in Arrears',
         'A grocer or café paying this year for deliveries made last year is '
         'revenue in the year the money arrived.'),
        ('A Forfeited Order Deposit Is Revenue',
         'A deposit for a cake or an event order that was never collected '
         'becomes income in the year it leaves the liability column.'),
        ('Ovens Keep Being Written Down',
         'A deck oven, a mixer and a proofer go on depreciating through a year '
         'with no production and still report at the year end.'),
    ],
    'notnil_text': [
        'Closed years are the ones nobody files. A refit quoted at eight weeks '
        'runs to nine months. A baker goes on leave and the shutters stay '
        'down. A wholesale-only bakery loses the grocery account that was most '
        'of its volume and spends a year looking for another. On paper the '
        'corporation did nothing; in law it existed every day, and the year '
        'end arrived on schedule regardless.',
        'What brings it to the surface is the next piece of paper somebody '
        'wants signed. A landlord on a new lease. A supply agreement with a '
        'grocery chain. A food premises licence being transferred. An '
        'equipment lender. Any of them can hold while the back years are '
        'filed, and in the meantime the Canada Revenue Agency is entitled to '
        'demand the return and assess the corporation on its own figures.',
    ],
    'sched_h': 'Schedules a Bakery Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'Ovens, mixers, proofers and refrigeration, the leasehold '
         'improvements, whatever ingredient stock survived, the bank balance '
         'and the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any wholesale settlement or written-up deposit '
         'shown against the year the money was recognised.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Records that the figures were prepared without an audit or a review '
         'engagement, the normal answer for an owner-run shop.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Triggered at a ten per cent holding. In a family bakery that is '
         'commonly the baker and a spouse rather than one person.'),
        ('Schedule 8', 'Capital cost allowance', 'Usually',
         'Baking equipment and the fit-out are most of the balance sheet, and '
         'they depreciate in a year of no production like any other year.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Attached to the first return after incorporation, which for a bakery '
         'is often the build-out year, before a single loaf was sold.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, set against a bakery '
                  'corporation that produced nothing for sale in the year. '
                  + REVIEWED,
    'sched_boxes': [
        ('Spoiled Ingredients Are Not Revenue',
         'Flour, butter and stock binned at closing is a cost the year '
         'carries. Writing it off cannot end a nil year.'),
        ('A Lease Surrender Payment Ends It',
         'When a landlord pays to take the premises back early, that money is '
         'the corporation’s, and the year stops being nil.'),
        ('Rent on a Shut Shop Makes a Loss Year',
         'Rent, hydro and insurance on a dark unit add up to a loss worth '
         'reporting, which is a reason to file rather than not to.'),
    ],
    'chk_yes': [
        'Nothing was baked for sale, in the shop or for wholesale',
        'No wholesale account settled an invoice from any year',
        'No order or event deposit was treated as forfeited',
        'No landlord payment came in for surrendering the premises',
        'No equipment, fit-out or stock was sold or assigned',
    ],
    'chk_no': [
        'Anything at all was baked and sold, one market stall included',
        'A café, grocer or restaurant settled a delivery invoice',
        'An uncollected deposit was written up into income',
        'A landlord paid to take the premises back early',
        'An oven, a mixer or the refrigeration was sold',
    ],
    'chk_both': [
        'Baking equipment and leasehold improvements depreciate at each year end',
        'Flour, butter and packaging left at a year end are counted as stock',
        'A shareholder loan behind the fit-out stays until it is repaid',
        'Every unfiled year stays open until its return is transmitted',
        'Returns go oldest first so one year’s closing figures open the next',
    ],
    'why_h': 'Why a Closed Bakery Corporation Files This Way',
    'why': [
        ('Written for the Year Nothing Was Baked',
         'A return reporting written-down ovens and a bank balance does not '
         'need a consultation in front of it.'),
        ('A Refit Can Outlast a Year End',
         'Each quiet year is ' + FEE + '. Nine months of building work will '
         'normally straddle two year ends, which is two returns and not one.'),
        ('Receipts Are Tested, Not Production',
         'Late wholesale cheques, forfeited deposits and lease surrender money '
         'are checked first, and a year holding any of them is routed '
         'elsewhere.'),
        ('Filed Before the Next Lease Is Signed',
         'Landlords, wholesale customers and equipment lenders all read the '
         'corporation before they commit to it.'),
    ],
    'strip': [
        ('Ovens Cold, Year Still Ends',
         'Production stops. The fiscal year does not.'),
        ('A Late Wholesale Cheque Ends It',
         'Last year’s deliveries, paid this year, are this year’s revenue.'),
        ('One Signature Per Year',
         'A T183CORP for each tax year, signed on screen.'),
    ],
    'svc_h': 'What a Bakery Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years the Bakery Was Shut',
    'proc_lede': 'Four steps, and most of the work is in the bank statements '
                 'rather than the oven.',
    'proc_note': 'An old delivery paid late is the usual thing that breaks a '
                 'quiet year:',
    'steps': [
        ('Read the Bank Statements End to End',
         'Wholesale settlements from earlier years, forfeited deposits, market '
         'days, lease surrender money. Any one of them turns the year into a '
         'revenue year.'),
        ('Depreciate the Equipment Through the Closed Year',
         'Ovens, mixers, refrigeration and the fit-out are written down in a '
         'year of no production, and those closing numbers open the next '
         'year.'),
        ('Confirm the Year-End the Agency Holds',
         'A return filed against the wrong fiscal year end is rejected at '
         'transmission, so the date on file is checked before anything is '
         'prepared.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With No Baking',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'Nothing produced for sale in the year makes it ' + FEE
                  + ', which buys the T2, the GIFI schedules, Schedule 50, '
                  'Schedule 8 on the ovens and the fit-out, CPA review and '
                  'electronic filing. Should a wholesale settlement, a '
                  'forfeited deposit or a lease surrender payment turn up in '
                  'that year, it is not a nil year, and it goes to '
                  'gondaliyacpa.ca at ' + OVER + ' instead.',
    'geo_h': 'Bakery Corporations Filed Across Canada',
    'cta_h': 'File the Years the Ovens Were Cold',
    'faq': [
        ('The shop was shut all year for a refit. Is a return still due?',
         'Yes. A year end arrived during the building work, and the T2 behind '
         'it is owed whether or not anything came out of the ovens.'),
        ('A grocer paid in February for bread delivered in November. Which year?',
         'February’s year. Wholesale money is recognised when it arrives, so a '
         'cheque landing in a quiet year makes that year a full return.'),
        ('A customer never collected a wedding cake deposit. Does that count?',
         'From the point you stop treating it as refundable, yes. It turns '
         'from something you owe into something you earned, and that year is '
         'not nil.'),
        ('Nothing baked, nothing settled, nothing forfeited. What is the charge?',
         FEE + '. The return, its GIFI schedules, Schedule 50, capital cost '
         'allowance on the equipment, a CPA’s review and the transmission are '
         'all in that figure.'),
        ('We binned a freezer of stock when we closed. Does that report?',
         'It is a cost in the year it was written off. The year becomes a loss '
         'year, which still files, and the write-off does not stop the revenue '
         'side being nil.'),
        ('The landlord paid us to leave early. Is that revenue?',
         'Yes. Surrender money belongs to the corporation, so the year it '
         'arrived is a full return.'),
        ('We did two farmers’ market days and nothing else. Nil?',
         'No. Two trading days are two days of revenue. The size of the total '
         'is irrelevant.'),
        ('We sold the deck oven and the mixer. Which year?',
         'The year they went. They come off the balance sheet and the proceeds '
         'are measured against their written-down cost, so that year is a full '
         'return.'),
        ('Three years unfiled since the bakery closed. Where do we begin?',
         'With the oldest, because each year is built on the one before it. '
         'The equipment values at one year end are the opening figures for the '
         'next.'),
        ('We want the bakery wound up. What comes first?',
         'The outstanding returns. Then the equipment and the lease are dealt '
         'with in whichever years they end, and the clearance certificate is '
         'requested last of all.'),
    ],
}

# ------------------------------------------------------------------- export
BATCH17['export-corporations'] = {
    'name': 'Export Corporations',
    'short': 'export corporation',
    'plural': 'export corporations',
    'kw': 'export corporation nil t2',
    'title': 'Nil T2 Filing for Export Corporations',
    'desc': 'An exporter can hold a distribution agreement and stock with an '
            'agent abroad and sell nothing all year. What a year with no '
            'shipments costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Export Corporations',
    'lede': 'A company can be set up to sell abroad and spend a year not '
            'selling. Where no order was invoiced and no commission arrived, '
            'the year is ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for an Exporter With No Orders',
    'intro': [
        'Export companies are usually incorporated in front of the trade '
        'rather than behind it. A buyer overseas will only deal with a '
        'company. A manufacturer wants its foreign sales in a separate '
        'vehicle. A founder registers one, books a stand at a trade fair, '
        'signs an agent in a single market, and then watches a full fiscal '
        'year go by without an order being placed. That year ended on its own '
        'date and carries a T2 like any other.',
        'Where the goods are is not where the answer is. Stock sent to an '
        'agent or a distributor on consignment is still owned by the '
        'corporation, sitting in somebody else’s stockroom as inventory, so '
        'crossing a border changes nothing. What changes the year is money '
        'arriving: a deposit against an order that has not shipped, the '
        'agent remitting proceeds once the consigned goods finally sell, a '
        'commission for introducing a buyer to a product that is not yours, '
        'or a distributor paying for exclusivity in a territory. None of '
        'those in the year, and the year is ' + FEE + '.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves an Export Corporation',
    'notnil_boxes': [
        ('No Orders Does Not Mean No Year',
         'The fiscal year ends on its registered date whether the corporation '
         'shipped to twenty markets or to none.'),
        ('Consigned Stock Abroad Is Still Stock',
         'Goods with an agent or in a distributor’s stockroom are inventory '
         'the corporation still owns, not a sale.'),
        ('A Buyer’s Deposit Is Money Received',
         'A payment against an order not yet shipped has reached the company, '
         'and the year it arrived is not nil.'),
        ('Buyers Check the Company First',
         'A foreign distributor, a bank opening a letter of credit and a '
         'freight forwarder all look at the corporation before they act.'),
    ],
    'notnil_text': [
        'The unfiled year is nearly always the one before the first shipment, '
        'because there is no trade in it to remember. Only outgoings: a stand '
        'at a fair, samples couriered to three countries, a brochure '
        'translated, an agent on a small retainer. The corporation has existed '
        'since the day it was registered, so its year end came round on time '
        'and the return behind it was due six months after that, well before '
        'anybody placed an order.',
        'The problem announces itself at the moment the company finally '
        'matters. A distributor wants to see it before signing exclusivity. A '
        'bank wants it before confirming a letter of credit. A receivables '
        'insurer wants it before covering a shipment. Any one of those can '
        'stall on unfiled returns, and the Canada Revenue Agency may by then '
        'have demanded them and assessed the corporation on figures of its '
        'own.',
    ],
    'sched_h': 'Schedules an Export Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'Bank balances in each currency held, stock still sitting with an '
         'agent abroad, samples and stand equipment, any shareholder loan and '
         'the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any order, deposit, commission or exclusivity '
         'payment placed in the year the corporation was paid it.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Answers who compiled the figures and whether an audit or review was '
         'done, which for a small trading company is almost always neither.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Comes in at the ten per cent mark, which on an export vehicle often '
         'catches a founder and a manufacturing partner both.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Attaches to the first return after incorporation, and on this page '
         'that is very often the year being filed.'),
        ('Schedule 8', 'Capital cost allowance', 'Only with equipment',
         'Appears where the corporation bought a stand, display units or '
         'office equipment. A company that has bought none files none.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, applied to an export '
                  'corporation that invoiced no orders during the year. '
                  + REVIEWED,
    'sched_boxes': [
        ('Stock With an Agent Is Not a Sale',
         'Consigned goods stay on your balance sheet until the agent sells '
         'them. The year you shipped them out can still be nil.'),
        ('A Commission Received Ends the Nil Year',
         'Introduce a buyer to somebody else’s product and the fee is your '
         'corporation’s revenue in the year it was paid.'),
        ('Trade Fair and Sample Costs Make a Loss Year',
         'A stand, freight on samples and an agent’s retainer in a year with '
         'no orders give you a loss to report, not a year to skip.'),
    ],
    'chk_yes': [
        'No order was invoiced to a buyer in any market',
        'No deposit or advance arrived against a future order',
        'No commission was earned introducing a buyer to another supplier',
        'No exclusivity, distribution or territory payment was received',
        'Nothing the corporation owns was sold, samples and stand included',
    ],
    'chk_no': [
        'An order was invoiced abroad, a single sample order included',
        'A buyer paid a deposit against goods not yet shipped',
        'An agent sold consigned stock and remitted the proceeds',
        'A commission or finder’s fee arrived on someone else’s sale',
        'A distributor paid for exclusivity or for a territory',
    ],
    'chk_both': [
        'The first tax year starts at incorporation, not at the first order',
        'Consigned stock abroad is counted at every year end until it sells',
        'Balances held in a foreign currency are reported at each year end',
        'Every unfiled year stays open until its return is transmitted',
        'Returns go oldest first so the opening balances line up',
    ],
    'why_h': 'Why an Export Corporation With No Orders Files This Way',
    'why': [
        ('Shaped for the Year Before the First Order',
         'A return listing samples, a bank balance and one share does not need '
         'a discovery call ahead of it.'),
        ('Opening a Market Can Take Two Year Ends',
         'Each quiet year is ' + FEE + '. Finding an agent, qualifying a '
         'product and landing a first order rarely fits inside twelve '
         'months.'),
        ('Receipts Are Tested, Not Shipments',
         'Deposits, commissions, exclusivity payments and an agent’s '
         'remittances get checked first, and a year holding any of them is '
         'routed elsewhere.'),
        ('Filed Before the Distributor Asks',
         'Exclusivity agreements and confirmed letters of credit both start '
         'with somebody reading the corporation.'),
    ],
    'strip': [
        ('Nothing Shipped, Year Still Ends',
         'The clock starts at incorporation, not at the first order.'),
        ('A Deposit Ends It',
         'Money against a future order has already arrived.'),
        ('Signed From Any Country',
         'A T183CORP for each tax year, signed on screen.'),
    ],
    'svc_h': 'What an Export Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years Before the First Order',
    'proc_lede': 'Four steps, and the first asks who paid you when nothing '
                 'left the country.',
    'proc_note': 'Money reaching the company, not goods crossing a border, '
                 'ends a quiet year:',
    'steps': [
        ('Ask Who Paid, and For What',
         'Invoiced orders, buyer deposits, an agent’s remittance on consigned '
         'stock, commissions, exclusivity money. One of them and the year is a '
         'revenue year.'),
        ('Count the Stock That Is Still Yours',
         'Goods with an agent or in a distributor’s stockroom are your '
         'inventory at the year end and carry into the next year’s opening '
         'figures.'),
        ('Confirm the Year-End the Agency Holds',
         'A return filed against the wrong fiscal year end is rejected at '
         'transmission, so the date on file is checked before anything is '
         'prepared.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With No Orders',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'No orders invoiced in the year puts it at ' + FEE + ', '
                  'covering the T2, the GIFI schedules, Schedule 50, '
                  'Schedule 24 where it is a first return, CPA review and '
                  'electronic filing. An order, a deposit, a commission or an '
                  'exclusivity payment anywhere in that year takes it out of '
                  'nil and over to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Export Corporations Filed Across Canada',
    'cta_h': 'File the Years Before the Trade Started',
    'faq': [
        ('We incorporated to sell abroad and have shipped nothing. File?',
         'Yes. The first tax year runs from the date on the certificate of '
         'incorporation to the first year end, and it exists whether or not an '
         'order was ever placed.'),
        ('Our agent in Europe is holding stock that has not sold. Nil?',
         'It can be. Consigned goods remain your inventory until the agent '
         'sells them, so moving them abroad does not by itself end the nil '
         'year.'),
        ('The agent sold some of it and sent the money over. Which year?',
         'The year the proceeds reached you. Those were your goods, so that is '
         'a sale and a full return.'),
        ('A buyer paid a deposit on an order we never shipped. Nil?',
         'No. The money reached the company. What happened to the order '
         'afterwards does not change that.'),
        ('We were paid a commission for introducing a buyer. Does that count?',
         'Yes. Brokering somebody else’s sale earns your corporation revenue, '
         'and the year it was paid is not nil.'),
        ('A year of trade fairs and no sales. What is the charge?',
         FEE + '. The stand, the sample freight and the agent’s retainer are '
         'all costs, so you have a loss to report and a nil revenue year at '
         'the same time.'),
        ('A distributor paid us for exclusive rights in their country. Nil?',
         'No. Exclusivity and territory payments are revenue in the year they '
         'arrive, with or without a shipment.'),
        ('We hold US dollars and euros. Does that matter?',
         'Only for reporting. The balances go on the return at each year end. '
         'Holding currency is not being paid.'),
        ('Two years unfiled since incorporation. Both at once?',
         'Yes, oldest first. The samples, the stock and any shareholder loan '
         'carry out of one year into the opening figures of the next.'),
        ('The market never opened and we are closing. What comes first?',
         'The outstanding returns. Stock still abroad is dealt with in the '
         'year it is sold or written off, and the clearance certificate is '
         'requested last.'),
    ],
}

# ------------------------------------------------------------- chiropractic
BATCH17['chiropractic-corporations'] = {
    'name': 'Chiropractic Corporations',
    'short': 'chiropractic corporation',
    'plural': 'chiropractic corporations',
    'kw': 'chiropractic corporation nil t2',
    'title': 'Nil T2 Filing for Chiropractic Corporations',
    'desc': 'An associate’s percentage or a sublet treatment room can end a '
            'nil year with the owner adjusting nobody. What a year without '
            'patients costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Chiropractic Corporations',
    'lede': 'A corporation can keep its certificate while the chiropractor '
            'works somewhere else. Where nobody was adjusted and nothing came '
            'in, the year is ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Chiropractor Who Saw No Patients',
    'intro': [
        'The question on this page is not who did the treating. It is who got '
        'paid. A chiropractor can spend a whole fiscal year adjusting nobody '
        'under their own corporation, because they took a salaried post at a '
        'multidisciplinary clinic, because they were on parental leave, '
        'because the practice is between premises, or because they have '
        'stopped practising and keep the certificate current anyway. The '
        'corporation reaches its year end through all of it.',
        'Two sorts of money can arrive while the owner treats nobody, and '
        'either ends the nil year on its own. An associate working out of the '
        'clinic remits an agreed percentage of their billings to the '
        'corporation: their hands, your revenue. A treatment room let to a '
        'massage therapist, an orthotist or a second chiropractor produces '
        'rent, and rent belongs to whoever owns the lease. No patients, no '
        'associate split and no room let makes the year ' + FEE + '.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Chiropractic Corporation',
    'notnil_boxes': [
        ('A Year Without Patients Still Ends',
         'The fiscal year end arrives on its registered date whether the '
         'practitioner adjusted a thousand patients or none.'),
        ('An Associate’s Split Is Your Revenue',
         'A percentage of an associate’s billings remitted to the corporation '
         'is the corporation’s income, whoever did the treating.'),
        ('A Sublet Room Is Revenue',
         'Rent from a therapist or another practitioner using a treatment room '
         'reaches the corporation and ends the nil year.'),
        ('The Certificate Keeps the Company Visible',
         'A corporation holding a certificate of authorization stays on the '
         'regulator’s register whether or not it is practising.'),
    ],
    'notnil_text': [
        'Years spent working for somebody else are the ones left unfiled. The '
        'chiropractor is on a payroll at another clinic, or on leave, and '
        'behind that sits a corporation holding a bank balance, a '
        'written-down table and a certificate number. It does not feel like a '
        'year of practice to anyone. It is still a tax year, and it closed on '
        'the date it was always going to close on.',
        'The gap turns up at renewal time. A regulator asking for the annual '
        'filing. An insurer underwriting professional liability. A landlord on '
        'a clinic lease. An associate agreement being drawn up. Each of those '
        'reads the corporation, and each can be held while the back returns go '
        'in. The Canada Revenue Agency has its own remedy in the meantime: a '
        'demand, and an assessment on figures it determines itself.',
    ],
    'sched_h': 'Schedules a Chiropractic Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'Adjusting tables, any imaging unit, the leasehold improvements, the '
         'bank balance, a shareholder loan if there is one, and the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with an associate remittance, room rent or insurer '
         'settlement shown in whichever year the corporation was paid.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Sets out who produced the figures and that neither an audit nor a '
         'review was carried out, as is normal for a one-practitioner '
         'company.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Applies from a ten per cent holding. A professional corporation '
         'usually has one name on it and nobody else.'),
        ('Schedule 8', 'Capital cost allowance', 'Usually',
         'Tables, imaging equipment and the clinic fit-out depreciate in a '
         'year with no patients as they would in a busy one.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Goes with the first return after incorporation, often the year the '
         'certificate was issued and the doors had not yet opened.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'chiropractic corporation whose owner adjusted nobody in the '
                  'year. ' + REVIEWED,
    'sched_boxes': [
        ('Supports Dispensed Are a Sale',
         'Braces, pillows and orthotic devices handed over for payment are '
         'revenue, however small the amount and whoever fitted them.'),
        ('An Automobile Insurer Can Pay Years Late',
         'A settlement on an accident file opened three years ago lands as '
         'revenue in the year the cheque clears.'),
        ('Rent on an Empty Suite Makes a Loss Year',
         'Rent, regulator fees and liability cover through a year with no '
         'patients produce a loss worth reporting.'),
    ],
    'chk_yes': [
        'No patient was adjusted or assessed, not even once',
        'No associate remitted a share of their billings to the corporation',
        'No treatment room was let to another practitioner',
        'No insurer or plan settled a claim from any year',
        'No tables, imaging unit or fit-out was sold or assigned',
    ],
    'chk_no': [
        'A patient was seen, a single assessment included',
        'An associate paid the corporation a percentage of their billings',
        'A room was sublet to a therapist or another chiropractor',
        'An automobile or extended health insurer settled a file',
        'Supports, pillows or orthotic devices were sold to a patient',
    ],
    'chk_both': [
        'Tables, imaging equipment and the fit-out depreciate at each year end',
        'A shareholder loan behind the clinic stays until it is repaid',
        'The certificate of authorization is held by the corporation, not by you',
        'Every unfiled year stays open until its return is transmitted',
        'The oldest outstanding year goes first, then each year built on it',
    ],
    'why_h': 'Why a Chiropractic Corporation Without Patients Files This Way',
    'why': [
        ('Written for the Year Nobody Was Treated',
         'A return showing one written-down table and a bank balance does not '
         'need a consultation before it is prepared.'),
        ('Leave and Salaried Years Cross Year Ends',
         'Each quiet year is ' + FEE + '. A leave or a year on somebody else’s '
         'payroll usually falls either side of a year end rather than inside '
         'one.'),
        ('Receipts Are Tested, Not Patient Visits',
         'Associate remittances, room rent and insurer settlements are checked '
         'first, and a year holding any of them is routed elsewhere.'),
        ('Filed Before the Regulator or the Insurer Asks',
         'Certificate renewals and liability policies both begin with somebody '
         'reading the corporation.'),
    ],
    'strip': [
        ('No Patients, Year Still Ends',
         'Practice pauses. The fiscal year does not.'),
        ('An Associate’s Share Ends It',
         'Their billings, your corporation, your revenue.'),
        ('Each Year Signed Separately',
         'One T183CORP per tax year, signed on screen.'),
    ],
    'svc_h': 'What a Chiropractic Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years the Practice Was Paused',
    'proc_lede': 'Four steps, and the first one asks who was paid rather than '
                 'who was treated.',
    'proc_note': 'Money reaching the corporation, not patients on the table, '
                 'ends a quiet year:',
    'steps': [
        ('Separate What You Earned From What the Company Did',
         'Associate remittances, sublet rent, insurer settlements on old files '
         'and supports dispensed all belong to the corporation. Any of them '
         'and the year is a revenue year.'),
        ('Depreciate the Clinic Through the Quiet Year',
         'Tables, imaging equipment and leasehold improvements are written '
         'down in a year with no patients, and those closing values open the '
         'next year.'),
        ('Confirm the Year-End the Agency Holds',
         'A return filed against the wrong fiscal year end is rejected at '
         'transmission, so the date on file is checked before anything is '
         'prepared.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With No Patients',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'Treating nobody across the year puts it at ' + FEE + ', '
                  'which takes in the T2, the GIFI schedules, Schedule 50, '
                  'Schedule 8 on the tables and the fit-out, CPA review and '
                  'electronic filing. An associate remittance, room rent or an '
                  'insurer settlement in the same year makes it a revenue '
                  'year, and those go to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Chiropractic Corporations Filed Across Canada',
    'cta_h': 'File the Years the Practice Stood Still',
    'faq': [
        ('I was salaried at another clinic all year. Does my company file?',
         'It does. Your salary is personal income on your own return. The '
         'corporation sat alongside it, hit a year end and owes a T2.'),
        ('An associate paid the clinic 40 per cent of their billings. Nil?',
         'No. That remittance is your corporation’s revenue even though '
         'somebody else did the adjusting.'),
        ('We rented a room to a massage therapist. Does that end it?',
         'Yes. Rent from another practitioner reaches the corporation, which '
         'makes the year a full return.'),
        ('An auto insurer settled a file from three years ago. Which year?',
         'The year the money came in, not the year of the treatment.'),
        ('Nobody treated, no associate, no room let. What does the year cost?',
         'A nil year, so ' + FEE + '. The figure does not move with how long '
         'the practice stood quiet, and a second quiet year costs the same as '
         'the first.'),
        ('I sold a few back supports at reception. Does that count?',
         'It does. Devices sold to a patient are revenue, and the total does '
         'not have to be large to make the year a full return.'),
        ('I was on parental leave the whole fiscal year. Nil?',
         'If nothing reached the corporation, yes. Being unable to practise is '
         'not the same as the corporation not existing.'),
        ('We sold the tables and the imaging unit. Where does that land?',
         'In the year they went. They leave the balance sheet and the proceeds '
         'are set against their written-down cost.'),
        ('Three years unfiled while I worked elsewhere. Where do we start?',
         'At the oldest. The written-down clinic at one year end is the '
         'opening figure for the year that follows.'),
        ('I am retiring and want the corporation closed. What comes first?',
         'Filing the back years comes first. The tables and the certificate '
         'are then dealt with in whichever year each of them ends, and a '
         'clearance certificate closes the file.'),
    ],
}

# ---------------------------------------------------------------- optometry
BATCH17['optometry-corporations'] = {
    'name': 'Optometry Corporations',
    'short': 'optometry corporation',
    'plural': 'optometry corporations',
    'kw': 'optometry corporation nil t2',
    'title': 'Nil T2 Filing for Optometry Corporations',
    'desc': 'Frames on a shelf are stock, not a sale, and a provincial plan '
            'pays behind the exam. What a year with nobody in the chair '
            'costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Optometry Corporations',
    'lede': 'A practice can hold a dispensary full of frames and examine '
            'nobody. Where no eye was tested and nothing was dispensed, the '
            'year is ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Practice With Nobody in the Chair',
    'intro': [
        'An optometry corporation is two businesses sharing a door: a clinical '
        'practice and a shop. The shop half is what makes the nil test '
        'unusual. A wall of frames, a drawer of contact lenses and a tray of '
        'uncut lenses are stock the corporation owns, carried on the balance '
        'sheet from one year end to the next, and carrying stock is not '
        'selling it. A practice can hold a full dispensary through a year in '
        'which it dispensed nothing.',
        'The clinical half pays late rather than never. Insured exams settle '
        'behind the appointment, so a provincial plan or a third-party vision '
        'plan can be paying this year for work done last year, in a year the '
        'practice examined nobody at all. One other receipt catches people out '
        'completely: a rebate or co-op advertising payment from a frame '
        'supplier, which is money in without a patient or a sale. Nothing '
        'examined, nothing dispensed and nothing settled makes the year '
        + FEE + '.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves an Optometry Corporation',
    'notnil_boxes': [
        ('An Empty Chair Does Not Stop the Year',
         'The fiscal year ends on its registered date whether the practice '
         'examined two thousand patients or none.'),
        ('Frames on the Wall Are Stock',
         'Frames, lenses and contact lenses are inventory the corporation owns '
         'until they are dispensed, and holding them is not a sale.'),
        ('Plans Settle Behind the Exam',
         'A provincial or vision plan paying this year for exams given last '
         'year is revenue in the year the money arrived.'),
        ('A Supplier Rebate Is Revenue',
         'A frame-line rebate or a co-op advertising payment reaches the '
         'corporation and ends the nil year.'),
    ],
    'notnil_text': [
        'Locum years and post-sale years are where the unfiled returns pile '
        'up. An optometrist covering other practices is paid personally and '
        'the corporation earns nothing. A practice is sold and the company is '
        'left behind holding cash, a written-down lane and a lease with '
        'eighteen months to run. Neither looks like a year of practice from '
        'the inside. Both are complete tax years that ended when they were '
        'always going to end.',
        'It becomes visible the next time somebody has to look the company up. '
        'A landlord assigning a lease. A regulator’s annual return. The buyer’s '
        'lawyer on a practice purchase. A lender financing an imaging unit. '
        'Every one of them stops at unfiled returns. Nothing stops on the '
        'Canada Revenue Agency’s side, which can demand the return and then '
        'assess the corporation on figures of its own.',
    ],
    'sched_h': 'Schedules an Optometry Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'The lane and examination equipment, any imaging unit, dispensary '
         'stock still on the shelf, the leasehold improvements, the bank '
         'balance and the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with a plan settlement, a dispensing sale or a '
         'supplier rebate shown in whichever year the money came in.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Says who prepared the figures and whether an audit or review took '
         'place, which for a single-practice company is normally neither.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Starts at a ten per cent holding, and a professional corporation '
         'commonly has exactly one shareholder to report.'),
        ('Schedule 8', 'Capital cost allowance', 'Usually',
         'The lane, the imaging equipment and the fit-out are written down in '
         'a year of no examinations as in any other.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed with the first return after incorporation, which is often a '
         'second location registered and never fitted out.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, measured against an '
                  'optometry practice that neither examined nor dispensed in '
                  'the year. ' + REVIEWED,
    'sched_boxes': [
        ('Unsold Dispensary Stock Is Carried Forward',
         'Frames and lenses still on the shelf at the year end are reported as '
         'stock and open the next year at that figure.'),
        ('One Pair Dispensed Ends the Nil Year',
         'A single frame, lens or box of contact lenses sold is revenue, and '
         'the year it left the shelf is a full return.'),
        ('Lease and Equipment Finance Make a Loss Year',
         'Rent, finance on the lane and liability cover through a year with no '
         'examinations add up to a loss worth reporting.'),
    ],
    'chk_yes': [
        'No eye examination or assessment was performed',
        'No frames, lenses or contact lenses were dispensed',
        'No provincial or vision plan settled a claim from any year',
        'No supplier rebate or co-op advertising payment arrived',
        'No equipment, dispensary stock or fit-out was sold',
    ],
    'chk_no': [
        'An examination was performed, one sight test included',
        'Anything at all left the dispensary for payment',
        'A provincial or vision plan settled exams from any year',
        'A frame-line rebate or advertising allowance was received',
        'The lane, the imaging unit or the remaining stock was sold',
    ],
    'chk_both': [
        'The lane, imaging equipment and fit-out depreciate at each year end',
        'Dispensary stock on hand is counted at every year end until it is gone',
        'A shareholder loan behind the practice stays until it is repaid',
        'Every unfiled year stays open until its return is transmitted',
        'Years are filed in sequence, because each one opens on the one before',
    ],
    'why_h': 'Why an Optometry Corporation With No Examinations Files This Way',
    'why': [
        ('Shaped for the Year the Chair Was Empty',
         'Stock on a shelf, a lane past half its life, a bank balance. '
         'Nothing in that list wants discussing before it is prepared.'),
        ('A Sale or a Locum Year Crosses Year Ends',
         'Each quiet year is ' + FEE + '. The stretch between selling a '
         'practice and winding the company up normally covers two year ends '
         'rather than one.'),
        ('Receipts Are Tested, Not Appointments',
         'Plan settlements, dispensing sales and supplier rebates are checked '
         'first, and a year holding any of them is routed elsewhere.'),
        ('Filed Before the Landlord or the Buyer Asks',
         'Lease assignments and practice purchase agreements both begin with '
         'somebody reading the corporation.'),
    ],
    'strip': [
        ('Chair Empty, Year Still Ends',
         'Appointments stop. The fiscal year does not.'),
        ('A Plan Payment Ends It',
         'A plan cheque counts in its own year, not the exam’s.'),
        ('Signed On Screen',
         'A T183CORP for each tax year, no paperwork in the post.'),
    ],
    'svc_h': 'What an Optometry Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years the Practice Examined Nobody',
    'proc_lede': 'Four steps, and two of them are about the shop rather than '
                 'the clinic.',
    'proc_note': 'An exam from an earlier year, settled late, is the usual '
                 'thing that breaks a quiet year:',
    'steps': [
        ('Separate the Stock From the Service',
         'Plan settlements from earlier years, anything dispensed, supplier '
         'rebates and equipment disposals are each tested. One of them and the '
         'year is a revenue year.'),
        ('Count the Dispensary and Write the Lane Down',
         'Frames and lenses on hand are stock at the year end and the '
         'equipment depreciates, so both closing figures open the year that '
         'follows.'),
        ('Confirm the Year-End the Agency Holds',
         'A return filed against the wrong fiscal year end is rejected at '
         'transmission, so the date on file is checked before anything is '
         'prepared.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With No Examinations',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'An eye unexamined and a shelf undisturbed for twelve '
                  'months leaves the year at ' + FEE + '. Inside that figure: '
                  'the return itself, its GIFI schedules, Schedule 50, '
                  'capital cost allowance on the lane and the fit-out, a CPA '
                  'reading it before it goes, and the transmission. Settle one '
                  'plan claim, dispense one pair or bank one supplier rebate '
                  'in the same twelve months and the year is no longer nil. '
                  'Those years are handled at gondaliyacpa.ca for ' + OVER
                  + '.',
    'geo_h': 'Optometry Corporations Filed Across Canada',
    'cta_h': 'File the Years Nobody Sat in the Chair',
    'faq': [
        ('The practice was closed all year. Is a return still due?',
         'Yes. The corporation reached a year end with the doors shut, and the '
         'T2 behind that year end is owed.'),
        ('A provincial plan paid in May for exams given in October. Which year?',
         'May’s year. Plans settle behind the appointment, so the money is '
         'recognised when it arrives.'),
        ('We still have a wall of frames nobody bought. Does that count?',
         'No. Unsold frames are stock you own. Holding them is not a sale, and '
         'the year can still be nil.'),
        ('I worked as a locum elsewhere and was paid personally. Nil?',
         'If nothing reached the corporation, yes. Locum income is yours, not '
         'the company’s, and the company still owes a return for the year.'),
        ('Nothing examined, nothing dispensed, nothing settled. What is it?',
         'That is a nil year: ' + FEE + '. Stock sitting unsold on the shelf '
         'adds nothing to it, and neither does the year after it.'),
        ('A frame supplier sent us a rebate cheque. Does that end the year?',
         'It does. The rebate is money reaching the corporation, with no '
         'patient and no sale involved.'),
        ('We sold one box of contact lenses to an old patient. Nil?',
         'No. One dispensing sale is revenue, whatever the amount.'),
        ('We sold the practice and kept the company. What now?',
         'The sale year is a full return. The quiet years after it can be nil, '
         'and all of them have to be filed before the company can be closed.'),
        ('Two years unfiled since the practice was sold. Both together?',
         'Yes, oldest first. Remaining stock and the written-down equipment '
         'carry into the next year’s opening figures.'),
        ('We want the corporation wound up. What has to happen first?',
         'The outstanding returns go in. Stock and equipment are dealt with in '
         'the years they leave, and the clearance certificate is requested '
         'last.'),
    ],
}

# -*- coding: utf-8 -*-
"""Family 1 batch 20: the last five bare-industry tokens in Appendix A.

HOW THE FIVE WERE PICKED.

141 Appendix A tokens were uncovered after batch 19. Taking them in the plan's
own order, as every batch since 13 has:

   1  real-estate-numbered-corporations   deferred, batch 17
   2  medical-professional-corporations   struck, batch 18
   3  ecommerce-corporations              struck, batch 18
   4  barbering-corporations              struck, batch 19
   5  car-rental-corporations             struck, batch 19
   6  janitorial-corporations             struck, batch 19
   7  greenhouse-corporations                built here
   8  ev-charging-corporations               built here
   9  drone-services-corporations            built here
  10  rental-property-corporations           built here
  11  investment-holding-corporations        built here

Tokens 7 to 11 are the LAST five in Appendix A whose industry stem has no live
page at all. Everything from token 12 onward is a modifier applied to an
industry already built: dormant-trucking next to trucking, paused-gym next to
gym, wound-down-retail, post-sale-pharmacy, pre-revenue-cannabis,
struck-off-ontario, single-director-consulting, two-shareholder-holding,
spousal-ecommerce, immigrant-founder-grocery, student-founder-esports,
non-resident-owned-farming, and so on for 136 slugs.

THE BATCH 19 WARNING WAS TOO PESSIMISTIC, AND THE EVIDENCE SAYS SO.

Batch 19's docstring predicted Appendix A would not yield 215 distinct pages,
reading three strikes in seven tokens as the shape of the rest of the list. That
was the wrong inference. The three strikes were all SAME-TRADE collisions
(barbering against hair-salon, car-rental against equipment-rental, janitorial
against cleaning), and the list has very few of those left. What it has
instead is modifier compounds, and the five modifier pages already live measure
like this against their bare siblings:

  0.456  consulting             vs  dormant-consulting
  0.463  it-consulting          vs  dormant-it-consulting
  0.466  trucking               vs  inactive-trucking
  0.470  restaurant             vs  closed-restaurant
  0.464  law-professional       vs  inactive-law-professional

All five sit near 0.46 against the page they most resemble, comfortably under
6(k)'s 0.60. A modifier page is not a near-duplicate of its bare sibling when it
is written about the circumstance rather than about the trade, and the family
has five live proofs of that. So the remaining 136 are workable; what they need
is a circumstance spine each, not a different adjective.

THIS BATCH FAILED ITS OWN GATE ONCE, AND WHY.

The first build of greenhouse, ev-charging and drone-services was written with
one spine between the three of them: a capital asset sits, nobody works, and a
deposit or a retainer is the thing that ends the nil year. Each was carefully
written away from its LIVE sibling and not one of them was written away from the
other two. The gate said so:

  0.666  ev-charging   vs  drone-services      page ceiling is 0.60
  0.662  greenhouse    vs  drone-services
  0.659  greenhouse    vs  ev-charging
  0.643  greenhouse    vs  tattoo-studio       (batch 19, same shape)
  0.637  drone-services vs tattoo-studio
  0.629  ev-charging   vs  tattoo-studio

plus eleven FAQ pairs over the 0.80 answer ceiling, nine of them inside this
batch: answers 9 and 10 were the first-return answer and the catch-up answer
written five times over, which is the exact defect batch 18 was failed for and
which this docstring claimed to have avoided.

The three were rebuilt with a different subject each, not different nouns:

  greenhouse      GROWING IS NOT EARNING. A greenhouse can be full of plants at
                  the year end and still have a nil year, because a part-grown
                  crop is inventory and inventory is not revenue. That is a
                  balance-sheet page, and it is the one hook here that an idle
                  machine cannot have. Written away from farming-corporations,
                  which runs on program payments and insurance settlements over
                  rested land.

  ev-charging     A NIL T2 YEAR IS NOT A NIL SALES-TAX YEAR. A charging
                  corporation buys electricity and resells it, which is why it
                  tends to be registered, and a registered corporation keeps
                  filing those returns through a year with no sessions. This
                  page is about an obligation that survives the silence, not
                  about hardware sitting still. Written away from
                  solar-installation-corporations, which is a contractor with no
                  arrays booked.

  drone-services  THE FLIGHT AND THE INVOICE FALL IN DIFFERENT YEARS. Survey and
                  inspection work is flown in one tax year and the deliverable
                  is billed in another, so a year with no flying can carry
                  revenue and a year full of flying can be nil. This is a
                  revenue-timing page and it inverts the batch's own premise.
                  Written away from photography-corporations, whose hook is a
                  stock licence fee arriving years later, and from
                  land-surveying-corporations, whose hook is the records
                  outliving the field work.

THE LESSON IS PROCEDURAL AND IT IS THE SECOND TIME IN A WEEK. Family 4's New
Brunswick batch exceeded its ceiling for the same reason three days earlier:
a batch written from one template differentiates against its neighbours and not
against itself. Both were caught only because the gate measures across the whole
family rather than within the batch.

RULE 8. rental-property-corporations and investment-holding-corporations both
state in their first line, their intro, their checklist and their FAQ that such a
corporation is not nil. greenhouse, ev-charging and drone-services each state
that a sale, a collection or an invoice received makes the year an ordinary T2.

NO INVENTED FIGURES. No licence fee, registration cost, renewal interval,
electricity rate, kilowatt price, sales-tax rate, registration threshold,
deposit cap or residential-tenancies limit is quoted anywhere in this batch.
Several were wanted and none was sourceable.
"""

FEE = '$300.00 plus HST per tax year'
OVER = '$350.00 plus HST per year'

BATCH20 = {

# ---------------------------------------------------------------- 1 of 5 ---
'greenhouse-corporations': {
 'name': 'Greenhouse Corporations',
 'plural': 'greenhouse corporations',
 'short': 'greenhouse corporation',
 'kw': 'greenhouse corporation nil t2',
 'h1': 'Nil T2 Filing for Greenhouse Corporations',
 'title': 'Greenhouse Corporation Nil T2',
 'desc': 'A house full of part-grown plants can still be a nil year, because a crop is inventory until it is sold. What that year costs to file.',
 'lede': 'A greenhouse can be full at the year end and still have taken nothing. Where no crop was sold, growing stock is inventory and the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing When the Crop Is Grown but Not Sold',
 'intro': [
   'Growing is not earning, and that is the whole of this page. A greenhouse corporation can reach its year end with every bench full, a crop six weeks from saleable and real money sunk into seed, medium and heat, and still have received nothing at all. Plants part-grown at the year end are inventory. Inventory is an asset the corporation holds, recorded at what it cost to get the crop that far, and holding it is not a sale. The value only becomes revenue when somebody buys the crop, and if that happens after the year end it belongs to the next return.',
   'So the question on a greenhouse is not whether the house was busy. It is whether anything left it against payment. A year in which no flat, tray or crate was sold, no wholesale order shipped, no bench let to another grower and no contract-growing fee charged is a year with no revenue in it, however green the house looked in the photographs. Where that is the case the year is $300.00 plus HST per tax year, and the part-grown crop sits on the balance sheet waiting for the year it is cut.',
 ],
 'why_h': 'Why a Greenhouse With an Unsold Crop Files This Way',
 'why': [
   ('Shaped Around Inventory Rather Than Idleness',
    'A return that carries a part-grown crop at cost and revenue at nil needs no call with anybody before it is prepared.'),
   ('A Crop Can Straddle Two Tax Years',
    'What was growing at the year end is an asset in one return and a sale in the next, and each of those years is $300.00 plus HST per tax year if nothing else moved.'),
   ('Sales Are Tested, Not the Benches',
    'Flats shipped, gate sales, bench rent and growing fees get checked first. A full house proves nothing about whether the year had revenue in it.'),
   ('Filed Before the Range Changes Hands',
    'A buyer for the range, a lender holding the boiler and a landlord renewing the ground lease all read the corporation before they move.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves a Greenhouse Corporation',
 'notnil_text': [
   'The gap is easy to fall into precisely because the house was not idle. Work went on all year, costs went out all year, and the crop was there to show for it, so the year did not feel like one that needed a nil return. But the corporation had not been paid, and a year with no sale in it is still a year with a year end, which closed on the date the registry holds. The return fell due six months later whether the house was empty or full.',
   'It surfaces when the range has to be dealt with. A buyer for the structure asks what else is outstanding. A lender with the boiler on finance wants the filings current before it will discharge anything. A ground lease coming up for renewal gets refused to a company the landlord cannot check. Any of those can stall, and the Canada Revenue Agency may by then have demanded the returns and assessed the corporation on figures of its own, which on a company holding a crop can be assessed as though the crop had been sold.',
 ],
 'notnil_boxes': [
   ('A Part-Grown Crop Is an Asset, Not Income',
    'Plants on the bench at the year end are carried at what they cost to grow. Nothing becomes revenue until a buyer pays for them.'),
   ('A Full House Still Reaches a Year End',
    'The fiscal year closes on the date the registry holds, whether the benches were empty or carrying the best crop the range has grown.'),
   ('One Shipped Order Ends the Nil Year',
    'A single wholesale crate dispatched and paid for is the corporation earning, and the whole tax year it falls in is an ordinary return.'),
   ('An Assessment Can Treat the Crop as Sold',
    'Where returns go unfiled, figures assessed by the Agency need not match a balance sheet that shows the crop still standing.'),
 ],
 'sched_h': 'Schedules a Greenhouse Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the structure and its improvements, benches, the boiler and irrigation, and the growing crop carried at the cost of getting it that far.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with the ground lease, insurance, heat and the seed and medium consumed shown as the year&rsquo;s costs.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, which is the usual answer for a single range.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a greenhouse often catches the two or three family members who put the range up.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which on a greenhouse is routinely a year spent glazing and propagating before anything was saleable.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'The structure, the boiler, the benches and the lighting sit here. The crop does not: growing stock is inventory, not a depreciable asset.'),
 ],
 'sched_boxes': [
   ('Inventory Is Valued at Cost, Not at What It Will Fetch',
    'A crop six weeks from market is carried at what was spent growing it. The margin appears in the year somebody pays for it.'),
   ('A Deposit Against Next Season Is Money Received',
    'A wholesaler paying ahead for a crop not yet planted still paid. The year it arrived has revenue in it.'),
   ('Seed and Medium Split Two Ways',
    'What went into the growing crop is in its cost. What is still in the bag at the year end is stock in its own right.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to a greenhouse corporation holding a crop it had not sold at the year end. Reviewed 18 December 2026.',
 'proc_h': 'Filing a Year the Crop Did Not Sell',
 'proc_lede': 'Four steps, and the first one draws the line between growing and selling.',
 'steps': [
   ('Separate What Was Grown From What Was Sold',
    'A crop on the bench at the year end is inventory. Only a crop somebody paid for is revenue, and only revenue takes the year out of nil.'),
   ('Cost the Growing Crop',
    'Seed, medium, heat and the labour that went into the standing crop are what it is carried at, which is the figure Schedule 100 needs.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'What left the house against payment, not what was standing in it, decides the year:',
 'geo_h': 'Greenhouse Corporations Filed Across Canada',
 'svc_h': 'What a Greenhouse Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year the Crop Did Not Sell',
 'price_text': 'Nothing sold in the year puts it at $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A gate sale, a wholesale order, bench rent, a growing fee or a deposit against next season anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Year the Crop Was Still Standing',
 'strip': [
   ('Growing Is Not Earning', 'A crop on the bench at the year end is inventory, not revenue.'),
   ('One Order Ends It', 'A single crate shipped and paid for makes the year an ordinary return.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.'),
 ],
 'chk_yes': [
   'No plants, flats or produce were sold in the year, at the gate or wholesale',
   'The crop standing at the year end had not been paid for by anybody',
   'No bench, bay or bench-hour was let to another grower',
   'No fee was charged for growing somebody else&rsquo;s stock',
   'No deposit was taken against a crop for a later season',
 ],
 'chk_no': [
   'A flat of plants was sold, however small the sale',
   'A buyer paid for part of the standing crop before the year end',
   'Another grower paid for bay or bench space',
   'A fee was taken for raising somebody else&rsquo;s plants',
   'The benches, the boiler or the lighting were sold off',
 ],
 'chk_both': [
   'The growing crop is carried at cost on Schedule 100, never at market value',
   'The first tax year runs from incorporation, not from the first saleable crop',
   'Structure, boiler, benches and lighting carry a written-down value each year end',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
  ('Our benches were full at the year end but we had sold nothing. Is that really a nil year?',
   'It can be, and this is the ordinary case on a greenhouse. A crop you are still growing is inventory the corporation holds. Until a buyer pays for it there is no revenue in the year.'),
  ('What figure do we put the standing crop in at?',
   'What it cost to get it that far: seed, medium, heat and the work that went into it. Not what it would fetch at market, because the corporation has not earned that and may never.'),
  ('We sold the crop in March, six weeks after our year end. Which return does it belong in?',
   'The one for the year the money arrived, so the later return. The earlier year carries the crop as an asset and shows revenue of nil, which is what makes it the year these pages cover.'),
  ('A wholesaler paid in November for plants we would ship in May. Does that end the nil year?',
   'Yes. The payment reached the corporation in November, so that tax year has revenue in it regardless of when the plants eventually went out.'),
  ('Another grower used two of our bays for a season and paid us. Does that matter?',
   'It does. Letting bay or bench space is the corporation earning, so that year is an ordinary return even though you sold no crop of your own.'),
  ('We spent heavily on heat and seed with no sale. Is that a nil return or a loss?',
   'Both descriptions fit the same return. Revenue is nil and the costs are shown against it, except for the part that went into the standing crop, which sits in inventory rather than in the year&rsquo;s expenses.'),
  ('Half the crop failed and we threw it out. Does writing it off change anything?',
   'It changes the inventory figure, not whether the year was nil. A crop destroyed was never sold, so no revenue arose from it either way.'),
  ('We incorporated in spring, glazed the house and propagated all summer without a saleable crop. First return?',
   'Yes, and Schedule 24 attaches to it. That first year typically shows a house, a boiler and a bench of young plants as assets, with nothing on the revenue line.'),
  ('My spouse grew bedding plants at home and sold them at a market. Is that the company&rsquo;s revenue?',
   'Not unless the corporation was paid for them. Plants raised and sold by a shareholder personally are that person&rsquo;s own income and leave the company&rsquo;s year nil.'),
  ('Four seasons went by with crops grown, nothing sold and nothing filed. Where does that leave us?',
   'With four returns to put in, each carrying that year&rsquo;s crop at cost so the inventory figure rolls forward correctly into the next. At $300.00 plus HST per tax year, provided no season had a sale in it.'),
 ],
 'fee': FEE,
 'overflow': OVER,
},

# ---------------------------------------------------------------- 2 of 5 ---
'ev-charging-corporations': {
 'name': 'EV Charging Corporations',
 'plural': 'EV charging corporations',
 'short': 'EV charging corporation',
 'kw': 'ev charging corporation nil t2',
 'h1': 'Nil T2 Filing for EV Charging Corporations',
 'title': 'EV Charging Corporation Nil T2',
 'desc': 'A nil T2 year is not a nil sales-tax year. What a charging corporation still has to file through a year with no sessions, and what the T2 costs.',
 'lede': 'A year with no sessions can be a nil T2 year and still leave registered sales-tax returns to file. The T2 for that year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for a Charging Corporation That Stays Registered',
 'intro': [
   'A charging corporation is unusual among the companies on this site in that it buys a commodity and resells it. Electricity comes in on a utility account and goes out to drivers by the kilowatt hour, which is what tends to put these corporations on the sales-tax register in the first place. Registration does not lapse because a year was quiet. A corporation that registered is expected to keep filing those returns on whatever cycle it was given, including for periods in which it sold nothing at all, and a nil T2 year does not answer them.',
   'That is worth being plain about, because the two things get conflated. This page is about the T2: where no session was charged, no electricity resold at a margin, no subscription or idle fee collected, no host revenue-share received and no incentive paid, the corporation had no revenue and its T2 for that year is $300.00 plus HST per tax year. The sales-tax returns for the same period are a separate obligation on a separate schedule. They are not part of that fee and filing the T2 does not discharge them.',
 ],
 'why_h': 'Why a Registered Charging Corporation Files the T2 This Way',
 'why': [
   ('The T2 Is Priced on the Year Having No Revenue',
    'A return listing chargers, a utility account and one share needs no call with anybody before it is prepared.'),
   ('Registration Outlives the Traffic',
    'Being registered is a standing obligation, not a consequence of trading, and it keeps running through a year nobody plugged in.'),
   ('Collections Are Tested, Not the Uptime',
    'Session fees, electricity margin, subscriptions, idle fees, host payments and incentives get checked first, and a year holding any of them is routed elsewhere.'),
   ('What the Fee Does Not Cover Is Said Plainly',
    'Sales-tax returns, utility accounts and anything a program administrator asks for sit outside this fee and are quoted separately if wanted.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves an EV Charging Corporation',
 'notnil_text': [
   'The gap usually has two halves and people discover one of them at a time. The T2 was not filed because the year had no business in it to prompt anybody. The sales-tax returns were not filed for the same reason, and those run on their own cycle with their own consequences, so a corporation can be several periods behind on one and several years behind on the other without a single letter arriving until something triggers a review.',
   'What triggers it is usually a third party. A host site will not sign a new revenue-share with a company it cannot check. A program administrator asks for the corporation to be in good standing before it pays an incentive out. A buyer for the units asks what else is outstanding, and a lender that financed the install wants everything current before it discharges anything. Any of those can stall, and the Canada Revenue Agency may by then have demanded the returns and assessed the corporation on figures of its own.',
 ],
 'notnil_boxes': [
   ('A Nil T2 Year Is Not a Nil Sales-Tax Year',
    'Registration keeps its own schedule. Filing the T2 for a quiet year does not answer the returns that sit alongside it.'),
   ('Idle Hardware Still Reaches a Year End',
    'The fiscal year closes on the date the registry holds, whether the units ran ten thousand sessions or none.'),
   ('A Host Payment Ends the Nil Year',
    'A site owner paying the corporation its share is the corporation being paid, and that year is an ordinary return.'),
   ('Two Backlogs Are Cleared Separately',
    'Catching up the T2 years is this fee. Catching up what registration requires is quoted on its own and is not included here.'),
 ],
 'sched_h': 'Schedules an EV Charging Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the chargers, the pad and conduit, the service equipment, any units bought and not yet installed, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with the network fee, insurance and what the utility charged to keep the service live shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, which is the usual answer for a single site.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a charging corporation often catches the small group who funded the install together.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a corporation was set up and registered well before its first session.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Chargers, the pad and conduit and the service equipment all sit here, and all keep their written-down value through a year with no sessions.'),
 ],
 'sched_boxes': [
   ('The T2 and the Sales-Tax Returns Are Different Filings',
    'They cover different periods, run on different cycles and are not satisfied by each other. Only the T2 is in this fee.'),
   ('An Incentive Received Is Money Received',
    'A program or utility payment that landed in the year is revenue of that year, even where it reimbursed an earlier install.'),
   ('Units Bought and Not Installed Are Assets',
    'Hardware sitting in a container at the year end is on the balance sheet, not an expense of a year it never ran in.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to an EV charging corporation that collected nothing during the year. Reviewed 18 December 2026.',
 'proc_h': 'Filing the T2 for a Year With No Sessions',
 'proc_lede': 'Four steps, and the last one says what is still outstanding afterwards.',
 'steps': [
   ('List Everything the Corporation Collected',
    'Session fees, electricity margin, subscriptions, idle fees, host revenue-share and any program or utility incentive. One of them and the year goes elsewhere.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit the T2',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
   ('Take Stock of What Registration Still Requires',
    'The sales-tax periods covering the same year are listed so you know what is left, and they are quoted separately rather than folded into this fee.'),
 ],
 'proc_note': 'What the corporation collected, not how many units are live, decides the T2 year:',
 'geo_h': 'EV Charging Corporations Filed Across Canada',
 'svc_h': 'What an EV Charging Corporation Commonly Needs Alongside',
 'price_h': 'What the Fee Covers, and What It Does Not',
 'price_text': 'Nothing collected in the year puts the T2 at $300.00 plus HST per tax year, covering the return, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A session fee, electricity margin, a subscription, an idle fee, a host payment or an incentive anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year. Sales-tax returns for the same period are not covered by either figure.',
 'cta_h': 'File the T2 Years the Chargers Sat Idle',
 'strip': [
   ('Nil T2 Is Not Nil Everything', 'Registration keeps filing on its own schedule through a quiet year.'),
   ('A Host Payment Ends It', 'A revenue-share received is income for that T2 year.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.'),
 ],
 'chk_yes': [
   'No driver was charged for a session during the year',
   'No margin was taken on electricity resold to a driver',
   'No network, subscription, idle or overstay fee was collected',
   'No payment was received from a host site under a revenue-share',
   'No program or utility incentive was received, and no unit was sold',
 ],
 'chk_no': [
   'A driver paid for a session, however few there were',
   'Electricity was resold at any margin at all',
   'A subscription, idle fee or overstay fee was collected',
   'A host site paid the corporation its share of anything',
   'An incentive landed, or the chargers or service gear were sold',
 ],
 'chk_both': [
   'Sales-tax returns run on their own cycle and are not covered by this fee',
   'The first tax year runs from incorporation, not from the first session',
   'Chargers, pad, conduit and service gear carry a written-down value each year end',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
  ('Our units were live all year and almost nobody used them. Is the T2 nil?',
   'It can be. Being energized and listed is not collecting. If no session was charged and nothing else came in, that tax year had no revenue in it.'),
  ('If the T2 year is nil, do we still have sales-tax returns to file for it?',
   'If the corporation is registered, yes. Registration carries its own filing schedule and a quiet period is still a period to report. The nil T2 does not answer it and this fee does not cover it.'),
  ('We are behind on both. Does catching up the T2 years sort the rest out?',
   'No. They are separate backlogs cleared separately. The T2 years are what this fee covers; what registration requires is listed for you and quoted on its own.'),
  ('Should we deregister if the site never takes off?',
   'That is a decision with consequences beyond the T2 and it is not one to take from a web page. What matters here is that while registration stands, the filings stand with it.'),
  ('We received a utility incentive for the install this year. Does that end the nil T2 year?',
   'Yes. An incentive or program payment that landed in the year is revenue of that year, even where it reimbursed money spent building the site earlier.'),
  ('The host site pays us a share of what the chargers take, and they took nothing. Nil?',
   'On that count yes. It is the payment reaching the corporation that would end the nil year, and a share of nothing is nothing.'),
  ('We paid the utility all year to keep the service connected. Does that count against the nil year?',
   'No. Money going out is an expense and appears on Schedule 125 against revenue of nil. Only money coming in takes a T2 year out of nil.'),
  ('Two chargers are still crated waiting on an electrician. Where do they sit?',
   'On Schedule 100 as assets at the year end. Hardware that has never run is owned, not expensed, and holding it is not collecting.'),
  ('We incorporated, registered, poured the pad and collected nothing for eighteen months. First T2?',
   'Yes, and Schedule 24 attaches to it. Note that registration dated from early in that period, so the returns it requires start from then rather than from the first session.'),
  ('Three years with the site unused. What exactly would you be filing for us?',
   'Three T2 returns, oldest first, at $300.00 plus HST per tax year, plus a written list of the sales-tax periods those years cover so nothing is left half-done.'),
 ],
 'fee': FEE,
 'overflow': OVER,
},

# ---------------------------------------------------------------- 3 of 5 ---
'drone-services-corporations': {
 'name': 'Drone Services Corporations',
 'plural': 'drone services corporations',
 'short': 'drone services corporation',
 'kw': 'drone services corporation nil t2',
 'h1': 'Nil T2 Filing for Drone Services Corporations',
 'title': 'Drone Services Corporation Nil T2',
 'desc': 'The flying and the invoice often fall in different tax years. Which of them decides whether a drone services corporation had a nil year, and what it costs.',
 'lede': 'A year of flying can be nil and a year with nothing flown can carry revenue, because the deliverable is billed later. Where no money arrived, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing When the Flight and the Invoice Fall in Different Years',
 'intro': [
   'Aerial survey and inspection work has a gap between doing it and getting paid for it, and the gap is often long enough to cross a year end. The flying is a day. Processing the imagery into an orthomosaic, a point cloud or an inspection report takes weeks, the client reviews it, and the invoice goes out after that. A corporation can therefore fly its busiest autumn on record and reach its year end having been paid nothing, or fly nothing at all in a year and be paid handsomely for work done in the one before.',
   'The T2 follows the money, not the flight log. A tax year in which no client paid, no deliverable was invoiced, no retainer was collected and no sub-contract flown for another operator is a year with no revenue in it, whatever the aircraft were doing. Where that is the case the year is $300.00 plus HST per tax year. It also means a year spent entirely on the ground is not automatically nil: if last year&rsquo;s report was paid for in it, that year has revenue and belongs elsewhere.',
 ],
 'why_h': 'Why Timing Decides a Drone Services Corporation&rsquo;s Year',
 'why': [
   ('The Flight Log Is Not the Test',
    'A return is prepared from what the corporation was paid in the tax year, which on this work can bear no relation to what it flew.'),
   ('A Busy Autumn Can End in a Nil Year',
    'Where the processing and the invoicing fell after the year end, the flying belongs to one year and the revenue to the next.'),
   ('A Grounded Year Can Carry Revenue',
    'Payment for earlier work arriving in a year with nothing flown puts that year out of nil, and it is the mistake most often made here.'),
   ('Filed Before the Next Contract Is Won',
    'A client running a vendor check, an insurer renewing cover and a buyer for the airframes all read the corporation first.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves a Drone Services Corporation',
 'notnil_text': [
   'The gap starts with a judgement about which year the work belonged to, made casually and never revisited. A season was flown, the invoices went out late, and whoever was keeping the records treated the whole job as belonging to the year it was flown in. On that reading one year looks busy and the next looks empty, and the empty one gets left. The corporation&rsquo;s actual position is the other way around, and the fiscal year closed on the date the registry holds regardless of which story the records tell.',
   'It surfaces when the company is put forward for something. A client running a vendor check on a new contract looks the corporation up. An insurer renewing liability cover asks questions. A buyer for the airframes and payloads asks what else is outstanding, and a shareholder wanting out finds the years were never filed. Any of those can stall, and the Canada Revenue Agency may by then have demanded the returns and assessed the corporation on figures of its own, which on a timing question it has no reason to resolve in the corporation&rsquo;s favour.',
 ],
 'notnil_boxes': [
   ('Each Year Stands on What It Received',
    'Revenue belongs to the tax year the money reached the corporation, not to the year the aircraft was in the air.'),
   ('Two Years Can Look Nothing Like the Work',
    'One year of hard flying and one year of none can read in the returns as one nil year followed by a year of revenue.'),
   ('A Retainer Ends the Nil Year',
    'A client paying to keep the operator available is the corporation being paid, whether or not anything was flown for it.'),
   ('A Vendor Check Needs a Clean Company',
    'Winning the next contract, renewing cover and selling the airframes all start with the filing history.'),
 ],
 'sched_h': 'Schedules a Drone Services Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the airframes, payloads and cameras, the ground station, anything owed by clients for work already invoiced, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with liability cover, processing software and what it cost to keep the pilots current shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, which is the usual answer for a one or two pilot operator.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on this kind of operator often catches the two pilots who set the company up together.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a company was formed and equipped before its first commission.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Airframes, payloads, cameras and the ground station all sit here, and all keep their written-down value through a year with nothing flown.'),
 ],
 'sched_boxes': [
   ('Work Flown and Not Yet Invoiced Is Not Revenue Yet',
    'A season flown with the invoices still to go out leaves the year showing nil, with the billing landing in the year that follows.'),
   ('An Invoice Paid Late Belongs to the Year It Was Paid',
    'Money for last year&rsquo;s report arriving this year is this year&rsquo;s revenue, which is what takes a grounded year out of nil.'),
   ('A Retainer Collected Is Money Received',
    'An availability fee paid for a year in which nothing was flown still arrived, and the year it was paid is not nil.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to a drone services corporation paid nothing during the year. Reviewed 18 December 2026.',
 'proc_h': 'Filing a Year Decided by When the Money Arrived',
 'proc_lede': 'Four steps, and the first two are about dates rather than about flights.',
 'steps': [
   ('Date Every Receipt, Not Every Flight',
    'Each payment is placed in the tax year it reached the corporation. That is the list the return is built from.'),
   ('Match the Late Invoices to Their Years',
    'Deliverables billed months after the flying get placed by payment date, which is how a grounded year turns out to have revenue in it.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'When the corporation was paid, not when it flew, decides the year:',
 'geo_h': 'Drone Services Corporations Filed Across Canada',
 'svc_h': 'What a Drone Services Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year Nothing Was Paid',
 'price_text': 'A year in which no money reached the corporation puts it at $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A client payment, a deliverable invoiced and settled, a retainer or sub-contract work paid anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year, even where every flight behind it was flown in an earlier year.',
 'cta_h': 'File the Years by When the Money Arrived',
 'strip': [
   ('Paid, Not Flown', 'The tax year goes by what reached the corporation, not by the flight log.'),
   ('A Late Invoice Moves the Year', 'Payment for old work puts a grounded year out of nil.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.'),
 ],
 'chk_yes': [
   'No client payment reached the corporation at any point in the year',
   'No deliverable from earlier flying was settled during the year',
   'No standby, availability or on-call retainer was collected',
   'No sub-contract flying for another operator was paid for',
   'No training fee was received, and no airframe or payload was sold',
 ],
 'chk_no': [
   'A client paid, whether for this year&rsquo;s flying or an earlier year&rsquo;s',
   'A survey, map or inspection report invoiced earlier was settled',
   'A retainer was collected for being available',
   'Another operator paid for a flight flown on its behalf',
   'Training was paid for, or an airframe or payload was sold',
 ],
 'chk_both': [
   'Revenue is placed in the year the money arrived, not the year it was earned in the air',
   'The first tax year runs from incorporation, not from the first commission',
   'Airframes, payloads and the ground station carry a written-down value each year end',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
  ('We flew our busiest season ever and had been paid nothing by the year end. Nil?',
   'On those facts yes. The T2 goes by what reached the corporation inside the tax year. A season flown with the invoicing still to come leaves that year showing no revenue.'),
  ('We flew nothing last year but got paid for the year before. Is that year nil?',
   'No, and this is the case people get wrong. Payment arriving in a year puts revenue in that year even though the aircraft never left the ground in it.'),
  ('So which year does a job belong to, the flying or the billing?',
   'For this purpose, the year the corporation was paid. The flight date tells you when the work was done, which is a different question from which return the revenue goes in.'),
  ('Our records are organised by job rather than by year. Is that a problem?',
   'It is the thing that has to be unpicked first. Each payment gets dated and placed in its tax year, which sometimes splits one job across two returns.'),
  ('A client pays a small monthly fee to keep us on call and never called us out. Does that end it?',
   'Yes. The fee is the corporation being paid to be available, so that tax year is an ordinary return even though nothing was ever flown for them.'),
  ('One of our pilots flew for another company in their own name. Is that ours?',
   'Not unless the corporation was paid. Work a pilot contracts for personally is their income and leaves the company&rsquo;s year nil.'),
  ('We paid for recurrent training, insurance and processing software with no income. What does that return look like?',
   'Revenue at nil with those costs shown against it on Schedule 125. Expenses never take a year out of nil.'),
  ('A client disputed an invoice and still has not paid. Which year?',
   'None of them yet. Until the corporation is actually paid there is no receipt to place, so the years in question can still be nil on that account.'),
  ('We incorporated, bought the kit and spent a year certifying before flying or billing. First return?',
   'Yes, and Schedule 24 attaches to it. A year spent getting ready with nothing received is still a return that has to go in.'),
  ('Two years are unfiled and the invoicing straddles both. How would you sort it?',
   'By dating every receipt first and then filing oldest year first, so whatever is placed in the earlier return carries correctly into the later one.'),
 ],
 'fee': FEE,
 'overflow': OVER,
},
# ---------------------------------------------------------------- 4 of 5 ---
'rental-property-corporations': {
 'name': 'Rental Property Corporations',
 'plural': 'rental property corporations',
 'short': 'rental property corporation',
 'kw': 'rental property corporation nil t2',
 'h1': 'Nil T2 Filing for Rental Property Corporations',
 'title': 'Rental Property Corporation Nil T2',
 'desc': 'A corporation that collected rent is not nil. Why a forfeited deposit ends a vacant year too, and what a genuinely empty year costs to file.',
 'lede': 'A corporation that was paid rent in the year is not nil. Where the unit stood empty and not one deposit was applied or kept, the year is nil at $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'When a Rental Property Corporation Has a Nil Year, and When It Has Not',
 'intro': [
   'A rental property corporation is in business to be paid rent, and in any year it was paid rent it is not nil. That is the starting point and it is not a close question: one month from one tenant puts the year into an ordinary T2, and these pages exist for the other case. A vacant year is the real one here. A unit between tenants for a full twelve months, a building emptied for a renovation that then stalled, a property bought and not yet let, a house inherited into the company and left shut: all of those can run a whole tax year without a tenant.',
   'What catches people is that money reaches a landlord corporation without a tenant in place. Last month&rsquo;s rent held on a tenancy that collapsed and then applied. A damage deposit kept against damage. A payment taken to let somebody out of a term early. A share of an insurance settlement for rent that was never earned. Each of those is the corporation being paid in a year nobody lived there, and each puts the year out of nil. Where none of them happened and the property genuinely took nothing, the year is $300.00 plus HST per tax year.',
 ],
 'why_h': 'Why a Vacant Rental Property Corporation Files This Way',
 'why': [
   ('A Rent-Collecting Year Is Never Nil',
    'One month from one tenant anywhere in the tax year routes the whole year to a full return rather than this one.'),
   ('An Empty Unit Can Run a Full Year',
    'Each genuinely empty year is $300.00 plus HST per tax year. A stalled renovation outlasts its schedule more often than not.'),
   ('Deposits Are Tested, Not the Lease File',
    'Last month&rsquo;s rent, damage deposits, lease-break payments and insurance for lost rent get checked first, because any of them ends the nil year.'),
   ('Filed Before the Property Moves',
    'A lender refinancing, a buyer closing and a solicitor asking for a clearance certificate all read the corporation first.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves a Rental Property Corporation',
 'notnil_text': [
   'The gap starts with a vacancy that nobody expected to last. A tenant leaves, the unit needs more work than it looked like it needed, the work waits on a permit or on money, and the letting season passes. There is no rent roll to prepare, no tenant correspondence and no agent statement, so there is nothing in the year to prompt anybody that a return is due. The fiscal year closed on the date the registry holds all the same, and the return fell due six months after it.',
   'It surfaces at the moment the property has to move. A lender refinancing wants the corporation&rsquo;s filings current. A buyer&rsquo;s solicitor asks, and where the company is being wound up a clearance certificate will not issue over unfiled returns. A co-owner wanting out finds the years were never done. Any of those can stall a closing, and the Canada Revenue Agency may by then have demanded the returns and assessed the corporation on figures of its own, which on a property-owning company can be assessed high.',
 ],
 'notnil_boxes': [
   ('Rent Received Means the Year Is Not Nil',
    'Any rent at all, for any part of the year, from any tenant, puts the corporation into an ordinary T2 for that year.'),
   ('An Empty Unit Still Reaches a Year End',
    'The fiscal year closes on the date the registry holds, whether the property was fully let or shut for twelve months.'),
   ('A Forfeited Deposit Is Income',
    'A damage deposit kept, or last month&rsquo;s rent applied after a tenancy collapsed, is money the corporation received that year.'),
   ('A Closing Needs a Clean Company',
    'Refinancing, selling and winding up all start with the filing history, and a clearance certificate needs every year filed.'),
 ],
 'sched_h': 'Schedules a Rental Property Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the property at cost split between land and building, any deposits still held on trust rather than applied, the mortgage, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Rental revenue at nil, with property tax, insurance, utilities kept on and mortgage interest shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, which is the usual answer for a single-property company.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a rental corporation often catches the two or three people who bought the property together.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a company was formed to buy a property that was not let that year.'),
   ('Schedule 8', 'Capital cost allowance', 'Sometimes',
    'The building can sit here where capital cost allowance is being claimed, and the land never does. A vacant year is often the year a claim is not worth making.'),
 ],
 'sched_boxes': [
   ('A Deposit Held Is Not Yet Income',
    'Money held on trust against a future tenancy sits on the balance sheet. It becomes income in the year it is applied or kept.'),
   ('Expenses Without Rent Make a Loss, Not a Nil Year',
    'Where the corporation received nothing, the year is reported with revenue at nil and the costs shown against it.'),
   ('Selling the Property Ends It',
    'A disposition puts proceeds into the year the sale closed, and that year is an ordinary return whatever the tenancy history was.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to a rental property corporation that received nothing during the year. Reviewed 18 December 2026.',
 'proc_h': 'Filing the Years the Unit Stood Empty',
 'proc_lede': 'Four steps, and the first one is about deposits rather than about the tenancy.',
 'steps': [
   ('Test Whether Any Rent Was Received',
    'Any rent at all for any part of the year and the corporation is not nil, and the return belongs at gondaliyacpa.ca rather than here.'),
   ('Account for Every Deposit',
    'Last month&rsquo;s rent applied, a damage deposit kept, a lease-break payment or insurance for lost rent each end the nil year.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'What the corporation received, not whether a tenant was in place, decides the year:',
 'geo_h': 'Rental Property Corporations Filed Across Canada',
 'svc_h': 'What a Rental Property Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year With No Rent and No Deposit',
 'price_text': 'A year in which the corporation received nothing at all puts it at $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. Rent of any kind, a deposit applied or kept, a lease-break payment, insurance for lost rent or a sale anywhere in that year means the corporation is not nil, and the return goes to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years the Property Took Nothing',
 'strip': [
   ('Rent Means Not Nil', 'Any rent in the year puts the corporation into a full return.'),
   ('A Kept Deposit Ends It', 'A forfeited deposit is income of the year it was kept.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.'),
 ],
 'chk_yes': [
   'No rent was received from any tenant for any part of the year',
   'No last month&rsquo;s rent was applied and no damage deposit was kept',
   'No payment was taken to release a tenant from a term early',
   'No insurance was received for rent the property did not earn',
   'No parking, storage or laundry money came in, and nothing was sold',
 ],
 'chk_no': [
   'Rent arrived for even one month, from even one unit',
   'A deposit held from an earlier tenancy was applied or forfeited',
   'A tenant paid to break a lease and leave early',
   'An insurer paid out for lost rental income',
   'Parking, storage or laundry was paid for, or the property was sold',
 ],
 'chk_both': [
   'The first tax year runs from incorporation, not from the first tenancy',
   'The property sits on Schedule 100 split between land and building',
   'Deposits still held on trust are a liability at the year end, not income yet',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
  ('The unit was empty the whole year while we renovated. Is the corporation nil?',
   'It can be, provided nothing at all came in. A full year of vacancy with no rent, no deposit applied and no insurance payout is a year with no revenue in it.'),
  ('We collected rent for two months and the tenant left. Nil for the rest?',
   'No. The tax year is the unit, not the month. Rent in any part of the year means the corporation is not nil for that year and the return belongs at gondaliyacpa.ca.'),
  ('A tenant broke the lease and we kept the deposit. The unit sat empty afterwards. Nil?',
   'No. Keeping the deposit is the corporation receiving money, so that tax year is not nil even though nobody lived there for most of it.'),
  ('We hold last month&rsquo;s rent from a tenancy that never started. Does holding it count?',
   'Not while it is genuinely held on trust: it sits as a liability on Schedule 100. It becomes income in the year it is applied to rent or kept.'),
  ('We paid property tax, insurance and mortgage interest all year with no rent. Is that a nil return?',
   'It is a year with revenue of nil and those costs shown against it. Expenses do not take a year out of nil, so this is the return these pages are about.'),
  ('The insurer paid us for rental income we lost in a flood. Does that end it?',
   'Yes. Insurance received for rent the property did not earn is money the corporation got that year, and the year is an ordinary return.'),
  ('Somebody paid to park in the driveway while the house was empty. Does that matter?',
   'It does. Parking, storage and laundry money are all the corporation being paid, and any of them puts the year out of nil.'),
  ('We bought the property in October and did not let it before the year end. First return?',
   'Yes. That stub year shows the purchase on the balance sheet, split between land and building, with the rental revenue line at nil and the closing costs and property tax against it. Schedule 24 rides along because it is a first return.'),
  ('We are selling the property and winding the company up. Do the empty years still matter?',
   'They do. A clearance certificate will not issue while returns are outstanding, so the vacant years get filed before the wind-up can finish.'),
  ('Three years went by empty with nothing filed. Can they be caught up?',
   'Yes. The practical point on a property company is that the building figure and any capital cost allowance position have to roll from one return into the next, so the vacant years are prepared in sequence rather than in isolation. Three empty years, $300.00 plus HST per tax year each.'),
 ],
 'fee': FEE,
 'overflow': OVER,
},

# ---------------------------------------------------------------- 5 of 5 ---
'investment-holding-corporations': {
 'name': 'Investment Holding Corporations',
 'plural': 'investment holding corporations',
 'short': 'investment holding corporation',
 'kw': 'investment holding corporation nil t2',
 'h1': 'Nil T2 Filing for Investment Holding Corporations',
 'title': 'Investment Holding Corporation Nil T2',
 'desc': 'A portfolio that paid a dividend, interest or a distribution is not nil. Why an unrealized gain is not income, and what a silent year costs to file.',
 'lede': 'A dividend credited, interest posted or a fund distribution received makes the year an ordinary return. Where the portfolio paid nothing and nothing was sold, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'When an Investment Holding Corporation Has a Nil Year, and When It Has Not',
 'intro': [
   'An investment holding corporation is not nil in any year its portfolio paid it something, and the thing that makes this harder than it sounds is that a security pays you without you doing anything. Nobody declares it, nobody signs for it and no invoice is raised. A dividend is credited on its record date, interest posts on a bond or a term deposit, a fund makes its year-end distribution, and the corporation has income in that year whether or not anyone looked at the account. A reinvested distribution is received just as much as one paid in cash; the reinvestment is what happened to it afterwards.',
   'A genuinely silent year does exist. A portfolio of non-dividend-paying equities, cash in a non-interest account, a position held through a year with no distribution and no disposition: none of that pays anything, and a corporation holding only that received nothing. The distinction that matters most on this page is between a gain on paper and a gain realized. A holding that doubled in value and was not sold produced no income at all. The year it is sold is the year the proceeds arrive. Where nothing was credited, posted, distributed or sold, the year is $300.00 plus HST per tax year.',
 ],
 'why_h': 'Why a Silent Investment Holding Corporation Files This Way',
 'why': [
   ('A Year With a Distribution Is Never Nil',
    'One dividend, one interest posting or one fund distribution anywhere in the tax year routes the whole year to a full return.'),
   ('A Portfolio Can Pay Nothing for Years',
    'Each silent year is $300.00 plus HST per tax year. Growth stocks held long term routinely distribute nothing at all.'),
   ('Statements Are Tested, Not the Valuation',
    'Every account statement is read for credits, postings, distributions and dispositions, because the balance going up proves nothing by itself.'),
   ('Filed Before the Portfolio Is Moved',
    'A broker transferring the account, an estate taking it over and a wind-up all read the corporation before anything moves.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves an Investment Holding Corporation',
 'notnil_text': [
   'The gap starts with how quiet this kind of company is. There are no employees, no customers, no suppliers and nothing that arrives in the post except an account statement that nobody has to act on. The portfolio was set up years ago and left alone, which was the whole point of it. Nothing in such a year announces that a corporation exists and has a year end, and the year closed on the date the registry holds regardless. The return fell due six months after that.',
   'It surfaces when the account has to move. A broker transferring a corporate account asks questions about the company. An executor taking over on a shareholder&rsquo;s death finds years of returns outstanding and cannot settle the estate. A wind-up needs a clearance certificate, which will not issue over unfiled years. Any of those can stall for months, and the Canada Revenue Agency may by then have demanded the returns and assessed the corporation on figures of its own.',
 ],
 'notnil_boxes': [
   ('A Credited Dividend Means the Year Is Not Nil',
    'Nobody has to act for a dividend to be received. It is income of the corporation in the year it was credited.'),
   ('A Paper Gain Is Not Income',
    'A holding that rose in value and was not sold produced nothing. The gain belongs to the year of the disposition, not to the years of the rise.'),
   ('A Reinvested Distribution Is Still Received',
    'A distribution put straight back into more units was received first. Reinvestment is what happened next, not whether it arrived.'),
   ('An Estate or a Wind-Up Needs a Clean Company',
    'Transferring the account, settling an estate and winding up all start with the filing history.'),
 ],
 'sched_h': 'Schedules an Investment Holding Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the portfolio at its cost rather than its market value, any shareholder loan owing either way, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Investment income at nil, with account and custody fees, the accounting fee and any annual return charge shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, which is the usual answer for an account nobody trades.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on this kind of company is often one person or one couple.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a company was formed to hold an account it did not fund until later.'),
   ('Schedule 7', 'Aggregate investment income', 'Where there is income',
    'The schedule the investment income would go on, which is exactly why a year with none still gets looked at before the return is called nil.'),
 ],
 'sched_boxes': [
   ('Cost, Not Market Value, Goes on the Balance Sheet',
    'The portfolio is carried at what the corporation paid. A year of rising prices does not change the figure or create income.'),
   ('A Disposition Is Not a Nil Year',
    'Selling a holding puts proceeds into the year the trade settled, whatever the gain or loss turned out to be.'),
   ('Foreign Holdings Can Carry Their Own Reporting',
    'A corporation holding property outside Canada may have a separate reporting obligation that is not part of a nil T2 and is not covered by this fee.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to an investment holding corporation whose portfolio paid nothing during the year. Reviewed 18 December 2026.',
 'proc_h': 'Filing the Years the Portfolio Paid Nothing',
 'proc_lede': 'Four steps, and the first one is reading the statements rather than the valuation.',
 'steps': [
   ('Read Every Statement for Credits and Postings',
    'Dividends, interest, fund distributions and reinvestments all count as received. One of them and the corporation is not nil for that year.'),
   ('Separate the Paper Gain From the Realized One',
    'A holding that rose and was not sold produced no income. A holding that was sold puts its proceeds into the year of the trade.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'What the portfolio paid out, not what it is now worth, decides the year:',
 'geo_h': 'Investment Holding Corporations Filed Across Canada',
 'svc_h': 'What an Investment Holding Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year the Portfolio Paid Nothing',
 'price_text': 'A year in which nothing was credited, posted, distributed or sold puts it at $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A dividend, interest, a distribution reinvested or paid, or any disposition anywhere in that year means the corporation is not nil, and the return goes to gondaliyacpa.ca at $350.00 plus HST per year. Reporting for property held outside Canada is not part of either fee.',
 'cta_h': 'File the Years the Account Sat Silent',
 'strip': [
   ('A Dividend Means Not Nil', 'Income credited in the year puts the corporation into a full return.'),
   ('A Paper Gain Is Not Income', 'A holding that rose and was not sold paid nothing.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.'),
 ],
 'chk_yes': [
   'No dividend was credited to the account in the year',
   'No interest posted on cash, a bond or a term deposit',
   'No fund or trust distribution was received, reinvested or paid',
   'No holding was sold, redeemed, called or otherwise disposed of',
   'No rent, royalty or other receipt reached the corporation',
 ],
 'chk_no': [
   'A dividend was credited, whether or not it was withdrawn',
   'Interest posted on cash or on a fixed-income holding',
   'A distribution was reinvested into more units of the same fund',
   'A holding was sold, redeemed or called during the year',
   'Any other money reached the corporation from any source',
 ],
 'chk_both': [
   'The first tax year runs from incorporation, not from the first purchase',
   'The portfolio is carried at cost on Schedule 100, never at market value',
   'A rise in value with no sale creates no income and no entry',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
  ('Our portfolio went up a lot last year but we sold nothing. Is that a nil year?',
   'It can be. A rise in value is not income. If nothing was credited, posted, distributed or sold inside the tax year, the corporation received nothing in it.'),
  ('A dividend was credited but we left it in the account. Does that still count?',
   'Yes. It was received when it was credited. Leaving it in the account is what happened to it afterwards, and the year is an ordinary return.'),
  ('Our fund distributions are reinvested automatically. We never see the money. Nil?',
   'No. A reinvested distribution was received first and then used to buy more units, so the year it was distributed is not nil.'),
  ('We hold only growth stocks that pay no dividend and we traded nothing. Nil?',
   'That is the case these pages are about. A portfolio that distributes nothing and is not traded produces no income, and the year has no revenue in it.'),
  ('A small amount of interest posted on the cash balance. Does that really end it?',
   'It does. There is no minimum. Interest posted in the year is investment income of that year, and the return belongs at gondaliyacpa.ca.'),
  ('We paid custody and account fees all year with no income. What does that look like?',
   'A year with investment income of nil and those fees shown against it on Schedule 125. Expenses never take a year out of nil.'),
  ('A holding was called away by the issuer. We did not choose to sell. Does that matter?',
   'Not for this test. A redemption or a call is a disposition, so proceeds reached the corporation and the year is an ordinary return.'),
  ('Some of the portfolio is held outside Canada. Is that covered by the fee?',
   'No. A corporation holding property outside Canada may have a separate reporting obligation. It is not part of a nil T2 and is not covered by either fee quoted here.'),
  ('We incorporated to hold an account and did not fund it until the next year. First return?',
   'Yes. A company whose only asset that year was an unfunded bank account still had a tax year, and it is a genuinely silent one because an empty account pays nothing. Schedule 24 rides along because it is a first return.'),
  ('A shareholder has died and the executor has found five unfiled years. Can they be caught up?',
   'Yes, and on a portfolio there is a reason to do it carefully rather than quickly: the cost of each holding has to be carried forward correctly through all five returns, because that is the figure any later disposition is measured against. The estate will also need the years filed before a clearance certificate can issue.'),
 ],
 'fee': FEE,
 'overflow': OVER,
},

}

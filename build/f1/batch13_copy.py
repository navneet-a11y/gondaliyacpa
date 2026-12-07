# -*- coding: utf-8 -*-
"""Family 1 batch 13: Appendix A verticals #72, #76, #74, #65 and #78.

WHY THESE FIVE, AND NOT THE NEXT FIVE APPENDIX A LINES.

Appendix A's next unbuilt lines are #2, #3, #5, #7, #8, #10 and #14, and all
seven are already covered by a live page under a variant slug: #2 by
real-estate-holding, #3 by inactive-trucking, #5 by shelf, #7 by
medicine-professional, #8 by dormant-it-consulting, #10 by closed-restaurant
and #14 by e-commerce. Writing them would publish seven near-duplicates and
push the 6(k) measure up for nothing.

Of the 173 Appendix A subjects not yet built, about 135 are state or ownership
prefixes over an industry (dormant-, inactive-, struck-off-, pre-revenue-,
post-sale-, wound-down-, seasonal-, paused-, shelf-, spousal-,
single-director-, two-shareholder-, numbered-, named-, federal-, provincial-,
non-resident-owned-, immigrant-founder-, student-founder-). Only about 33 are
genuinely new industries. This batch takes five of those 33, one per sector,
because batch 12 measured what clustering costs: ten pages written in one
sitting opened at 0.668 and needed three rewrite passes, and every failing
pair was new-against-new.

  #72  mining exploration   claims optioned or sold, and the renunciation
  #76  cannabis             an excise licence, stamps and a bulk transfer
  #74  farming              a program payment or crop insurance proceeds
  #65  towing               storage fees billed and a lien sale
  #78  solar installation   a holdback released and a net-metering credit

No two share a money mechanic, which is the thing the similarity measure
actually reads: claim proceeds, stamped product sold, program payments, lien
sale proceeds and a holdback settlement are five different sentences before
any of them is written.

THE FEE WORDING, AND WHY IT IS THE OLD ONE. These five say "$300.00 plus HST
per tax year", not the "plus applicable sales tax" form Navneet approved on
2026-11-12. The approved form was written first and then reverted, because an
F1 page is a duplicate of template 2682 and the six service cards in its
services grid are shared chrome that no op rewrites: they say "plus HST" on
all fifty live pages. A page whose body said one form while its own cards said
the other would be worse than a page that is consistently on the old form, and
the sales-tax ruling never swept into Family 1, so all fifty are already an
open item. The sweep is one job for the whole family, not five pages of it.

What this batch does leave behind is the mechanism: `fee` and `overflow` are
read by build_vertical.schema() and by geo_html(), both of which hardcoded the
old string before. When the family migrates, those two keys carry the Offer
description and the Quebec and Alberta sentence with them.
"""

FEE = '$300.00 plus HST per tax year'
OVER = '$350.00 plus HST per year'
REVIEWED = 'Reviewed 7 December 2026.'

BATCH13 = {

 # ---- #72 mining exploration ---------------------------------------------
 'mining-exploration-corporations': {
  'name': 'Mining Exploration Corporations',
  'short': 'mining exploration corporation',
  'plural': 'mining exploration corporations',
  'kw': 'mining exploration corporation nil t2',
  'title': 'Mining Exploration Nil T2 | Years Between Programs',
  'desc': 'A corporation holding mineral claims between drill programs still reaches a year end. Why optioning a claim ends a nil year, and what a quiet one costs.',
  'fee': FEE,
  'overflow': OVER,
  'h1': 'Nil T2 Filing for Mining Exploration Corporations',
  'lede': "Ground is held for years between programs. A year with no option payment, no sale of an interest and no credit received is $300.00 plus HST per tax year.",
  'intro_h': 'Nil T2 Filing for an Exploration Company Between Programs',
  'intro': [
   'Exploration runs in programs, not in years. A corporation stakes or buys claims, raises money, drills, and then holds the ground while it looks for the next financing. The holding years are the quiet ones: assessment work is filed with the province, claim maintenance fees are paid, and nothing is sold. The corporation still reaches a fiscal year end in each of those years and the T2 behind it is still due.',
   'What is easy to miss is that spending does not make a year active. A program funded out of money already raised is expenditure, not revenue, and a year can carry a drill program and still be a nil year for tax. What ends a nil year is money coming in: an option payment on a claim, a sale of an interest, a government exploration credit paid out, or interest earned on the float. A year with none of those is ' + FEE + '.',
  ],
  'notnil_h': 'Where an Unfiled Year Leaves an Exploration Corporation',
  'notnil_boxes': [
   ('Claims Held Still End a Year', 'The fiscal year end arrives whether the ground was drilled, mapped or left alone, and the return for that year is owed on its own date.'),
   ('An Option Payment Is Revenue', 'Money received for granting an option over a claim reaches the corporation in the year it is paid, and that year is not nil.'),
   ('Expenditure Does Not Make a Year Active', 'A drill program paid for out of treasury is spending. A year can hold a program and still report no revenue at all.'),
   ('Unfiled Years Block a Rollup', 'A vendor with returns outstanding slows every option, earn-in and amalgamation, because the other side reads the filings first.'),
  ],
  'notnil_text': [
    "Exploration companies keep the corporation alive through the quiet years because the claims, the assessment credits, the historic data and the loss carryforwards all sit inside it, and none of that survives letting the corporation lapse.",
    "Where nothing was optioned, sold or paid out, the year is $300.00 plus HST per tax year. Order matters more here than in most sectors: an option signed in November is commonly paid in the following fiscal year, so the earlier return has to be settled first."
  ],
  'sched_h': 'Schedules a Mining Exploration Corporation Files',
  'sched_rows': [
    [
      "Schedule 100",
      "Balance sheet information",
      "Yes",
      "Capitalised exploration costs, the claims themselves, whatever cash the last financing left, and the share capital that raised it."
    ],
    [
      "Schedule 125",
      "Income statement information",
      "Yes",
      "Nil at the revenue line, with an option payment, interest on the float or a cash credit entered in the year it arrived."
    ],
    [
      "Schedule 141",
      "Notes checklist",
      "Yes",
      "The compiler and the basis of preparation, which on an exploration file is usually unaudited."
    ],
    [
      "Schedule 50",
      "Shareholder information",
      "Yes",
      "Every holder of a tenth or more, which after two placements is sometimes nobody."
    ],
    [
      "Schedule 24",
      "First-time filer information",
      "First return",
      "Filed once, with the first T2 after incorporation."
    ],
    [
      "Schedule 8",
      "Capital cost allowance",
      "If equipment is owned",
      "Core racks, the field camp, sampling kit and the trucks, while the corporation still holds them."
    ]
  ],
  'sched_note': "Source: the T2 schedules the Canada Revenue Agency expects, read against an exploration company that held its ground and sold no interest in it during the year. Reviewed 7 December 2026.",
  'sched_boxes': [
   ('Assessment Work Is Not a Tax Filing', 'Work filed with a provincial mining recorder keeps the claims in good standing. It says nothing to the Canada Revenue Agency and does not stand in for the T2.'),
   ('Renounced Expenditure Leaves the Company', 'Exploration expenditure renounced to flow-through subscribers is no longer the corporation\'s to claim, and the pool it comes out of has to be tracked year by year.'),
   ('A Claim Written Off Is Still Reported', 'Letting ground lapse is a change to the balance sheet, so the year it happens in reports the write-off even where no money moved.'),
  ],
  'chk_yes': [
   'No claim or interest in a claim was sold',
   'No option, earn-in or royalty payment was received',
   'No government exploration credit was paid out to the corporation',
   'No interest or investment income reached the float',
   'No equipment, data or core was sold',
  ],
  'chk_no': [
   'An option or earn-in payment arrived',
   'A claim, lease or royalty was sold',
   'A refundable exploration credit was received in cash',
   'Interest was earned on money held from a financing',
   'Field equipment or a drill was sold or scrapped for value',
  ],
  'chk_both': [
    "Holding claims and drilling nothing still ends a year and still owes a return",
    "Capitalised exploration costs carry on the balance sheet from year to year",
    "A T183CORP is signed for each year before that year is transmitted",
    "Assessment work and claim fees answer to a provincial recorder, not to this return",
    "A clearance certificate comes before dissolution, and it reads the filing history"
  ],
  'why_h': 'Why Exploration Companies Use This Between Programs',
  'why': [
    [
      "For the Years Between Financings",
      "Ground held, data on the shelf, nobody drilling, and a market that will not fund the next program yet. Each of those years ends and each one owes a return."
    ],
    [
      "Spending Is Not Revenue",
      "A program paid for out of treasury leaves the income statement at nil, which is the part that surprises directors who assume a busy year cannot be a quiet one."
    ],
    [
      "A Holding Year Has One Price",
      "Nothing optioned, nothing sold and no credit received: $300.00 plus HST per tax year."
    ],
    [
      "The Year a Payment Lands Is Different",
      "An option payment or a refundable credit makes that year a revenue year, and gondaliyacpa.ca prepares it at $350.00 plus HST per year."
    ]
  ],
  'strip': [
    [
      "Claims Held, Year Ends",
      "The fiscal calendar sets the date, not the drill schedule."
    ],
    [
      "Earliest Year Leads",
      "An option signed late is usually paid in the year after."
    ],
    [
      "One Form, One Year",
      "Each T183CORP covers a single tax year and is signed on screen."
    ]
  ],
  'svc_h': 'What a Mining Exploration Corporation Commonly Needs Alongside',
  'proc_h': 'Filing a Year With No Claim Sold',
  'proc_lede': 'Four steps. The option and earn-in file is read before anything is priced.',
  'proc_note': 'A payment received, not a program run, is what breaks a quiet year:',
  'steps': [
    [
      "Read the Option and Earn-In File",
      "Every agreement over the ground is checked for a payment due or received in the year. A payment reaching the corporation is revenue of the year it was paid."
    ],
    [
      "Place the Claims and the Pools",
      "Capitalised costs stay on the balance sheet, ground allowed to lapse is written off, and renounced expenditure is tracked out of the pool."
    ],
    [
      "Build the Return",
      "Schedules 100, 125, 141 and 50 for the year, Schedule 8 where field equipment is owned, and Schedule 24 if this is the corporation's first T2."
    ],
    [
      "Sign Each Year and Send It",
      "A T183CORP for every year, signed online, transmitted by a registered EFILE electronic filer, with the CRA confirmation emailed inside 3 business days."
    ]
  ],
  'price_h': 'The Fee for a Year Holding Ground',
  'price_eyebrow': 'Flat Per Year',
  'price_text': 'A holding year is one price: ' + FEE + ', whatever the claim count and whatever was spent on the ground. The year an option payment, a sale or a cash credit lands is a revenue year, and that one is prepared by Gondaliya CPA Professional Corporation at gondaliyacpa.ca at ' + OVER + '. Stacked years are quoted the same way, one return at a time, oldest first.',
  'geo_h': 'Mining Exploration Corporations Filed Across Canada',
  'cta_h': 'File the Years Between Programs',
  'faq': [
   ('We drilled all year and sold nothing. Is that a nil year?',
    'For tax it can be. Drilling funded out of treasury is expenditure, and a year with no option payment, no sale and no credit received reports no revenue. The spending still goes on the return.'),
   ('We optioned a claim and received the first payment. Does that change it?',
    'Yes. The payment is revenue of the year it reached the corporation, so that year is prepared as a revenue year rather than at the nil fee.'),
   ('Our claims lapsed. Does the corporation still file?',
    'Yes, for every year it existed, including the year the ground went. Letting claims lapse is a write-off the return reports, not an end to the obligation.'),
   ('We filed assessment work with the province. Is that the return?',
    'No. Assessment work keeps the claims in good standing with a mining recorder. The T2 is a separate filing to the Canada Revenue Agency and neither one covers the other.'),
   ('What happens to the flow-through money we renounced?',
    'Expenditure renounced to subscribers is no longer available to the corporation, and the pool it came out of is tracked across years. The return reports the position whether or not the year was quiet.'),
   ('We earned interest on the money from our last raise. Is the year still nil?',
    'No. Interest earned on the float is income, so that year carries revenue however small the amount and is not priced at the nil fee.'),
   ('Three holding years were never filed. Where do we start?',
    'With the oldest, then forwards. Each year is its own return at ' + FEE + ', and the order matters because an option signed in one year is often paid in the next.'),
   ('Does an unfiled year hold up an earn-in?',
    'In practice yes. The other side reads the filing history before it commits money to the ground, and outstanding returns are the kind of thing that stalls a deal while they are fixed.'),
   ('Can we claim the drill program on a nil return?',
    'The expenditure is reported and carried in the corporation\'s pools. Nothing about a quiet year stops the costs being recorded; what the year lacks is revenue, not spending.'),
   ('What has to happen before the corporation can be wound up?',
    'The claims are transferred, lapsed or abandoned on the record, the pools are settled, every outstanding year is filed, and clearance is asked for last.'),
  ],
 },

 # ---- #76 cannabis -------------------------------------------------------
 'cannabis-corporations': {
  'name': 'Cannabis Corporations',
  'short': 'cannabis corporation',
  'plural': 'cannabis corporations',
  'kw': 'cannabis corporation nil t2',
  'title': 'Cannabis Nil T2 | Licence Held, Nothing Sold',
  'desc': 'A licence can be held through a year in which nothing was sold. What the excise account still expects, and what a quiet corporate year costs.',
  'fee': FEE,
  'overflow': OVER,
  'h1': 'Nil T2 Filing for Cannabis Corporations',
  'lede': "The licence outlasts the production run. Where nothing was sold, transferred for consideration or charged as a fee, the year costs $300.00 plus HST per tax year.",
  'intro_h': 'Nil T2 Filing for a Licensed Corporation That Sold Nothing',
  'intro': [
   'Licences outlast production. A corporation gets licensed, fits out a room, and then waits: for a supply agreement, for a buyer, for the capital to finish the build. Some years nothing leaves the building. The licence is still held, the security requirements still apply, and the corporation still arrives at a fiscal year end with a T2 due behind it.',
   'The account that confuses people is the excise one. An excise licence carries its own returns on its own schedule, and filing those says nothing about the corporate income tax return. Both can be outstanding at once, and usually are, because the person watching the excise calendar is rarely the person watching the year end. A corporate year with no sale, no bulk transfer and no other receipt is ' + FEE + '.',
  ],
  'notnil_h': 'Where an Unfiled Year Leaves a Cannabis Corporation',
  'notnil_boxes': [
   ('A Held Licence Still Ends a Year', 'The fiscal year end arrives whether a single gram moved or the room stood empty, and the corporate return for that year is owed.'),
   ('A Bulk Transfer Is a Sale', 'Product moved to another licence holder for consideration is revenue of the year it moved, even where no stamped package reached a consumer.'),
   ('Excise Returns Are Not the T2', 'An excise account files on its own cycle. Those filings do not reach the corporate income tax return and do not close a tax year.'),
   ('Unfiled Years Follow the Licence', 'Transferring or surrendering a licence puts the corporation under scrutiny, and outstanding returns are what turns that into a delay.'),
  ],
  'notnil_text': [
    "Operators hold the corporation through a year of no sales because the licence, the site, the security clearances and the build-out all belong to it, and starting that process again is a far larger problem than filing a quiet year.",
    "A year without a sale, a bulk transfer or a fee earned is $300.00 plus HST per tax year. Returns are taken from the earliest outstanding year, since a shipment made just before one year end is often invoiced after it."
  ],
  'sched_h': 'Schedules a Cannabis Corporation Files',
  'sched_rows': [
    [
      "Schedule 100",
      "Balance sheet information",
      "Yes",
      "Finished and in-process inventory, stamps bought and not applied, the fit-out, the equipment and the shares."
    ],
    [
      "Schedule 125",
      "Income statement information",
      "Yes",
      "A nil revenue line, with a sale, a bulk transfer or a tolling fee recorded against the year it was earned."
    ],
    [
      "Schedule 141",
      "Notes checklist",
      "Yes",
      "Who prepared the figures and on what basis, stated once for the year."
    ],
    [
      "Schedule 50",
      "Shareholder information",
      "Yes",
      "Holders at ten per cent or more, including any company inserted for the licence application."
    ],
    [
      "Schedule 24",
      "First-time filer information",
      "First return",
      "Attached to the corporation's first T2 only."
    ],
    [
      "Schedule 8",
      "Capital cost allowance",
      "If the fit-out is owned",
      "Lighting, benching, vaults, climate plant and the security system, for as long as they are held."
    ]
  ],
  'sched_note': "Source: the schedules a T2 carries, applied here to a licence holder whose room produced nothing that left the site for money. Reviewed 7 December 2026.",
  'sched_boxes': [
   ('Inventory Held Is Not Revenue', 'Product finished and sitting in the vault is an asset at the year end. It becomes revenue when it is sold, not when it is harvested or packaged.'),
   ('Destruction Is Reported, Not Sold', 'Product destroyed under the required records leaves the balance sheet without producing revenue, and the year it happens in still reports the write-down.'),
   ('Stamps Are an Asset Until Used', 'Excise stamps bought and not applied are held by the corporation, which is a balance sheet item the quiet year still reports.'),
  ],
  'chk_yes': [
   'Nothing was sold to a buyer or a retailer',
   'No bulk transfer went to another licence holder for consideration',
   'No service, testing or tolling fee was earned',
   'No equipment, genetics or inventory was sold',
   'No sublease or site fee was collected',
  ],
  'chk_no': [
   'Product was sold, wholesale or retail',
   'A bulk transfer was made for consideration',
   'A tolling, testing or packaging fee was earned',
   'Equipment, genetics or a tenancy produced a receipt',
   'A grant or insurance settlement was received',
  ],
  'chk_both': [
    "A licensed year with no sales still reaches its year end and still files",
    "Inventory in the vault and stamps on hand are both reported at the year end",
    "Every transmitted year has its own signed T183CORP behind it",
    "The excise account keeps its own due dates whatever the corporate year does",
    "Clearance is asked for after the outstanding years are in, not before"
  ],
  'why_h': 'Why Licence Holders Use This for a Year of No Sales',
  'why': [
    [
      "For the Year the Room Stood Empty",
      "Licensed, fitted out, waiting on a supply agreement and selling nothing. That year ends on its own date and owes its own return."
    ],
    [
      "Excise Filing Is Not Corporate Filing",
      "Two accounts, two calendars. Keeping the excise returns current does nothing for the corporate year, which is where the gap usually opens."
    ],
    [
      "No Sales Means One Figure",
      "Nothing sold, nothing transferred for money, no fee earned: $300.00 plus HST per tax year."
    ],
    [
      "A Sale Moves the Year Elsewhere",
      "Once product moves for consideration the year is a revenue year, prepared by gondaliyacpa.ca at $350.00 plus HST per year."
    ]
  ],
  'strip': [
    [
      "Licence Held, Year Ends",
      "A year end arrives whether or not the room ran."
    ],
    [
      "Two Accounts, Two Calendars",
      "An excise filing does not close a corporate year."
    ],
    [
      "Signed on Screen",
      "The T183CORP is signed in a browser, one for each year."
    ]
  ],
  'svc_h': 'What a Cannabis Corporation Commonly Needs Alongside',
  'proc_h': 'Filing a Year With Nothing Sold',
  'proc_lede': 'Four steps. Every movement out of the vault is accounted for before anything is priced.',
  'proc_note': 'Consideration received, not product moved, is what breaks a quiet year:',
  'steps': [
    [
      "Account for Every Movement Out",
      "Shipments, bulk transfers, samples and destructions are read against the records. A movement for consideration is revenue; a destruction is not."
    ],
    [
      "Value the Vault and the Fit-Out",
      "Inventory, unapplied stamps, equipment and leasehold improvements are placed at the year end, which is most of what a quiet year has to report."
    ],
    [
      "Assemble the Schedules",
      "The two GIFI schedules, the notes checklist and the shareholder list, with Schedule 8 for the owned fit-out and Schedule 24 on a first return."
    ],
    [
      "One Signature a Year, Then Transmission",
      "Each year is authorised on its own T183CORP and sent by a registered EFILE electronic filer. The CRA confirmation follows within 3 business days."
    ]
  ],
  'price_h': 'The Fee for a Year With No Sales',
  'price_eyebrow': 'Flat Per Year',
  'price_text': 'One price for a year without sales: ' + FEE + ', whatever the licence class and whatever the room cost to build. A year in which product moved for consideration is a revenue year and goes to Gondaliya CPA Professional Corporation at gondaliyacpa.ca at ' + OVER + '. Several quiet years are quoted at the same figure each, filed oldest first.',
  'geo_h': 'Cannabis Corporations Filed Across Canada',
  'cta_h': 'File the Years With Nothing Sold',
  'faq': [
   ('We hold a licence but sold nothing all year. Is the year nil?',
    'It can be. Holding a licence is not revenue, so a year with no sale, no bulk transfer and no fee earned reports nothing on the income statement. The return is still due.'),
   ('We moved product to another licence holder. Does that count?',
    'If consideration was involved, yes, and that year is a revenue year. Product moved without consideration is a records question rather than a revenue one.'),
   ('Our excise returns are up to date. Is the T2 covered?',
    'No. The excise account and the corporate income tax account are separate, with separate due dates. Being current on one says nothing about the other.'),
   ('We destroyed a crop. Does the year stay nil?',
    'Destruction removes inventory without creating revenue, so the year can still be a nil one for tax. The write-down is reported on the return.'),
   ('What about the stamps we bought and never used?',
    'They are an asset of the corporation at the year end and the balance sheet reports them, which is one of the few things a quiet year has to say.'),
   ('We earned a tolling fee for packaging someone else\'s product.',
    'That is revenue of the year it was earned, so the year is not nil however little product of your own moved.'),
   ('Four years went unfiled while we waited for capital. What now?',
    'Each year is filed on its own, oldest first, and a year with nothing sold in it is ' + FEE + '.'),
   ('Does an unfiled year affect a licence transfer?',
    'It can slow one. A buyer or a regulator looking at the corporation reads its filing history, and outstanding returns are the kind of thing that has to be cleared before anything completes.'),
   ('Is the fee higher because the sector is regulated?',
    'No. A year with no sales is the same ' + FEE + ' as any other quiet corporate year. What the sector changes is the records read before the return is prepared.'),
   ('What has to be done before the corporation can be closed?',
    'Inventory is sold or destroyed on the record, the excise account is settled and closed, every outstanding year is filed, and clearance comes last.'),
  ],
 },

 # ---- #74 farming --------------------------------------------------------
 'farming-corporations': {
  'name': 'Farming Corporations',
  'short': 'farming corporation',
  'plural': 'farming corporations',
  'kw': 'farming corporation nil t2',
  'title': 'Farming Nil T2 | The Year Nothing Was Harvested',
  'desc': 'A farm corporation that grew nothing still reaches a year end. Why a program payment or an insurance settlement ends a nil year, and what a quiet one costs.',
  'fee': FEE,
  'overflow': OVER,
  'h1': 'Nil T2 Filing for Farming Corporations',
  'lede': "Land rested, machinery parked, nothing planted. A season with no sale, no program payment and no rent received is $300.00 plus HST per tax year.",
  'intro_h': 'Nil T2 Filing for a Farm Corporation That Grew Nothing',
  'intro': [
   'Farm corporations go quiet in a particular way. The next generation is not ready, the operator retires or takes an off-farm job, and the land is share-cropped, custom-farmed or simply left. The corporation keeps the land, the quota and the machinery, reaches its fiscal year end on the usual date, and owes a T2 for that year like any other.',
   'The catch here is not the crop; it is everything that arrives without one. Program payments, crop insurance settlements, a fuel tax rebate and rent from land somebody else worked all reach the corporation in years when nothing was grown, and each one is revenue of the year it was received. A year with none of them, and no sale of grain, livestock, quota or machinery, is ' + FEE + '.',
  ],
  'notnil_h': 'Where an Unfiled Year Leaves a Farm Corporation',
  'notnil_boxes': [
   ('An Idle Season Still Ends a Year', 'The fiscal year end comes round whether a crop went in or the land sat, and the return for that year is owed on its own date.'),
   ('A Program Payment Is Revenue', 'Money paid under a farm program, or a crop insurance settlement, is income of the year it reached the corporation, however little was farmed.'),
   ('Rented-Out Land Earns Rent', 'Cash rent or a share of a crop from land somebody else worked is a receipt of the corporation, and it ends the nil year.'),
   ('Unfiled Years Block an Intergenerational Transfer', 'Rolling land or shares to the next generation runs on advice that assumes the returns exist, and missing years hold the whole thing up.'),
  ],
  'notnil_text': [
    "The corporation is kept through the idle years because the land, the quota, the machinery and often a lifetime of deferred gain sit inside it, and unwinding that costs far more than a quiet year's return.",
    "Nothing sold, nothing paid out under a program and no rent collected puts the season at $300.00 plus HST per tax year. The earliest unfiled season is prepared first, because grain standing in a bin at one year end becomes the next year's sale."
  ],
  'sched_h': 'Schedules a Farming Corporation Files',
  'sched_rows': [
    [
      "Schedule 100",
      "Balance sheet information",
      "Yes",
      "Land, quota, buildings, machinery, grain or livestock on hand, the shares and the shareholder accounts."
    ],
    [
      "Schedule 125",
      "Income statement information",
      "Yes",
      "Revenue reported at nil, with a program payment, a settlement, rent or a grain sale placed in its own year."
    ],
    [
      "Schedule 141",
      "Notes checklist",
      "Yes",
      "A statement of who put the figures together and on what footing."
    ],
    [
      "Schedule 50",
      "Shareholder information",
      "Yes",
      "Anyone at a tenth of the shares or more, which on a family farm is usually two generations."
    ],
    [
      "Schedule 24",
      "First-time filer information",
      "First return",
      "Goes with the first T2 the corporation ever files."
    ],
    [
      "Schedule 8",
      "Capital cost allowance",
      "If machinery is owned",
      "Tractors, the combine, bins, augers and the farm truck, claimed for as long as they are kept."
    ]
  ],
  'sched_note': "Source: the T2 schedule set, read against a farm corporation that put in no crop and sold nothing out of the bin during the year. Reviewed 7 December 2026.",
  'sched_boxes': [
   ('Grain in the Bin Is Inventory', 'A crop grown and held is an asset at the year end. It becomes revenue in the year it is sold, which is how a harvest and a nil year can fall in the same twelve months.'),
   ('A Deferred Cash Ticket Lands Later', 'A ticket deferred into the next year is income of that next year, so the year it is cashed is the year that stops being nil.'),
   ('Land Is Not Automatically a Rental', 'Land left fallow earns nothing. Land worked by somebody else under an agreement usually does, and the agreement decides which year the receipt falls in.'),
  ],
  'chk_yes': [
   'No crop, grain or livestock was sold',
   'No program payment or crop insurance settlement arrived',
   'No cash rent or crop share was received for the land',
   'No quota, land or machinery was sold',
   'No custom work or trucking was done for anybody else',
  ],
  'chk_no': [
   'Grain, oilseed or livestock was sold, including a deferred ticket cashed',
   'A farm program payment or insurance settlement was received',
   'Rent or a crop share came in from land somebody else worked',
   'Quota, land, a building or machinery was sold',
   'Custom seeding, spraying, combining or hauling was invoiced',
  ],
  'chk_both': [
    "A season with nothing planted still closes a year and still carries a T2",
    "Grain, livestock and quota on hand appear on the balance sheet each year",
    "One T183CORP is signed for each season before it is filed",
    "Program enrolment and quota administration keep their own deadlines",
    "The clearance certificate needed to wind up comes after the returns, not with them"
  ],
  'why_h': 'Why Farm Corporations Use This for an Idle Season',
  'why': [
    [
      "For the Year Nothing Went In",
      "Land rested or share-cropped, machinery parked in the shed, and a decision about the next generation still to be made. That year ends regardless."
    ],
    [
      "A Harvest Is Not Always a Revenue Year",
      "A crop grown and left in the bin is inventory, not income, so the busy season can be the quiet one on paper and the sale year the active one."
    ],
    [
      "A Season Off Is One Figure",
      "No grain sold, no program payment, no rent: $300.00 plus HST per tax year."
    ],
    [
      "A Receipt Puts the Year Elsewhere",
      "A payment, a settlement or rent makes the season a revenue year, and gondaliyacpa.ca prepares it at $350.00 plus HST per year."
    ]
  ],
  'strip': [
    [
      "Land Idle, Year Ends",
      "A fiscal year end does not wait for a crop."
    ],
    [
      "Earliest Season First",
      "Grain held at one year end is sold in the next."
    ],
    [
      "Signed Without Paper",
      "One T183CORP per season, signed through a secure screen."
    ]
  ],
  'svc_h': 'What a Farming Corporation Commonly Needs Alongside',
  'proc_h': 'Filing a Season With Nothing Grown',
  'proc_lede': 'Four steps. Program and insurance statements are read before anything is priced.',
  'proc_note': 'A payment received, not an acre worked, is what breaks a quiet year:',
  'steps': [
    [
      "Read the Statements, Not the Fields",
      "Program, insurance, rebate and rent statements for the year are gathered first. Any one of them turns an idle season into a revenue year."
    ],
    [
      "Count What Is Still in the Bin",
      "Grain, livestock, quota and machinery held at the year end go on the balance sheet, and a deferred ticket is placed in the year it will be cashed."
    ],
    [
      "Put the Schedules Together",
      "The balance sheet and income statement schedules with the notes checklist and shareholder list, Schedule 8 for owned machinery, Schedule 24 on a first return."
    ],
    [
      "Sign Season by Season",
      "Every season is authorised separately on a T183CORP and transmitted by a registered EFILE electronic filer, with confirmation from the CRA inside 3 business days."
    ]
  ],
  'price_h': 'The Fee for a Season With No Crop',
  'price_eyebrow': 'Flat Per Year',
  'price_text': 'An idle season is ' + FEE + ', whatever the acreage and whatever the machinery is worth. The year a program payment, an insurance settlement, rent or a grain sale arrives is a revenue year, and Gondaliya CPA Professional Corporation prepares that one at gondaliyacpa.ca at ' + OVER + '. A run of idle seasons is the same figure for each, filed in order from the oldest.',
  'geo_h': 'Farming Corporations Filed Across Canada',
  'cta_h': 'File the Seasons With No Crop',
  'faq': [
   ('We planted nothing this year. Does the corporation still file?',
    'Yes. The fiscal year ended on its usual date and the T2 for it is due whether or not an acre was worked.'),
   ('We grew a crop and left it in the bin. Is that a nil year?',
    'It can be. Grain held at the year end is inventory rather than income, so the revenue falls in the year the crop is sold.'),
   ('A program payment came in while the land sat idle.',
    'Then the year is not nil. A program payment is income of the year it reached the corporation, and that year is prepared as a revenue year.'),
   ('We rent the land to a neighbour. Does that matter?',
    'Yes. Cash rent or a crop share is a receipt of the corporation, so a year with rent in it is a revenue year rather than a quiet one.'),
   ('What about a crop insurance settlement?',
    'It is income of the year it was received, the same as a program payment, however poor the season that produced it.'),
   ('We deferred our cash tickets into next year.',
    'Then the income lands in that next year. Deferring is what can leave the current year nil and makes the following one active.'),
   ('The quota is still in the company but nothing is produced.',
    'Quota held is an asset the balance sheet reports. Holding it is not revenue, so the year can still be a quiet one.'),
   ('Five seasons were never filed. How is that priced?',
    'One return a season at ' + FEE + ' where nothing came in, filed oldest first so that each year opens with the right balances.'),
   ('We are rolling the farm to our daughter. Do the old years matter?',
    'They do. The planning rests on the corporation\'s filing history being complete, and outstanding years are usually the first thing that has to be fixed.'),
   ('What has to happen before the corporation can be wound up?',
    'Land, quota and machinery are dealt with, any program enrolment is closed, every outstanding year is filed, and the clearance certificate is asked for last.'),
  ],
 },

 # ---- #65 towing ---------------------------------------------------------
 'towing-corporations': {
  'name': 'Towing Corporations',
  'short': 'towing corporation',
  'plural': 'towing corporations',
  'kw': 'towing corporation nil t2',
  'title': 'Towing Nil T2 | Trucks Off the Road, Lot Still Full',
  'desc': 'A towing company off the road still owns a lot and a licence. Why a lien sale or storage billing ends a nil year, and what a year off the road costs.',
  'fee': FEE,
  'overflow': OVER,
  'h1': 'Nil T2 Filing for Towing Corporations',
  'lede': "Decks parked, rotation lost, vehicles nobody claimed still on the lot. A year with no call run, no storage billed and no sale is $300.00 plus HST per tax year.",
  'intro_h': 'Nil T2 Filing for a Towing Company Off the Road',
  'intro': [
   'Towing stops for ordinary reasons: a rotation contract is lost, insurance becomes unaffordable, a driver leaves and is not replaced. What stays is the yard, two or three decks on the lot and a handful of vehicles nobody came back for. The corporation reaches its year end on schedule, and the T2 for that year is due whether a single call was answered or not.',
   'The item that catches towing companies is the lot. Vehicles left behind accumulate storage charges, and the way those charges are eventually realised, by billing an insurer or by selling the vehicle under a lien, is a receipt of the corporation. A year in which no call was run, no storage was billed and no vehicle was sold is ' + FEE + '.',
  ],
  'notnil_h': 'Where an Unfiled Year Leaves a Towing Corporation',
  'notnil_boxes': [
   ('Parked Trucks Still End a Year', 'The year end arrives whether the decks ran every night or sat on the lot with the plates off, and the return is owed for that year.'),
   ('A Lien Sale Is a Disposal', 'Selling an abandoned vehicle to recover storage produces proceeds, and proceeds are revenue of the year the sale happened.'),
   ('Billed Storage Is Revenue', 'Storage charged to an insurer or an owner is income when it is billed, not when the vehicle first arrived on the lot.'),
   ('Unfiled Years Follow the Trucks', 'Selling the fleet or the yard puts the corporation in front of a buyer or a lender, and outstanding returns are what stalls it.'),
  ],
  'notnil_text': [
    "Operators keep the corporation because the yard lease, the municipal licence, the rotation history and the trucks themselves sit inside it, and rebuilding any of that after a wind-up is harder than carrying a quiet year.",
    "With no call invoiced, no storage recovered and nothing sold off the lot, the year is $300.00 plus HST per tax year. The earliest outstanding year goes first, because a vehicle sitting on the yard at one year end is usually sold in the next."
  ],
  'sched_h': 'Schedules a Towing Corporation Files',
  'sched_rows': [
    [
      "Schedule 100",
      "Balance sheet information",
      "Yes",
      "The decks and flatbeds, yard improvements, storage owed to the corporation, vehicles held pending a lien sale, and the shares."
    ],
    [
      "Schedule 125",
      "Income statement information",
      "Yes",
      "Revenue at nil, with a tow, a storage billing or a vehicle sale entered against the year it was earned."
    ],
    [
      "Schedule 141",
      "Notes checklist",
      "Yes",
      "The person who compiled the figures and the basis they used."
    ],
    [
      "Schedule 50",
      "Shareholder information",
      "Yes",
      "Shareholders at ten per cent or more, which on a towing company is usually the operator alone."
    ],
    [
      "Schedule 24",
      "First-time filer information",
      "First return",
      "One time only, with the corporation's opening T2."
    ],
    [
      "Schedule 8",
      "Capital cost allowance",
      "If the trucks are owned",
      "Decks, wheel-lifts, flatbeds, the yard fence and the office trailer, while they remain on the books."
    ]
  ],
  'sched_note': "Source: the schedules that accompany a T2, applied to a towing company whose trucks ran no calls for money in the year. Reviewed 7 December 2026.",
  'sched_boxes': [
   ('A Vehicle on the Lot Is Not Yours', 'An abandoned vehicle is held, not owned, until the lien process runs. What the balance sheet reports is the storage owed to the corporation, not the vehicle.'),
   ('Storage Accrues Before It Is Billed', 'Charges building up on a vehicle nobody has claimed are not revenue until they are billed or recovered, which is the distinction that keeps some years quiet.'),
   ('Plates Off Is Not Disposal', 'Taking a truck off the road leaves it on the books. It comes off when it is sold or scrapped, and that year reports the disposal.'),
  ],
  'chk_yes': [
   'No tow or roadside call was run for money',
   'No storage was billed to an owner or an insurer',
   'No vehicle was sold under a lien or for scrap',
   'No truck, deck or equipment was sold',
   'No yard space or parking was rented to anybody',
  ],
  'chk_no': [
   'A tow, recovery or roadside call was invoiced',
   'Storage was billed or recovered from an insurer',
   'An abandoned vehicle was sold or scrapped',
   'A deck, flatbed or wheel-lift was sold',
   'Yard space, parking or signage was rented out',
  ],
  'chk_both': [
    "A year with the decks parked still has a year end and still owes a return",
    "Trucks on the books and storage owed to the corporation are reported annually",
    "No year reaches the CRA without its own T183CORP signed first",
    "Municipal licensing and the lien notice period run to their own rules",
    "Winding up needs a clearance certificate, which needs the years filed"
  ],
  'why_h': 'Why Towing Companies Use This for a Year Off the Road',
  'why': [
    [
      "For the Year After the Rotation Went",
      "Contract gone, insurance lapsed, decks on the lot and a yard lease still running. The year ends on its own date all the same."
    ],
    [
      "Storage Owed Is Not Storage Earned",
      "Charges accruing on a vehicle nobody claimed sit as an amount owed to the corporation until they are billed, and that is what can keep a year quiet."
    ],
    [
      "A Parked Year Is One Price",
      "No calls, no storage billed, nothing sold: $300.00 plus HST per tax year."
    ],
    [
      "A Lien Sale Changes the Year",
      "Proceeds from a sale, or storage recovered from an insurer, make that year a revenue year, prepared at gondaliyacpa.ca for $350.00 plus HST per year."
    ]
  ],
  'strip': [
    [
      "Decks Parked, Year Ends",
      "The year end owes nothing to the dispatch log."
    ],
    [
      "Oldest Year Out First",
      "A vehicle held at one year end is sold in the next."
    ],
    [
      "Signed From the Yard",
      "A T183CORP a year, signed on a phone or a laptop."
    ]
  ],
  'svc_h': 'What a Towing Corporation Commonly Needs Alongside',
  'proc_h': 'Filing a Year With No Calls Run',
  'proc_lede': 'Four steps. The lot is reconciled before anything is priced.',
  'proc_note': 'Money billed or recovered, not a vehicle held, is what breaks a quiet year:',
  'steps': [
    [
      "Reconcile the Lot",
      "Every vehicle on the yard is listed against its storage record and its lien status. A sale or a billing inside the year makes that year a revenue year."
    ],
    [
      "Settle the Fleet Position",
      "Trucks held, trucks sold and trucks scrapped are separated, and storage owed to the corporation is placed on the balance sheet."
    ],
    [
      "Draft the Schedules",
      "Schedules 100 and 125 with the notes checklist and the shareholder list, Schedule 8 for owned trucks, and Schedule 24 where it is the first return."
    ],
    [
      "Sign Each Parked Year",
      "One T183CORP for each year, signed electronically, then transmitted by a registered EFILE electronic filer. Confirmation from the CRA arrives in 3 business days."
    ]
  ],
  'price_h': 'The Fee for a Year With the Decks Parked',
  'price_eyebrow': 'Flat Per Year',
  'price_text': 'A year off the road costs ' + FEE + ', whatever the fleet size and whatever is sitting on the lot. The year storage is billed, a lien sale completes or a truck is sold is a revenue year, and that one is prepared by Gondaliya CPA Professional Corporation at gondaliyacpa.ca at ' + OVER + '. Several parked years are priced one at a time, oldest first.',
  'geo_h': 'Towing Corporations Filed Across Canada',
  'cta_h': 'File the Years Off the Road',
  'faq': [
   ('The trucks have been parked for two years. Do we still file?',
    'Yes, one return for each of those years. The corporation existed through both and each year end brought its own T2.'),
   ('There are cars on our lot we never got paid for. Is the year nil?',
    'It can be. Storage accruing on an unclaimed vehicle is an amount owed to the corporation, and the year stays quiet until something is billed or sold.'),
   ('We sold an abandoned vehicle under a lien.',
    'Then that year is a revenue year. The proceeds are income of the year the sale completed, whatever they were used to recover.'),
   ('An insurer paid out our storage bill.',
    'That payment is revenue of the year it was billed or received, so the year it falls in is not a nil year.'),
   ('We took the plates off and insured the trucks for storage only.',
    'The trucks stay on the balance sheet. Taking them off the road changes the cost of running them, not whether the corporation reports them.'),
   ('Our municipal licence lapsed. Does that end the filing?',
    'No. A lapsed licence stops the work, not the corporation, and the corporation files for every year it exists.'),
   ('We scrapped a deck for metal value.',
    'That is a disposal with proceeds, so the year it happened in carries revenue and is not priced at the nil fee.'),
   ('Three years are behind. What is the order?',
    'Oldest first, each at ' + FEE + ' where no money came in, so the balances carry forward correctly into the next one.'),
   ('Does an unfiled year stop us selling the yard?',
    'It can hold it up. A buyer or a lender reviewing the corporation asks for the filing history, and missing years get dealt with before the deal closes.'),
   ('What has to be done before the company can be closed?',
    'The lot is cleared and the liens are completed, the trucks are sold or transferred, every outstanding year is filed, and clearance is the last step.'),
  ],
 },

 # ---- #78 solar installation ---------------------------------------------
 'solar-installation-corporations': {
  'name': 'Solar Installation Corporations',
  'short': 'solar installation corporation',
  'plural': 'solar installation corporations',
  'kw': 'solar installation corporation nil t2',
  'title': 'Solar Installation Nil T2 | After the Last Array',
  'desc': 'An installer with no jobs booked still reaches a year end. Why a released holdback or a warranty claim ends a nil year, and what a quiet year costs.',
  'fee': FEE,
  'overflow': OVER,
  'h1': 'Nil T2 Filing for Solar Installation Corporations',
  'lede': "No arrays booked, the van still owned, the workmanship warranties still running. A year with no holdback, claim or sale is $300.00 plus HST per tax year.",
  'intro_h': 'Nil T2 Filing for an Installer With No Jobs Booked',
  'intro': [
   'Installers go quiet when the incentive programs turn over. A rebate closes, the pipeline empties, the crew moves to another trade, and what remains is a corporation holding a van, racking stock and a workmanship warranty on every array it ever put up. The year end arrives on the usual date and the T2 for that year is due whether or not a panel was lifted.',
   'Two things commonly end a quiet year here, and neither is a new job. The first is a holdback on a finished project being released months or years after commissioning. The second is anything settled against the warranty file: an insurer, a manufacturer or a customer paying or recovering money on an old array. A year with no holdback released, no claim settled and nothing sold is ' + FEE + '.',
  ],
  'notnil_h': 'Where an Unfiled Year Leaves a Solar Installation Corporation',
  'notnil_boxes': [
   ('An Empty Pipeline Still Ends a Year', 'The fiscal year end comes whether the crew installed forty arrays or none, and the return for that year is owed on its own date.'),
   ('A Released Holdback Is Revenue', 'Money retained on a finished job and paid out later is income of the year it is released, not of the year the array was commissioned.'),
   ('Warranty Work Outlives the Company\'s Activity', 'A workmanship warranty runs for years after the last job, and anything recovered or paid under it belongs to a year the corporation must still file.'),
   ('Unfiled Years Follow the Warranty', 'A customer, an insurer or a manufacturer dealing with an old array deals with the corporation, and its filing position is part of that conversation.'),
  ],
  'notnil_text': [
    "Installers keep the corporation because the warranty obligations, the electrical licence, the manufacturer accreditations and the completed-project history all sit inside it, and none of those transfer to a new company.",
    "No retention released, nothing settled under the warranty file and nothing sold leaves the year at $300.00 plus HST per tax year. Years are worked from the oldest, because a holdback that falls due near one year end is generally paid in the next."
  ],
  'sched_h': 'Schedules a Solar Installation Corporation Files',
  'sched_rows': [
    [
      "Schedule 100",
      "Balance sheet information",
      "Yes",
      "Holdbacks still receivable on finished arrays, panel and inverter stock, the van and tooling, and the shares."
    ],
    [
      "Schedule 125",
      "Income statement information",
      "Yes",
      "A nil revenue line, with a released holdback, a settled claim or a stock sale shown in the year it was received."
    ],
    [
      "Schedule 141",
      "Notes checklist",
      "Yes",
      "Who compiled the statements, and the basis on which they were prepared."
    ],
    [
      "Schedule 50",
      "Shareholder information",
      "Yes",
      "Holders of a tenth or more of the shares, often the two trades who started the company."
    ],
    [
      "Schedule 24",
      "First-time filer information",
      "First return",
      "Included with the first T2 and never again."
    ],
    [
      "Schedule 8",
      "Capital cost allowance",
      "If the kit is owned",
      "The van, lifts, ladders, meters and racking tools, claimed while the corporation holds them."
    ]
  ],
  'sched_note': "Source: the schedule set a T2 carries, applied to an installer that booked no work and released no retention during the year. Reviewed 7 December 2026.",
  'sched_boxes': [
   ('A Holdback Is Receivable, Then Revenue', 'Retained money is reported as owed to the corporation at each year end and becomes revenue in the year it is actually released.'),
   ('A Warranty Reserve Is Not a Receipt', 'Money set aside against future warranty work is an obligation of the corporation, not income, and it does not make a quiet year active.'),
   ('Stock Left on the Shelf Is Inventory', 'Panels, racking and inverters bought for a job that never ran sit as inventory until they are used or sold.'),
  ],
  'chk_yes': [
   'No array was installed, commissioned or serviced for money',
   'No holdback or retention was released to the corporation',
   'No warranty, insurance or manufacturer claim was settled in its favour',
   'No panels, inverters or racking stock were sold',
   'No van, lift or tooling was sold',
  ],
  'chk_no': [
   'An installation, service call or commissioning was invoiced',
   'A holdback or retention on a finished job was released',
   'A warranty or insurance claim was settled in the corporation\'s favour',
   'Surplus panels, inverters or racking were sold',
   'The van, a lift or tooling was sold',
  ],
  'chk_both': [
    "A year with an empty pipeline still ends and still requires a return",
    "Outstanding holdbacks and leftover stock are both reported at the year end",
    "Each year is authorised on its own T183CORP before it is sent",
    "Electrical licensing and the warranty terms run on calendars of their own",
    "Dissolution follows the clearance certificate, which follows the filings"
  ],
  'why_h': 'Why Installers Use This for a Year With No Jobs',
  'why': [
    [
      "For the Year the Pipeline Emptied",
      "Incentive closed, crew dispersed, van in the driveway and warranties still live on every array already up. That year ends anyway."
    ],
    [
      "Retention Is This Year's Money",
      "A holdback released now is income now, which is why a company that finished its last array two years ago can still have a revenue year ahead of it."
    ],
    [
      "A Year Without Work Is One Price",
      "No retention released, no claim settled, nothing sold: $300.00 plus HST per tax year."
    ],
    [
      "A Settlement Reclassifies the Year",
      "A released holdback or a warranty settlement makes the year a revenue year, which gondaliyacpa.ca prepares at $350.00 plus HST per year."
    ]
  ],
  'strip': [
    [
      "Pipeline Empty, Year Ends",
      "The year end does not wait for the next incentive."
    ],
    [
      "Oldest Year Opens",
      "A holdback due at one year end is paid in the next."
    ],
    [
      "No Printer Needed",
      "Each year's T183CORP is signed through a secure portal."
    ]
  ],
  'svc_h': 'What a Solar Installation Corporation Commonly Needs Alongside',
  'proc_h': 'Filing a Year With No Arrays Installed',
  'proc_lede': 'Four steps. The holdback and warranty file is read before anything is priced.',
  'proc_note': 'Money released or settled, not a job finished, is what breaks a quiet year:',
  'steps': [
    [
      "Read the Holdback and Warranty File",
      "Every finished project is checked for retention released and for a claim settled in the year. Either one makes that year a revenue year."
    ],
    [
      "Place the Stock and the Receivables",
      "Panels and racking left over are inventory, holdbacks still outstanding are reported as owed, and the van and tooling stay on the books."
    ],
    [
      "Compile the Return",
      "The balance sheet and income statement schedules, the notes checklist and the shareholder list, Schedule 8 for owned kit, Schedule 24 on a first return."
    ],
    [
      "Sign and Transmit Each Year",
      "A T183CORP per tax year, signed online and filed by a registered EFILE electronic filer, with the CRA confirmation emailed within 3 business days."
    ]
  ],
  'price_h': 'The Fee for a Year With No Installations',
  'price_eyebrow': 'Flat Per Year',
  'price_text': 'A year with no work booked is ' + FEE + ', whatever the warranty list looks like and whatever stock is on the shelf. The year a holdback is released, a claim is settled or stock is sold is a revenue year, prepared by Gondaliya CPA Professional Corporation at gondaliyacpa.ca at ' + OVER + '. Quiet years stacked behind each other are each the same figure, taken in order.',
  'geo_h': 'Solar Installation Corporations Filed Across Canada',
  'cta_h': 'File the Years With No Arrays Installed',
  'faq': [
   ('We booked no installations all year. Does the corporation file?',
    'Yes. The year ended on its usual date and the return for it is due, whether the crew worked or the van sat still.'),
   ('A holdback from our last job was released this year.',
    'Then this year is a revenue year. Retention is income of the year it is released, not of the year the array was commissioned.'),
   ('Our warranties are still running. Does that make the year active?',
    'Not by itself. A live warranty is an obligation of the corporation. What changes a year is money settled under it, in either direction.'),
   ('We have panels left over from a cancelled job.',
    'They are inventory at the year end. Holding them is not revenue; selling them is, and the sale falls in the year it happens.'),
   ('A manufacturer paid us for a failed inverter.',
    'That settlement is a receipt of the corporation, so the year it was received is not a nil year.'),
   ('The crew all went to another trade. Is the corporation finished?',
    'Not until it is wound up or dissolved. Until then it reaches a year end annually and owes a return for each one.'),
   ('Can we file the quiet years and leave the holdback year?',
    'Every year is filed, and the order matters. The quiet years go in oldest first and the year the holdback landed is prepared as the revenue year it is.'),
   ('Two years are unfiled. What is the cost?',
    'Each quiet year is ' + FEE + ', so two of them are two returns at that figure, filed oldest first.'),
   ('Does an unfiled year matter if we never trade again?',
    'It does. The obligation does not expire with the activity, and the years have to be filed before a clearance certificate can be asked for.'),
   ('What has to happen before the corporation can be dissolved?',
    'Holdbacks are collected or written off, warranty obligations are dealt with, stock and the van are sold or transferred, outstanding years are filed, and clearance comes last.'),
  ],
 },

}

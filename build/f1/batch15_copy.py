# -*- coding: utf-8 -*-
"""Family 1 batch 15: five Appendix A industries with no live counterpart.

WHY THESE FIVE. Of the 215 Appendix A F1 tokens, 164 were unbuilt when this
batch was written and roughly 100 of those are state or ownership prefixes
(dormant-, struck-off-, numbered-, wound-down-, paused-, immigrant-founder-,
student-founder- and the rest) sitting on top of a subject that is already
live. Those are not new subjects and they are held back deliberately. These
five are subjects, and each one is a trade the live sixty does not cover:

  auto-repair        #64   a shop with equipment and other people's vehicles
  equipment-rental   #67   a fleet that earns only when it goes out
  security-guard     #68   a licensed agency that bills for hours, not goods
  fishing            #77   a licence and a vessel, where the licence can earn
  veterinary         #48   a professional corporation with a dispensary

Checked against the nearest live sibling in each case:

  auto-repair       vs towing, which is about lots, liens and storage
  equipment-rental  vs moving, which sells labour and uses its own trucks
  security-guard    vs staffing-agency, which places people with an employer
  fishing           vs farming, which grows a crop it owns outright
  veterinary        vs dental-professional and medicine-professional, which
                    treat people and have no boarding or dispensary revenue

RULE 8 ON THE RENTAL PAGE. equipment-rental is a rental business, so the page
says in the lede, the not-nil boxes, the checklist and the FAQ that a
corporation which received rent of any kind in the year is not nil. The rule
is written for holding, rental and investment corporations and the plain
reading covers a corporation that rents out machines, so it is carried in
full rather than argued around.

THE FEE WORDING. As batches 13 and 14: "$300.00 plus HST per tax year", the
family form, because the six service cards in template 2682's services grid
are shared chrome no op rewrites and they say "plus HST" on all sixty live
pages. The 'fee' and 'overflow' keys stay the migration's mechanism.

WHAT ENDS A NIL YEAR, PER PAGE. The nil test is the same everywhere and the
receipts that break it are not, which is what keeps these pages apart:

  auto-repair       one repair invoiced, a vehicle sold, scrap or core returns
  equipment-rental  one machine rented out, a unit sold, an insurance payout
  security-guard    one shift billed, a retainer, a subcontract to an agency
  fishing           a landing sold, the licence or quota leased to an operator
  veterinary        one consultation billed, dispensing income, boarding fees
"""

FEE = '$300.00 plus HST per tax year'
OVER = '$350.00 plus HST per year'
REVIEWED = 'Reviewed 8 December 2026.'

BATCH15 = {}

BATCH15['auto-repair-corporations'] = {
    'name': 'Auto Repair Corporations',
    'short': 'auto repair corporation',
    'plural': 'auto repair corporations',
    'kw': 'auto repair corporation nil t2',
    'title': 'Nil T2 Filing for Auto Repair Corporations',
    'desc': 'A repair shop can stand through a year with the hoists down and '
            'the bay empty. Why one invoice or one sold vehicle ends a nil '
            'year, and what a quiet one costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Auto Repair Corporations',
    'lede': 'The hoists stay bolted down whether or not a car comes in. Where '
            'no job was invoiced, no vehicle was sold and no scrap left the '
            'yard, the year costs ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Repair Shop That Took No Work In',
    'intro': [
        'A repair corporation can go a full fiscal year without turning a '
        'wrench. The licensed technician takes a salaried job somewhere else '
        'and the shop waits for them. A lease runs to its end date with the '
        'bay already cleared. An owner is ill, or recovering, or simply '
        'deciding whether to carry on, and the corporation sits behind a '
        'closed roller door with the compressor switched off.',
        'The equipment does not leave when the work stops. Hoists, a brake '
        'lathe, an alignment rack, a scan tool and whatever parts were on the '
        'shelf at the last count are all still owned by the corporation and '
        'all still reported at each year end. What decides whether the year '
        'is nil is narrower than that: whether anything was invoiced, sold or '
        'charged for. One repair order closed out, one vehicle sold off the '
        'yard, one bin of scrap weighed in, and the year has revenue in it.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves an Auto Repair Corporation',
    'notnil_boxes': [
        ('A Closed Bay Still Reaches a Year End',
         'The fiscal year end arrives on its own date whether or not a single '
         'vehicle came through the door, and the return is owed for it.'),
        ('Scrap and Cores Are Sales',
         'Weighing in a bin of scrap steel or returning cores for credit puts '
         'money into the corporation, and the year it happened is not nil.'),
        ('A Vehicle Sold Off the Yard Counts',
         'Selling a customer vehicle left behind, or a shop truck nobody '
         'needs any more, is a disposal that has to be reported.'),
        ('Insurers and Landlords Check the Filings',
         'Renewing shop insurance, taking a new lease or adding a franchised '
         'parts account all start with somebody reading the filing history.'),
    ],
    'notnil_text': [
        'The year with no work in it is the easiest one to let slide, because '
        'nothing about a dark shop generates paper. No repair orders print, '
        'no parts invoices arrive, no technician is paid. The corporation is '
        'still incorporated throughout, so the year still ends and the return '
        'is still due six months later, on a company that gave nobody a '
        'reason to remember the date.',
        'What usually brings it back is the attempt to restart. A supplier '
        'wants to reopen a parts account, an insurer wants financial '
        'statements before it will write the policy, or a buyer for the shop '
        'asks what the company has filed. Each of those turns the skipped '
        'years into work that has to be done in order before the shop can '
        'open again, usually with somebody waiting on the answer.',
    ],
    'sched_h': 'Schedules an Auto Repair Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'The hoists, the diagnostic equipment, whatever parts stock was on '
         'the shelf at the year end, any loan from the shareholder, and the '
         'shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any invoiced repair, scrap receipt or vehicle '
         'sale entered against the year it actually fell in.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and that no audit or review was '
         'performed, which is the usual position for an owner-run shop.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more, which '
         'covers the owner-technician and the two-partner shop alike.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which catches a shop '
         'incorporated for a lease that never opened.'),
        ('Schedule 8', 'Capital cost allowance', 'Usually',
         'Filed wherever the equipment is still owned. A hoist does not stop '
         'being depreciable property because nobody raised it this year.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'repair corporation that invoiced no work in the year. '
                  + REVIEWED,
    'sched_boxes': [
        ('Parts Stock Is Inventory, Not a Deduction',
         'Filters, pads and fluids sitting on the shelf are an asset at the '
         'year end. They reduce nothing until they are sold or written off, '
         'and they carry from one quiet year into the next.'),
        ('A Customer Vehicle Is Not Yours Until It Is',
         'A car abandoned in the lot belongs to its owner until the process '
         'for selling it is complete. When that sale happens, the proceeds '
         'reach the corporation and the year stops being nil.'),
        ('The Equipment Keeps Depreciating on Paper',
         'Capital cost allowance is claimed on the hoists and the scan tool '
         'in a year with no revenue only where it is useful to claim it; the '
         'property is reported either way.'),
    ],
    'chk_yes': [
        'No repair order was invoiced to anybody',
        'No vehicle was sold, including one left behind by a customer',
        'No scrap, core or parts return produced a credit or a payment',
        'No tool, hoist or shop vehicle was sold or traded in',
        'No storage, towing or diagnostic fee was charged',
    ],
    'chk_no': [
        'Any job at all was invoiced, however small',
        'A vehicle was sold off the lot or the yard',
        'Scrap steel, cores or surplus parts were sold back',
        'Equipment or a shop truck changed hands for money',
        'The bay or the lot was sublet to another trade',
    ],
    'chk_both': [
        'A year with the door shut still ends and still owes a return',
        'The hoists and the shop equipment are reported at every year end',
        'Parts stock stays on the balance sheet until it is sold or scrapped',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so the equipment figures carry forward',
    ],
    'why_h': 'Why Repair Shops File a Quiet Year This Way',
    'why': [
        ('Built for the Year the Bay Was Empty',
         'The service assumes a shop that invoiced nothing. There is no '
         'discovery call and no engagement letter for a return reporting a '
         'hoist and a shelf of filters.'),
        ('A Shop Can Be Dark for Years',
         'Each quiet year costs ' + FEE + ' and nothing else, which is the '
         'ordinary case for a shop waiting on a technician or a lease.'),
        ('The Nil Test Comes Before the Invoice',
         'The year is checked against invoiced work, vehicle sales and scrap '
         'receipts first. A year with any of them is sent to the right '
         'service rather than filed as nil.'),
        ('Filed So the Doors Can Open Again',
         'Parts accounts, shop insurance and a new lease are all easier to '
         'get with the corporation current than with four years missing.'),
    ],
    'strip': [
        ('No Work In, Still a Year',
         'The year end does not ask whether a car came in.'),
        ('Equipment Still Reported',
         'Owned property appears at every year end, idle or not.'),
        ('One Form Per Year',
         'A T183CORP for each tax year, signed in a browser.'),
    ],
    'svc_h': 'What an Auto Repair Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years the Shop Stayed Shut',
    'proc_lede': 'Four steps. Everything that came into the shop is checked '
                 'before a year is called nil.',
    'proc_note': 'Money in, not hours worked, is what ends a quiet year:',
    'steps': [
        ('List What the Shop Still Owns',
         'Hoists, diagnostic equipment, hand tools of any value, the parts on '
         'the shelf and any shop vehicle are listed. That list is the balance '
         'sheet for every year that follows.'),
        ('Account for Anything That Was Sold',
         'Scrap weigh-ins, core returns, a vehicle sold off the lot and any '
         'tool sold privately are matched to the year they fell in. One of '
         'them makes that year a revenue year.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which on a shop incorporated years ago is often not the date '
         'the owner has in mind.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With the Bay Empty',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which the shop invoiced nothing is ' + FEE +
                  ', whatever the equipment on the floor is worth. That '
                  'covers the T2, the GIFI schedules, Schedule 50, Schedule '
                  '24 on a first return, Schedule 8 for the hoists and tools, '
                  'CPA review and electronic filing. A year with an invoice, '
                  'a vehicle sale or a scrap receipt in it is not nil and '
                  'moves to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Auto Repair Corporations Filed Across Canada',
    'cta_h': 'File the Years the Shop Was Closed',
    'faq': [
        ('The shop was shut all year while I worked elsewhere. Do we file?',
         'Yes. The corporation existed through the year and reached its year '
         'end, so the return is owed. Where you were employed in the meantime '
         'is a matter for your personal return, not the corporate one.'),
        ('We weighed in a bin of scrap. Does that break the nil year?',
         'It does. The scrap yard paid the corporation, so the year has '
         'revenue in it and is a full T2 rather than a nil return.'),
        ('A customer left a car and never came back. We sold it. What then?',
         'The proceeds reached the corporation, so that year is not nil. The '
         'process for disposing of a vehicle left behind is set provincially '
         'and is separate from how the sale is reported.'),
        ('Can we claim capital cost allowance on the hoists in a nil year?',
         'Capital cost allowance is optional in any year, and claiming it in '
         'a year with no revenue usually just reduces a pool you would rather '
         'keep. The equipment is reported on the schedules either way.'),
        ('Is the parts inventory on the shelf an expense?',
         'Not while it is on the shelf. Unsold stock is an asset at the year '
         'end and stays on the balance sheet. It affects the figures when it '
         'is sold, used on a job or written off.'),
        ('We sublet two bays to a detailer for the summer. Is the year nil?',
         'No. Rent received by the corporation is income, so the year it was '
         'received is a full return.'),
        ('How is this different from a towing corporation?',
         'A towing company earns from moving and storing vehicles and files '
         'around liens and storage charges. A repair shop earns from labour '
         'and parts, so the receipts that end its nil year are invoices, '
         'scrap and vehicle sales instead.'),
        ('The shop has been dark since 2021. Can all of it be caught up?',
         'Yes, every outstanding year at once. They are prepared in sequence '
         'because the equipment and parts figures at the end of one year are '
         'the opening figures of the next.'),
        ('Do we sign something for each year or once for all of them?',
         'A T183CORP belongs to a single tax year, so a shop catching up four '
         'years signs four of them. All four can be signed in one sitting in '
         'a browser.'),
        ('We are selling the equipment and closing. What order does that go in?',
         'The equipment sale falls in the year it happens and makes that year '
         'a full return. Every earlier year is filed first, and a clearance '
         'certificate is requested after all of them are in.'),
    ],
}

BATCH15['equipment-rental-corporations'] = {
    'name': 'Equipment Rental Corporations',
    'short': 'equipment rental corporation',
    'plural': 'equipment rental corporations',
    'kw': 'equipment rental corporation nil t2',
    'title': 'Nil T2 Filing for Equipment Rental Corporations',
    'desc': 'A rental corporation that collected rent in the year is not nil. '
            'Where the fleet never left the yard, the year is, and this is '
            'what it costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Equipment Rental Corporations',
    'lede': 'Rent received of any kind makes the year a full return. Where '
            'not one machine went out and nothing was sold, the year is nil '
            'and costs ' + FEE + '.',
    'intro_h': 'When a Rental Corporation Has a Nil Year, and When It Has Not',
    'intro': [
        'Start with the part that is not negotiable. A corporation that '
        'rented anything out during the tax year is not nil. Rent is income '
        'the moment it is earned, so a single skid-steer that went out for a '
        'weekend, a generator on a monthly hire, or a trailer parked on '
        'somebody else’s site for a fee all put the year beyond this '
        'service. The same is true of a machine sold, an insurance '
        'settlement on one that was wrecked, and a fee charged for '
        'delivering or operating a unit.',
        'A rental corporation can still have a genuinely empty year, and the '
        'usual reasons are concrete. The fleet is sitting in a compound while '
        'the owner decides whether to carry on. A contract with the one '
        'customer that kept the yard busy ended and nothing replaced it. The '
        'machines were bought, the corporation was set up around them, and '
        'the first hire has not happened yet. In a year like that nothing was '
        'earned, and what the return reports is a fleet, not a trade.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves an Equipment Rental Corporation',
    'notnil_boxes': [
        ('Any Rent at All Makes the Year a Full Return',
         'One machine out for one weekend is rental income. There is no '
         'minimum below which a rental corporation stays nil.'),
        ('A Parked Fleet Still Reaches a Year End',
         'The year ends on its own date with the machines in the compound, '
         'and the return is owed for that year.'),
        ('Selling a Unit Is a Disposal to Report',
         'A machine sold out of the fleet is a disposition against its '
         'capital cost allowance class, so the year it is sold is not nil.'),
        ('Lenders Read the Filings Before the Fleet',
         'Equipment finance, a floor-plan line or a new yard lease all begin '
         'with somebody asking what the corporation has filed.'),
    ],
    'notnil_text': [
        'The quiet year in this trade is rarely planned. A customer that took '
        'most of the fleet finishes its project, a site shuts for a season '
        'that does not end, or the owner stops chasing hires while deciding '
        'whether to sell the yard. The machines sit, insurance and storage '
        'still cost money, and nothing comes in. That is a year with expenses '
        'and no revenue, which is still a year that has to be reported.',
        'Left unfiled it becomes expensive in a particular way for this '
        'trade, because the fleet is the asset everything else is secured '
        'against. A lender refinancing the machines, a buyer for the yard or '
        'an insurer rewriting the policy will all want the filing history, '
        'and the Canada Revenue Agency can demand the returns and assess the '
        'corporation on its own figures while that conversation is going on.',
    ],
    'sched_h': 'Schedules an Equipment Rental Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'The fleet at cost less accumulated depreciation, the yard '
         'improvements, any equipment loan, any shareholder loan, and the '
         'shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any hire, delivery fee or operator charge '
         'entered against the year it was earned.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and on what basis, which matters '
         'where a lender has asked for statements in the same period.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more, which '
         'covers the owner-operator yard and the two-family partnership.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which is often the '
         'year the fleet was bought and before the first hire went out.'),
        ('Schedule 8', 'Capital cost allowance', 'Yes',
         'The fleet is the whole point of this corporation, so Schedule 8 is '
         'the substantial schedule on the return even in a year with no '
         'revenue at all.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'rental corporation that earned no rent in the year. '
                  + REVIEWED,
    'sched_boxes': [
        ('The Fleet Is Reported Whether It Moves or Not',
         'Machines are depreciable property from the day they are bought. '
         'They sit in their capital cost allowance classes at every year end, '
         'idle or hired out.'),
        ('A Wrecked Machine Pays Twice',
         'An insurance settlement on a damaged unit is proceeds against the '
         'class, so a year with a claim paid out is not a nil year even '
         'though nothing was hired.'),
        ('Storage and Insurance Are Not Revenue',
         'Paying to keep a fleet parked and covered is cost, not income. A '
         'year of nothing but those costs is still a nil year for this '
         'purpose.'),
    ],
    'chk_yes': [
        'Not one machine, trailer or attachment was hired out',
        'No delivery, pick-up or operator fee was charged to anybody',
        'No unit was sold, traded in or written off for value',
        'No insurance settlement was received on any machine',
        'No part of the yard or compound was sublet',
    ],
    'chk_no': [
        'Any machine went out on hire, for any length of time',
        'A delivery or operator fee was invoiced alongside a hire',
        'A unit was sold or traded against a replacement',
        'An insurer paid out on a damaged or stolen machine',
        'Yard space was rented to somebody else for storage',
    ],
    'chk_both': [
        'A year with the fleet parked still ends and still owes a return',
        'Every machine is reported in its capital cost allowance class',
        'Equipment loans stay on the balance sheet until they are repaid',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so the fleet figures carry forward',
    ],
    'why_h': 'Why a Parked Fleet Is Filed This Way',
    'why': [
        ('Built for the Year Nothing Went Out',
         'The service assumes a corporation that earned no rent at all. The '
         'return reports a fleet, a loan and a share balance, and that is the '
         'whole of it.'),
        ('One Price However Large the Fleet',
         'Every quiet year costs ' + FEE + ', whether the yard holds twenty '
         'machines or two.'),
        ('Rent Is Tested First, Not Last',
         'The year is checked against hires, fees, sales and settlements '
         'before anything is charged, because any one of them means this is '
         'not the right service.'),
        ('Filed for the Lender and the Buyer',
         'The fleet is security for somebody. Complete filings are what make '
         'refinancing or selling it a straightforward conversation.'),
    ],
    'strip': [
        ('Rent Means Not Nil',
         'One hire in the year puts it beyond this service.'),
        ('A Parked Year Still Counts',
         'The year end arrives with the machines standing still.'),
        ('Signed Year by Year',
         'One T183CORP per tax year, signed on screen.'),
    ],
    'svc_h': 'What an Equipment Rental Corporation Commonly Needs Alongside',
    'proc_h': 'Filing a Year the Fleet Did Not Move',
    'proc_lede': 'Four steps, and the first is the rental test, because it '
                 'decides whether the rest apply at all.',
    'proc_note': 'Anything earned on the fleet ends the quiet year:',
    'steps': [
        ('Test the Year for Rent',
         'Hires, delivery fees, operator charges, yard storage let to others '
         'and anything else earned on the fleet are checked first. One of '
         'them and the year is a full return, not a nil one.'),
        ('Set Out the Fleet by Class',
         'Each machine is placed in its capital cost allowance class with its '
         'cost and accumulated depreciation, which is what Schedule 8 '
         'reports in a year with no revenue.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which is checked before anything is prepared.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With No Hires',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which nothing was rented out is ' + FEE +
                  ', whatever the fleet is worth. That covers the T2, the '
                  'GIFI schedules, Schedule 50, Schedule 24 on a first '
                  'return, Schedule 8 for the fleet, CPA review and '
                  'electronic filing. A year with rent, a sale or a '
                  'settlement in it is not nil and is handled by Gondaliya '
                  'CPA Professional Corporation at ' + OVER + '.',
    'geo_h': 'Equipment Rental Corporations Filed Across Canada',
    'cta_h': 'File the Years the Fleet Stood Still',
    'faq': [
        ('We rented out one machine for a week. Is the year still nil?',
         'No. Rental income of any size makes the year a full return. A '
         'rental corporation that collected rent is not nil, and that year '
         'goes to gondaliyacpa.ca at ' + OVER + '.'),
        ('The fleet sat in the compound all year. Is that a nil year?',
         'Yes, provided nothing was earned on it. Owning machines is not '
         'income and paying to store and insure them is not either.'),
        ('Do the machines still go on the return if nothing was hired out?',
         'They do, on Schedule 8 and Schedule 100. Depreciable property is '
         'reported in its class at every year end regardless of whether it '
         'earned anything.'),
        ('Our insurer paid out on a stolen excavator. Does that count?',
         'Yes. The settlement is proceeds against the capital cost allowance '
         'class, so that year is a full return even though no hire went out.'),
        ('We sold two machines to pay down the loan. Is the year nil?',
         'No. A sale out of the fleet is a disposition and has to be '
         'reported, so the year it happened is a full T2.'),
        ('Can we claim capital cost allowance in a year with no revenue?',
         'It is optional in any year, and claiming it against nil revenue '
         'usually just reduces the pool available later. The property is '
         'reported on the schedules whichever way that is decided.'),
        ('How is this different from a moving corporation?',
         'A moving company sells labour and uses its own trucks to do it. A '
         'rental corporation earns by letting the machines go out without it, '
         'so what ends its nil year is a hire rather than a job completed.'),
        ('We have four unfiled years. Does the order matter?',
         'It does, because the closing fleet and loan figures of one year are '
         'the opening figures of the next. They are prepared from the oldest '
         'forward for that reason.'),
        ('Is one signature enough for several years?',
         'No. Each tax year is transmitted separately and carries its own '
         'T183CORP, so four years means four forms, all signed online.'),
        ('We are winding the yard up. What has to be filed first?',
         'The fleet sale lands in the year it happens and makes that year a '
         'full return. Every earlier year is filed before it, and the '
         'clearance certificate is requested at the end.'),
    ],
}

BATCH15['security-guard-corporations'] = {
    'name': 'Security Guard Corporations',
    'short': 'security guard corporation',
    'plural': 'security guard corporations',
    'kw': 'security guard corporation nil t2',
    'title': 'Nil T2 Filing for Security Guard Corporations',
    'desc': 'An agency can hold its licence through a year with no site to '
            'staff. Why one shift billed ends a nil year, and what a year '
            'without a contract costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Security Guard Corporations',
    'lede': 'The agency licence runs on its own calendar, not the contract '
            'calendar. Where no shift was billed and no retainer was taken, '
            'the year costs ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for an Agency That Staffed No Site',
    'intro': [
        'A guard agency is a licence, a roster and a contract, and the three '
        'do not expire together. The corporation holds its agency licence for '
        'the full term whether or not it has anybody on a site. A site '
        'contract ends, the client takes security in-house or awards it '
        'elsewhere, and the agency goes a full fiscal year without a post to '
        'fill while the licence stays current and the owner looks for the '
        'next tender.',
        'A year like that has costs and no revenue, which is not the same as '
        'having nothing to report. The corporation reaches its year end on '
        'schedule and owes a T2 for it. What makes the year genuinely nil is '
        'that nothing was billed: no shift, no standing retainer on an empty '
        'site, no mobile patrol, no alarm response and no guard supplied to '
        'another agency. Any one of those is revenue, and a year with revenue '
        'is a full return.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Security Guard Corporation',
    'notnil_boxes': [
        ('Holding the Licence Is Not Trading',
         'A current agency licence produces no income by itself, so holding '
         'one through a quiet year does not stop the year being nil.'),
        ('A Retainer on an Empty Site Is Revenue',
         'Being paid to stay available, with nobody actually posted, is still '
         'money reaching the corporation in that year.'),
        ('One Subcontracted Guard Is a Billing',
         'Supplying a guard to another agency is work invoiced, even where '
         'the client never knew the name of your company.'),
        ('Tenders Ask for the Filings',
         'Public and property-management contracts routinely ask for '
         'corporate standing before a bid is scored.'),
    ],
    'notnil_text': [
        'An agency between contracts has very little to show that a year has '
        'passed. There is no payroll running, no schedule to publish and no '
        'client to invoice, so the fiscal year end goes by unmarked while the '
        'owner is occupied with tenders and licence renewals. The return is '
        'due six months after that date regardless of how little happened '
        'before it.',
        'The reckoning usually comes with the next bid. A property manager or '
        'a public body asks for proof the corporation is in good standing, a '
        'bonding or insurance requirement brings the same question, and the '
        'unfiled years surface at exactly the point where speed matters. The '
        'Canada Revenue Agency can also demand the missing returns and assess '
        'the corporation on figures of its own in the meantime.',
    ],
    'sched_h': 'Schedules a Security Guard Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'Uniforms and equipment still owned, any vehicle used for patrols, '
         'the prepaid licence and insurance, any shareholder loan, and the '
         'shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any shift, retainer or subcontract billing '
         'entered against the year it was earned.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and that no audit or review was '
         'performed, which is the usual position for an agency of this size.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more, which '
         'covers the single-owner agency almost without exception.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which often falls in '
         'the year the agency licence was applied for.'),
        ('Schedule 8', 'Capital cost allowance', 'Only with equipment',
         'Filed where a patrol vehicle, radios or a control-room fit-out are '
         'owned. An agency with nothing but uniforms may have none.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against an '
                  'agency corporation that billed no work in the year. '
                  + REVIEWED,
    'sched_boxes': [
        ('A Prepaid Licence Is an Asset',
         'A licence fee paid for a term that runs past the year end is '
         'carried forward rather than spent in one year, and it sits on the '
         'balance sheet until the term ends.'),
        ('Guard Licences Belong to the Guards',
         'Individual licences are held by people, not by the corporation, so '
         'they are not corporate property and never appear on the return.'),
        ('An Agency Is Mostly Labour',
         'With few assets and no stock, these returns are usually the GIFI '
         'trio, Schedule 50 and little else, which is what makes a quiet year '
         'genuinely simple to file.'),
    ],
    'chk_yes': [
        'No shift was worked for any client, at any site',
        'No retainer or standby fee was received',
        'No mobile patrol or alarm response was charged for',
        'No guard was supplied to another agency for a fee',
        'No equipment, uniform stock or vehicle was sold',
    ],
    'chk_no': [
        'Any shift at all was invoiced, including a single night',
        'A client paid a retainer while no guard was posted',
        'A patrol, alarm call or lock-up was billed',
        'A guard was subcontracted to another agency',
        'A patrol vehicle or radio equipment was sold',
    ],
    'chk_both': [
        'A year between contracts still ends and still owes a return',
        'A patrol vehicle and radios are reported at every year end',
        'The prepaid licence stays on the balance sheet until its term ends',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so the balances carry forward',
    ],
    'why_h': 'Why an Agency Files a Contract-Free Year This Way',
    'why': [
        ('Built for the Year With No Site',
         'The service assumes an agency that billed nothing at all. No '
         'discovery call and no engagement letter sit in front of a return '
         'that reports a licence and a share balance.'),
        ('A Gap Between Tenders Is Normal',
         'Each quiet year costs ' + FEE + '. Losing one contract and winning '
         'the next two years later is an ordinary pattern in this trade, not '
         'an exception.'),
        ('Billings Are Tested First',
         'Shifts, retainers, patrols and subcontracts are checked before '
         'anything is charged. A year with any of them is routed to the '
         'right service.'),
        ('Filed Because the Next Bid Will Ask',
         'Corporate standing gets asked for during a tender, not after it, '
         'and a complete filing history is what makes that a non-event.'),
    ],
    'strip': [
        ('Licence Held, Nothing Billed',
         'Holding the agency licence is not revenue.'),
        ('One Shift Changes It',
         'A single invoiced shift makes the year a full return.'),
        ('A Form For Each Year',
         'One T183CORP per tax year, signed online.'),
    ],
    'svc_h': 'What a Security Guard Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years Between Contracts',
    'proc_lede': 'Four steps. Every way an agency can be paid is checked '
                 'before a year is called nil.',
    'proc_note': 'Billings, not availability, are what end a quiet year:',
    'steps': [
        ('Check Every Way the Agency Could Have Billed',
         'Shifts, standby retainers, mobile patrols, alarm responses and '
         'guards supplied to other agencies are each tested. One of them '
         'makes the year a revenue year.'),
        ('Record What the Corporation Owns',
         'Any patrol vehicle, radios, a control-room fit-out and the prepaid '
         'licence and insurance are listed. For most agencies this is a short '
         'list and it is still reported.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which is confirmed before the return is prepared.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year Without a Contract',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which the agency billed nothing is ' + FEE +
                  '. That covers the T2, the GIFI schedules, Schedule 50, '
                  'Schedule 24 on a first return, Schedule 8 where a vehicle '
                  'or radios are owned, CPA review and electronic filing. A '
                  'year with a shift, a retainer or a subcontract in it is '
                  'not nil and moves to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Security Guard Corporations Filed Across Canada',
    'cta_h': 'File the Years the Agency Had No Site',
    'faq': [
        ('We kept the agency licence current but had no clients. Do we file?',
         'Yes. The corporation reached its year end, so the return is owed. '
         'Holding the licence is a cost of staying in business, not a sign '
         'the year had revenue in it.'),
        ('A client paid us to stay available with nobody posted. Is that nil?',
         'No. A standby retainer is money received by the corporation, so the '
         'year it was paid is a full return rather than a nil one.'),
        ('We covered two nights for another agency. Does that count?',
         'It does. Supplying guards to another agency is work billed, so that '
         'year has revenue in it whoever the end client was.'),
        ('Do our guards’ individual licences go on the return?',
         'No. Those licences belong to the people who hold them. The '
         'corporate return reports what the corporation owns and earns, not '
         'the credentials of the people it employs.'),
        ('Is the licence fee we prepaid deductible in the quiet year?',
         'Only the part that relates to that year. A fee covering a term that '
         'runs past the year end is carried forward, which is why it appears '
         'as an asset on the balance sheet.'),
        ('We sold the patrol car. Is the year still nil?',
         'No. Selling a vehicle is a disposal and has to be reported, so that '
         'year is a full T2.'),
        ('How is this different from a staffing agency corporation?',
         'A staffing agency places people with an employer and is paid for '
         'the placement. A guard agency employs the guards and sells the '
         'hours, so its nil test turns on shifts billed rather than '
         'placements made.'),
        ('Three years passed with no work. Is there a limit on catching up?',
         'There is no cap on how many years can be brought current. Each one '
         'is its own return with its own signature, prepared in date order.'),
        ('Can one T183CORP cover the whole catch-up?',
         'No. The form is tied to a single tax year and a single '
         'transmission, so a three-year catch-up means three forms.'),
        ('We are closing the agency for good. What comes first?',
         'The outstanding returns. The licence is surrendered under provincial '
         'rules separately, and the clearance certificate that lets the '
         'corporation be dissolved is requested once every year is filed.'),
    ],
}

BATCH15['fishing-corporations'] = {
    'name': 'Fishing Corporations',
    'short': 'fishing corporation',
    'plural': 'fishing corporations',
    'kw': 'fishing corporation nil t2',
    'title': 'Nil T2 Filing for Fishing Corporations',
    'desc': 'A boat can stay tied up for a whole season and the corporation '
            'still reaches a year end. Why leasing the licence ends a nil '
            'year, and what a tied-up one costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Fishing Corporations',
    'lede': 'A season missed is not a year skipped. Where nothing was landed '
            'and the licence earned nothing on its own, the year costs '
            + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Boat That Did Not Fish',
    'intro': [
        'A fishing corporation can miss a whole season and stay very much in '
        'existence. The vessel needs a refit that does not finish in time. '
        'The skipper is injured and nobody else is taking the boat out. '
        'Prices make the trip not worth the fuel, or the corporation is '
        'holding a licence while the family decides who is taking over. The '
        'boat stays on its mooring and the fiscal year ends anyway.',
        'What makes that year nil is narrower than "we did not fish". The '
        'licence is an asset that can earn without the boat ever leaving the '
        'harbour: leased to another operator, or the quota attached to it '
        'fished by somebody else for a share. Either of those is income of '
        'the corporation. So is a landing sold, a charter, a vessel sold off '
        'and an insurance settlement. A year is nil when none of them '
        'happened, not merely when the nets stayed dry.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Fishing Corporation',
    'notnil_boxes': [
        ('A Tied-Up Boat Still Reaches a Year End',
         'The year ends on its own date with the vessel on the mooring, and '
         'the return is owed for that year.'),
        ('A Leased Licence Earns Without Fishing',
         'Letting another operator fish the licence or the quota puts money '
         'into the corporation, so that year is not nil.'),
        ('The Vessel Is on the Books Either Way',
         'A boat, its engine and its gear are depreciable property reported '
         'at every year end, whether or not it left the harbour.'),
        ('Transfers Are Checked Against the Filings',
         'Moving a licence or a vessel to the next generation or to a buyer '
         'brings the corporation history into view.'),
    ],
    'notnil_text': [
        'A season that does not happen leaves very little paper behind. There '
        'is no landing slip, no crew share to settle and no buyer invoice, so '
        'nothing in the year reminds anybody that the corporation has a '
        'filing date. It does, and the return falls due six months after a '
        'year end that passed while the boat was alongside.',
        'The consequence tends to arrive with the next big decision rather '
        'than the next season. A lender financing a refit, a buyer for the '
        'vessel, or the transfer of a licence within a family will all look '
        'at what the corporation has filed, and so will the Canada Revenue '
        'Agency if it issues a demand and assesses the corporation on its own '
        'figures first.',
    ],
    'sched_h': 'Schedules a Fishing Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'The vessel and engine, nets, traps and electronics, the licence as '
         'the corporation carries it, any vessel loan, and the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any landing, licence lease, charter or '
         'settlement entered against the year it was received.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and on what basis, which matters '
         'where a lender financing a refit has asked for statements.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more, which '
         'covers the owner-operator and most family-held boats.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which may be the '
         'year a licence was moved into a newly formed company.'),
        ('Schedule 8', 'Capital cost allowance', 'Yes',
         'The vessel, its engine and its gear are depreciable property, so '
         'Schedule 8 is filed in a season that never happened as in one that '
         'did.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'fishing corporation that landed nothing in the year. '
                  + REVIEWED,
    'sched_boxes': [
        ('The Licence Can Be the Largest Asset',
         'Where a licence is carried by the corporation it is reported like '
         'any other asset, and in many of these companies it is worth more '
         'than the boat under it.'),
        ('Refit Spending Is Capital, Not a Loss',
         'A new engine or a hull rebuild in a year with no landings is added '
         'to the vessel rather than deducted against revenue that does not '
         'exist.'),
        ('A Crew Share Paid Is Not Revenue',
         'Money going out to a skipper or crew is cost. Only money arriving '
         'decides whether the year stops being nil.'),
    ],
    'chk_yes': [
        'No catch was landed or sold, by this boat or any other',
        'The licence and any quota were not leased to another operator',
        'The vessel was not chartered, hired out or used for pay',
        'No vessel, engine, gear or licence was sold or transferred for money',
        'No insurance settlement or program payment was received',
    ],
    'chk_no': [
        'A catch was landed and sold, at any volume',
        'The licence or quota earned a lease payment or a share',
        'The boat was chartered out, for fishing or anything else',
        'Gear, an engine, the vessel or the licence was sold',
        'An insurer or a program paid money to the corporation',
    ],
    'chk_both': [
        'A season missed still ends a tax year and still owes a return',
        'The vessel, engine and gear are reported at every year end',
        'A vessel loan stays on the balance sheet until it is repaid',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so the vessel figures carry forward',
    ],
    'why_h': 'Why a Missed Season Is Filed This Way',
    'why': [
        ('Built for the Year the Boat Stayed In',
         'The service assumes a corporation that landed nothing and leased '
         'nothing. The return reports a vessel, a licence and a loan, and '
         'that is all it reports.'),
        ('Seasons Missed Back to Back',
         'Each tied-up year costs ' + FEE + '. A refit that runs long or an '
         'injury that does not heal quickly makes two in a row the common '
         'case.'),
        ('The Licence Is Tested, Not Just the Catch',
         'The year is checked for lease and share arrangements as well as '
         'landings, because a licence earns whether or not the boat does.'),
        ('Filed Before the Licence Moves',
         'Transfers within a family and sales to a buyer both go more easily '
         'with the corporation filings complete.'),
    ],
    'strip': [
        ('No Landing, Still a Year',
         'The year end does not wait for the season.'),
        ('A Licence Can Earn Alone',
         'Leasing it out makes the year a full return.'),
        ('One Form Each Season',
         'A T183CORP for every tax year, signed online.'),
    ],
    'svc_h': 'What a Fishing Corporation Commonly Needs Alongside',
    'proc_h': 'Filing a Year the Boat Stayed Alongside',
    'proc_lede': 'Four steps, and the licence is examined as closely as the '
                 'catch before a year is called nil.',
    'proc_note': 'Anything the boat or the licence earned ends the quiet year:',
    'steps': [
        ('Test the Catch and the Licence Together',
         'Landings, lease payments on the licence or quota, charters and any '
         'share arrangement are all checked. Any one of them makes the year a '
         'revenue year.'),
        ('Put the Vessel and Gear on the Schedules',
         'The boat, engine, electronics and gear go into their capital cost '
         'allowance classes, with any refit spending added to the vessel '
         'rather than expensed.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which is confirmed before anything is prepared.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Season That Did Not Happen',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which nothing was landed and nothing was leased '
                  'is ' + FEE + ', whatever the vessel and licence are worth. '
                  'That covers the T2, the GIFI schedules, Schedule 50, '
                  'Schedule 24 on a first return, Schedule 8 for the vessel '
                  'and gear, CPA review and electronic filing. A year with a '
                  'landing, a lease or a sale in it is not nil and moves to '
                  'gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Fishing Corporations Filed Across Canada',
    'cta_h': 'File the Seasons the Boat Did Not Sail',
    'faq': [
        ('We missed the whole season with the boat in refit. Do we file?',
         'Yes. The corporation reached its year end during the refit, so the '
         'return is owed for that year even though nothing was landed.'),
        ('We let another operator fish our licence. Is the year nil?',
         'No. A lease of the licence or the quota is income of the '
         'corporation, so that year is a full return handled at ' + OVER +
         '.'),
        ('Does the vessel go on the return in a year with no fishing?',
         'Yes, on Schedule 8 and Schedule 100. A boat is depreciable property '
         'from the day it is owned, whatever it did or did not do in the '
         'year.'),
        ('We spent heavily on a new engine. Does that make the year a loss?',
         'Not in the way it might feel. An engine is capital and is added to '
         'the vessel rather than deducted, so the year still reports no '
         'revenue rather than a trading loss.'),
        ('Is the licence itself reported as an asset?',
         'Where the corporation carries the licence, yes. On many of these '
         'companies it is the single most valuable thing on the balance '
         'sheet, worth more than the hull.'),
        ('We chartered the boat out for a few trips. Does that break it?',
         'It does. A charter is the vessel earning money, so the year is a '
         'full T2 rather than a nil one.'),
        ('How is this different from a farming corporation?',
         'A farm grows a crop on land it owns or rents, and its quiet year '
         'turns on sales and program payments. A fishing corporation holds a '
         'licence that can earn on its own, so leasing it out is the question '
         'that does not arise on a farm.'),
        ('Four seasons were missed. Can they all be caught up now?',
         'Yes, all four. They are prepared from the earliest forward, because '
         'the closing vessel and loan figures of each season open the next.'),
        ('Does one signature cover several seasons?',
         'No. Each tax year is a separate transmission with its own '
         'T183CORP, so four missed seasons mean four forms, signed in one '
         'sitting online.'),
        ('We are selling the boat and the licence. What order does this take?',
         'The sale falls in the year it happens and makes that year a full '
         'return. Every earlier year is filed first, and the clearance '
         'certificate comes last if the corporation is then wound up.'),
    ],
}

BATCH15['veterinary-corporations'] = {
    'name': 'Veterinary Corporations',
    'short': 'veterinary corporation',
    'plural': 'veterinary corporations',
    'kw': 'veterinary corporation nil t2',
    'title': 'Nil T2 Filing for Veterinary Corporations',
    'desc': 'A veterinary corporation can hold its permit through a year with '
            'no animal seen. Why dispensing or boarding ends a nil year, and '
            'what a quiet one costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Veterinary Corporations',
    'lede': 'The permit is renewed yearly and the practice is not always '
            'running. Where nothing was billed, dispensed or boarded, the '
            'year costs ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Veterinary Practice That Saw No Patients',
    'intro': [
        'A veterinary professional corporation can exist for a year without '
        'treating an animal. A veterinarian takes a salaried post at a larger '
        'hospital and the corporation waits. A practice is sold and the '
        'company behind it is kept while a non-competition period runs. '
        'Parental leave, illness or a relocation between provinces each take '
        'a practice out of service for longer than a single fiscal year.',
        'Keeping the corporation alive is deliberate in all of those cases, '
        'and keeping it alive means keeping it filed. What makes the year '
        'genuinely nil is that nothing reached it: no consultation or surgery '
        'billed, no medication or food dispensed, no boarding or grooming '
        'income, and no locum work invoiced through the company. A single one '
        'of those is revenue, and the year it falls in is a full return.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Veterinary Corporation',
    'notnil_boxes': [
        ('A Renewed Permit Is Not Practice',
         'Keeping the corporate permit current costs money and earns none, so '
         'a year spent holding it can still be a nil year.'),
        ('The Dispensary Is a Revenue Stream',
         'Medication, diets and preventatives sold to a client are sales, and '
         'they often continue quietly after consultations have stopped.'),
        ('Locum Work Billed Through the Company',
         'Covering another clinic and invoicing it through the corporation is '
         'corporate revenue, wherever the work was done.'),
        ('Buyers and Lenders Read the Filings',
         'Selling a practice, buying into one or financing equipment all '
         'start with the corporation filing history.'),
    ],
    'notnil_text': [
        'The year a practice is out of service produces almost no corporate '
        'paper. No appointments are booked, no staff are paid and no supplier '
        'invoices arrive, so the fiscal year end passes while the '
        'veterinarian is working somewhere else or recovering. The return is '
        'due six months after that date whether or not anybody marked it.',
        'The gap surfaces at the moment the corporation is needed again. A '
        'practice sale brings a buyer who wants the filing history, a '
        'regulator or an insurer asks for proof of standing, or the Canada '
        'Revenue Agency issues a demand and assesses the corporation on its '
        'own figures. The outstanding years then have to be filed in order, '
        'and usually against somebody else’s deadline.',
    ],
    'sched_h': 'Schedules a Veterinary Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'Clinical equipment, kennels and cages, any dispensary stock on hand '
         'at the year end, leasehold improvements, any shareholder loan, and '
         'the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any consultation, dispensary sale, boarding '
         'fee or locum invoice entered against its own year.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and that no audit or review was '
         'performed, which is the usual position for a single-vet company.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more. A '
         'professional corporation is normally held by the practitioner.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which can fall in a '
         'year the practice had not yet opened its doors.'),
        ('Schedule 8', 'Capital cost allowance', 'Usually',
         'Filed where clinical equipment, kennels or a fit-out are owned, '
         'which is most practices that have ever operated.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'veterinary corporation that treated no animals in the '
                  'year. ' + REVIEWED,
    'sched_boxes': [
        ('Dispensary Stock Is Inventory',
         'Medication and diets held at the year end are an asset, not an '
         'expense, and they stay on the balance sheet until they are sold or '
         'written off at expiry.'),
        ('Equipment Outlasts the Practice',
         'An ultrasound, a dental unit and an anaesthetic machine are '
         'reported at every year end, including years when nothing was '
         'switched on.'),
        ('A Professional Corporation Is Still a Corporation',
         'The permit from the regulator governs how the practice may be '
         'owned. It changes nothing about the T2, which is due on the same '
         'terms as for any other company.'),
    ],
    'chk_yes': [
        'No consultation, procedure or surgery was billed',
        'Nothing was dispensed or sold from the pharmacy or the shelf',
        'No boarding, grooming or day-care fee was charged',
        'No locum or relief work was invoiced through the corporation',
        'No equipment, kennel or practice asset was sold',
    ],
    'chk_no': [
        'Any animal was seen and billed for, including one appointment',
        'Medication, food or a preventative was sold to a client',
        'An animal was boarded, groomed or kept for a fee',
        'Relief or locum work was invoiced by the corporation',
        'Equipment or the practice itself was sold or transferred for money',
    ],
    'chk_both': [
        'A year out of practice still ends and still owes a return',
        'Clinical equipment and kennels are reported at every year end',
        'Dispensary stock stays on the balance sheet until it is sold',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so the balances carry forward',
    ],
    'why_h': 'Why a Practice Files a Year Out of Service This Way',
    'why': [
        ('Built for the Year No Animal Was Seen',
         'The service assumes a professional corporation that billed nothing. '
         'There is no discovery call in front of a return reporting equipment '
         'and a share balance.'),
        ('A Leave Can Span Two Year Ends',
         'Each quiet year costs ' + FEE + '. A leave or a non-competition '
         'period rarely lines up neatly with one fiscal year.'),
        ('Every Revenue Stream Is Tested',
         'Consultations, the dispensary, boarding and locum invoices are each '
         'checked before anything is charged, because any one of them means a '
         'different service applies.'),
        ('Filed Because the Practice Will Be Sold or Restarted',
         'Both ends of a veterinary career involve somebody reading the '
         'corporation filings, and both go better when they are complete.'),
    ],
    'strip': [
        ('Permit Held, Nothing Billed',
         'Renewing the corporate permit is not practising.'),
        ('The Dispensary Counts',
         'A sale from the shelf is revenue like any other.'),
        ('A Form For Each Year',
         'One T183CORP per tax year, signed online.'),
    ],
    'svc_h': 'What a Veterinary Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years the Practice Was Closed',
    'proc_lede': 'Four steps. Each way a practice earns is tested separately '
                 'before a year is called nil.',
    'proc_note': 'Anything billed or sold ends the quiet year:',
    'steps': [
        ('Test Each Revenue Stream Separately',
         'Clinical billings, dispensary sales, boarding and grooming fees and '
         'locum invoices are checked one at a time. The dispensary is the one '
         'most often forgotten.'),
        ('List the Equipment and Stock',
         'Clinical equipment, kennels, the fit-out and any medication still '
         'on hand at the year end are recorded. Expired stock is written off '
         'rather than carried indefinitely.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which is confirmed first on a corporation that has been '
         'quiet for a while.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year Out of Practice',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which the practice billed nothing is ' + FEE +
                  '. That covers the T2, the GIFI schedules, Schedule 50, '
                  'Schedule 24 on a first return, Schedule 8 for the clinical '
                  'equipment, CPA review and electronic filing. A year with a '
                  'consultation, a dispensary sale or a locum invoice in it '
                  'is not nil and moves to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Veterinary Corporations Filed Across Canada',
    'cta_h': 'File the Years the Practice Was Quiet',
    'faq': [
        ('I was employed at a hospital all year. Does my corporation file?',
         'Yes. The corporation existed and reached its year end. Your salary '
         'from the hospital belongs on your personal return and says nothing '
         'about whether the corporate one is owed.'),
        ('We sold flea treatment to a few old clients. Is the year nil?',
         'No. A dispensary sale is revenue, however small and however few '
         'clients. That year is a full T2 rather than a nil return.'),
        ('I did relief shifts for another clinic. Does it matter who billed?',
         'It matters a great deal. Invoiced through the corporation, the '
         'relief work is corporate revenue and the year is not nil. Paid to '
         'you personally, it is personal income and the corporate year can '
         'still be nil.'),
        ('We boarded two dogs for a client as a favour and charged a little.',
         'That charge is income of the corporation, so the year it was taken '
         'is a full return. The size of the fee does not change the test.'),
        ('Does the corporate permit from the regulator affect the T2?',
         'No. The permit governs how a veterinary practice may be owned and '
         'operated. The T2 obligation comes from the corporation existing and '
         'is identical to any other company’s.'),
        ('Expired medication was thrown out. Is that a deduction?',
         'It is a write-off of inventory in the year it is discarded, which '
         'removes it from the balance sheet. It does not change whether the '
         'year had revenue in it.'),
        ('How is this different from a dental professional corporation?',
         'Both are professional corporations with a regulator and a fit-out. '
         'A veterinary practice also sells from a dispensary and can earn '
         'from boarding, so it has revenue streams that keep running after '
         'the last appointment.'),
        ('The practice has been closed for five years. Can we still catch up?',
         'Yes, all five years. Each is prepared in turn from the oldest, '
         'because the equipment and stock figures at one year end open the '
         'next.'),
        ('Do we sign once, or once for every year?',
         'Once for every year. The T183CORP authorises a single '
         'transmission, so five outstanding years mean five forms, all '
         'signed in a browser.'),
        ('We are dissolving the professional corporation. What is the order?',
         'Every outstanding year is filed first, the equipment and any stock '
         'are dealt with in the year they are disposed of, and the clearance '
         'certificate is requested at the end.'),
    ],
}

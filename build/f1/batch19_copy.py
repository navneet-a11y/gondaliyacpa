# -*- coding: utf-8 -*-
"""Family 1 batch 19: five Appendix A industry tokens.

HOW THE FIVE WERE PICKED. 146 Appendix A tokens were uncovered after batch 18.
Taking them in the plan's own order and screening each against the live page it
sits next to:

   1  real-estate-numbered-corporations   deferred, batch 17
   2  medical-professional-corporations   struck, batch 18
   3  ecommerce-corporations              struck, batch 18
   4  barbering-corporations              STRUCK here, see below
   5  tattoo-studio-corporations             built here
   6  pet-grooming-corporations              built here
   7  car-rental-corporations             STRUCK here, see below
   8  janitorial-corporations             STRUCK here, see below
   9  snow-removal-corporations              built here
  10  forestry-corporations                  built here
  11  oil-and-gas-service-corporations       built here

THREE STRIKES, EACH ON EVIDENCE FROM THE LIVE SIBLING RATHER THAN A HUNCH.

  barbering    hair-salon-corporations is live and already runs on chair rent
               and outstanding gift certificates. Its own not-nil checklist
               opens "A stylist paid the corporation chair rent for any part of
               the year". A barbering page is that page with barber for
               stylist: same trade shape, same regulator, same two hooks.

  car-rental   equipment-rental-corporations is live and its whole spine is the
               rental-income argument, stated in its first line: "A corporation
               that rented anything out during the tax year is not nil ... a
               trailer parked on somebody else's site for a fee". Swapping cars
               for skid-steers changes the nouns and not the argument. Plates
               and insurance are the one thing cars add, and that is a
               paragraph, not a page.

  janitorial   cleaning-corporations is live and its meta description reads
               "Why one janitorial contract still invoicing ends the nil year".
               It is already the janitorial page.

Three strikes in seven consecutive tokens is worth noticing rather than just
recording. Appendix A is repetitive in this region in the same way it was for
Family 2, which hit its ceiling at 131 of 150, and Family 6, which closed 38
slugs with 17 struck. The F1 list will probably not yield 215 distinct pages
either. Navneet should expect that conversation before the family is finished.

THE HOOKS, AND WHY EACH ONE IS NOT ANOTHER PAGE.

  tattoo-studio   The asset walks out of the door. A studio's value is the
                  artists' own followings, and when they leave they take the
                  client base with them, leaving the corporation holding a
                  fitted-out room and an autoclave. hair-salon covers chairs
                  and certificates; this covers what happens when the people
                  who generated the revenue are gone and the fit-out is not.

  pet-grooming    Work the owner does personally after the company stops is not
                  the corporation's income. Groomers keep a handful of
                  long-standing clients going after they close the company, and
                  that money is theirs. Nothing live makes that its spine, and
                  it is the question these owners actually have.

  snow-removal    Seasonality against the year end. One winter can fall into two
                  tax years, or a tax year can contain no winter at all,
                  depending on the fiscal year end. Nothing in the family deals
                  with a trade whose whole revenue sits in four months.

  forestry        Equipment financed against a season that did not run. Written
                  deliberately away from mining-exploration, which is live and
                  runs on ground held between programs and claim maintenance
                  fees. Forestry here is a contractor with a skidder on
                  finance, not a holder of tenure.

  oil-and-gas     The downturn year. Service companies idle with iron parked
                  and crews gone, and they are concentrated in Alberta and
                  Saskatchewan, so the AT1 note on every page matters more here
                  than on most.

RULE 8. Nothing in this batch implies that holding equipment, a lease or a
client list is by itself a nil year. snow-removal and forestry both state that
a deposit or a retainer received makes the year an ordinary T2.

No regulator's fee, licence price, inspection interval or renewal date is quoted
anywhere in this batch, because none was sourceable and an invented one is worse
than its absence.

FAQ DISCIPLINE. Batch 18 failed the 0.80 FAQ ceiling on 20 pairs because the
same five structural answers - catch-up, turnaround, loss year, dissolution,
first tax year - were written five times over. Here each page's closing answers
are written about its own trade from the start.
"""

FEE = '$300.00 plus HST per tax year'
OVER = '$350.00 plus HST per year'

BATCH19 = {

# ---------------------------------------------------------------- 1 of 5 ---
'tattoo-studio-corporations': {
 'name': 'Tattoo Studio Corporations',
 'plural': 'tattoo studio corporations',
 'short': 'tattoo studio corporation',
 'kw': 'tattoo studio corporation nil t2',
 'h1': 'Nil T2 Filing for Tattoo Studio Corporations',
 'title': 'Tattoo Studio Corporation Nil T2',
 'desc': 'When the artists leave they take the client base and the fit-out stays behind. What a year with nobody working the room costs to file.',
 'lede': 'A studio can keep its room, its chairs and its autoclave through a year in which no artist worked there. Where nothing was taken, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for a Studio With Nobody Working the Room',
 'intro': [
   'A tattoo studio is worth what its artists are worth, and artists are portable. They build a following that belongs to them, not to the company whose address they worked at, so when they leave the client base leaves with them. What stays is the corporation: the lease, the fitted-out room, the chairs, the autoclave and the sharps contract. That is a company with assets and no way of earning, and it reaches a year end every twelve months regardless.',
   'A year like that is reported, not skipped. What would end it is money arriving: a session paid for, a booking deposit taken, a station let to an artist for a weekly fee, a guest spot charged for, flash or merchandise sold. Any of that and the year is an ordinary T2. None of it, and the year is $300.00 plus HST per tax year.',
 ],
 'why_h': 'Why a Studio With Nobody Working Files This Way',
 'why': [
   ('Shaped for the Year After the Artists Left',
    'A return listing a fit-out, an autoclave and one share needs no call with anybody before it is prepared.'),
   ('A Room Can Sit Fitted Out for Years',
    'Each of those years is $300.00 plus HST per tax year. A studio lease outlasts the people who filled it more often than not.'),
   ('Takings Are Tested, Not the Diary',
    'Sessions, deposits, station rent, guest fees and merchandise get checked first, and a year holding any of them is routed elsewhere.'),
   ('Filed Before the Lease Is Handed Back',
    'A landlord taking a surrender, a buyer for the equipment and a new tenant all read the corporation before they move.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves a Tattoo Studio Corporation',
 'notnil_text': [
   'The gap starts the month the last artist gives notice. Nobody closes the company, because the lease has eighteen months to run and the equipment is worth something to somebody. So it sits: rent going out, insurance going out, nothing coming in, and no correspondence to remind anyone that a corporation is still filing. The year end arrived on the date the registry holds, and the return fell due six months after it.',
   'It surfaces at the moment somebody has to be dealt with. A landlord will not accept a surrender from a company it cannot check. A buyer for the chairs and the autoclave asks what else is outstanding. An artist who held shares wants out cleanly and finds the years were never filed. Any of those can stall, and the Canada Revenue Agency may by then have demanded the returns and assessed the corporation on figures of its own.',
 ],
 'notnil_boxes': [
   ('An Empty Room Still Reaches Its Year End',
    'The fiscal year closes on the date the registry holds, whether six artists worked the room or none did.'),
   ('The Following Was Never the Company&rsquo;s Asset',
    'Artists take their clients when they go. The corporation is left with what is bolted down, which earns nothing.'),
   ('Station Rent Ends the Nil Year',
    'An artist paying weekly for a chair is the corporation being paid, and that year is an ordinary return.'),
   ('A Surrender Needs a Clean Company',
    'Handing a lease back, selling the equipment and buying out a shareholder all start with the filing history.'),
 ],
 'sched_h': 'Schedules a Tattoo Studio Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the fit-out and leasehold improvements, chairs, the autoclave, ink and needle stock still held, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with rent, insurance and the sharps contract shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Names whoever assembled the figures and confirms no audit and no review, which is the usual answer for a single room.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a studio often catches two or three artists who went in together.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a studio was incorporated and fitted out before it opened.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Leasehold improvements and the autoclave both sit here, and both keep their written-down value through a year with no bookings.'),
 ],
 'sched_boxes': [
   ('A Deposit Taken Is Money Received',
    'A booking deposit against a session that never happened still arrived. The year it was paid is not nil.'),
   ('Unused Ink and Needles Are Stock',
    'Consumables held at the year end are an asset on the balance sheet, not an expense of a year nobody used them in.'),
   ('Selling the Chairs Ends It',
    'Disposing of the fit-out, the chairs or the autoclave puts money into the year the buyer paid in.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to a tattoo studio corporation that took nothing during the year. Reviewed 16 December 2026.',
 'proc_h': 'Filing the Years After the Artists Left',
 'proc_lede': 'Four steps, and the first one is about takings rather than about the room.',
 'steps': [
   ('List Everything the Corporation Was Paid',
    'Sessions, booking deposits, station or chair rent, guest spots, flash and merchandise. One of them and the year goes elsewhere.'),
   ('Separate the Artists From the Company',
    'Work an artist did for themselves after leaving is their income. What matters here is what reached the corporation.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'What the corporation took, not who used to work there, decides the year:',
 'geo_h': 'Tattoo Studio Corporations Filed Across Canada',
 'svc_h': 'What a Tattoo Studio Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year With Nobody Working',
 'price_text': 'Nothing taken in the year puts it at $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A session, a deposit, station rent, a guest fee or merchandise anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years the Room Sat Empty',
 'strip': [
   ('Empty Room, Year Still Ends', 'The company files for every year it holds the lease.'),
   ('Station Rent Ends It', 'A chair let for a weekly fee is revenue for that year.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from anywhere.'),
 ],
 'chk_yes': [
   'No session was paid for by a client during the year',
   'No booking deposit was taken against future work',
   'No artist paid for a station, a chair or a guest spot',
   'No flash, aftercare or merchandise was sold',
   'No fit-out, chair, autoclave or stock was disposed of',
 ],
 'chk_no': [
   'A client paid for a session, a single small piece included',
   'A deposit was taken, whatever happened to the booking',
   'An artist paid weekly or monthly for a station',
   'A visiting artist was charged for a guest spot',
   'The chairs, the autoclave or the ink stock were sold',
 ],
 'chk_both': [
   'The first tax year runs from incorporation, not from opening night',
   'Leasehold improvements keep a written-down value each year end',
   'Consumable stock held at the year end goes on the balance sheet',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
   ('Every artist left and the lease still has a year to run. Do we file?',
    'Yes. The lease is a cost and the corporation is still a corporation. It files for each year it exists until it is formally dissolved.'),
   ('Nobody tattooed anything here last year. Is that a nil return?',
    'It can be. No session paid for, no deposit taken, no station let and nothing sold means the year had no revenue in it.'),
   ('Our artists were self-employed and kept their own money. Whose income was it?',
    'Theirs, for the work they did. The corporation&rsquo;s income is only what the corporation was paid, which in that arrangement is usually the station rent.'),
   ('We held deposits for sessions that never happened. Nil?',
    'No. A deposit reached the corporation when it was paid, so that year is an ordinary return regardless of whether the client ever came in.'),
   ('The autoclave and the chairs are still here. Do they go on the return?',
    'They do, at their written-down value, and so do the leasehold improvements. Equipment that treated nobody is still an asset of the company.'),
   ('We sold the fit-out to the next tenant. Which year does that fall in?',
    'The year they paid. A disposal puts revenue into a year that may have had no clients in it at all.'),
   ('A year of rent and insurance and nothing else. What is the charge?',
    '$300.00 plus HST per tax year. On a studio the rent is almost always the largest figure on the return, and it runs to the end date of the lease whether anybody is working or not, so the year is reported with that commitment visible rather than as a blank.'),
   ('An artist who holds shares wants to be bought out. Does that need the filings?',
    'In practice yes. A share transfer is examined, and open years are the first thing a buyer&rsquo;s advisor finds.'),
   ('Two years since the room last opened. Can both be filed together?',
    'Yes, oldest first. The fit-out and the ink stock carry from one year into the next, and the rent obligation sits across both, so the two returns read as one continuous story rather than two unrelated blanks.'),
   ('We want to hand the lease back and close the company. What order?',
    'The outstanding returns first. A clearance certificate cannot be requested while a year is open, and the fit-out is dealt with in whichever year it is sold or written off.'),
 ],
 'fee': FEE, 'overflow': OVER,
},

# ---------------------------------------------------------------- 2 of 5 ---
'pet-grooming-corporations': {
 'name': 'Pet Grooming Corporations',
 'plural': 'pet grooming corporations',
 'short': 'pet grooming corporation',
 'kw': 'pet grooming corporation nil t2',
 'h1': 'Nil T2 Filing for Pet Grooming Corporations',
 'title': 'Pet Grooming Corporation Nil T2',
 'desc': 'Grooming a few long-standing clients yourself after the company stopped is your income, not the corporation&rsquo;s. What its quiet year costs.',
 'lede': 'A groomer can keep working and still have a dormant company, because the money came to them and not to it. Where the corporation took nothing, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for a Grooming Corporation That Stopped Trading',
 'intro': [
   'Pet grooming almost never stops cleanly, and that is what makes these years confusing. The shop closes or the van is sold, but a dozen long-standing clients still want their dogs done, so the groomer keeps doing them. Cash or an e-transfer, no invoice, nothing through the company. The owner then assumes the corporation must have had an earning year, because they themselves earned.',
   'It did not, and the distinction is the whole point of this page. Income belongs to whoever earned it. Where a groomer works on their own account after the company stopped trading, that money is theirs to report personally, and the corporation had a year with nothing in it. That year is reported as nil, at $300.00 plus HST per tax year. What would make it an ordinary T2 is the corporation being paid: an invoice issued in its name, a grooming contract with a kennel or a rescue, money into its account, or the van or equipment sold out of it.',
 ],
 'why_h': 'Why a Grooming Corporation That Stopped Trading Files This Way',
 'why': [
   ('Built for the Company That Stopped Before the Groomer Did',
    'A return with an empty revenue line and a van on the balance sheet needs no meeting ahead of it.'),
   ('The Years Accumulate Quietly',
    'Each one is $300.00 plus HST per tax year. A groomer working privately has no reason to think about the company at all.'),
   ('Who Was Paid Is Tested First',
    'Invoices in the corporation&rsquo;s name, contracts, deposits and asset sales get checked before anything is charged for.'),
   ('Filed Before the Van Is Sold',
    'A buyer for a fitted grooming van, and a lender being repaid early, both read the corporation first.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves a Grooming Corporation',
 'notnil_text': [
   'The unfiled years are the ones after the shop shut, and they are easy to miss precisely because the groomer is still busy. The work continues; the company does not. Nobody writes to a dormant corporation, so there is no prompt, and the year end goes by unnoticed while the owner is out doing a standard poodle on a Tuesday.',
   'It matters later and usually suddenly. A grooming van is a specific asset with a specific buyer, and that buyer wants the company it is registered to in order. A finance company being settled early asks the same. And where the corporation ever held a payroll or GST/HST account, those accounts do not close themselves either. Each of those stalls on unfiled returns, and the Canada Revenue Agency can demand the missing years and assess the corporation itself.',
 ],
 'notnil_boxes': [
   ('A Busy Groomer Can Own a Dormant Company',
    'The corporation files on its own year end whatever its owner was doing personally that year.'),
   ('Money to You Is Not Money to It',
    'Work done on your own account after the company stopped is your income to report, and leaves the corporate year nil.'),
   ('An Invoice in the Company&rsquo;s Name Ends It',
    'One job billed by the corporation, or one payment into its account, makes that year an ordinary return.'),
   ('The Van Has Its Own Paperwork',
    'Selling a fitted grooming van, or settling the finance on it, both start with the company that owns it.'),
 ],
 'sched_h': 'Schedules a Grooming Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the van and its fit-out, tables, dryers and clippers, anything still owed on finance, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with insurance, any remaining rent and finance interest shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Confirms that the figures were compiled rather than audited or reviewed, which is what a one-van operation files.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which here is normally the groomer, sometimes with a spouse who put money in.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a van was bought before the first client.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'A van, a hydraulic table and dryers are exactly what this schedule is for, and they depreciate whether or not a dog was washed.'),
 ],
 'sched_boxes': [
   ('Personal Work Is Reported Personally',
    'Grooming you did on your own account belongs on your own return. It does not turn the corporate year into an earning one.'),
   ('A Kennel Contract Ends the Nil Year',
    'Regular work for a kennel, a rescue or a breeder, invoiced by the company, is corporate revenue in the year it was paid.'),
   ('Selling the Van Ends It Too',
    'A fitted van sold out of the corporation puts a disposal into that year, however little grooming it did.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to a pet grooming corporation that was paid nothing during the year. Reviewed 16 December 2026.',
 'proc_h': 'Filing the Years the Company Stood Still',
 'proc_lede': 'Four steps, and the first one asks who was paid rather than who did the work.',
 'steps': [
   ('Establish Who the Client Paid',
    'Money to you personally is your income. Money to the corporation, by invoice or into its account, makes the year an ordinary T2.'),
   ('Check for Contracts Still Running',
    'A kennel, a rescue, a breeder or a mobile round under the company&rsquo;s name is corporate revenue even where it is small.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'Who received the money, not who did the grooming, decides the year:',
 'geo_h': 'Pet Grooming Corporations Filed Across Canada',
 'svc_h': 'What a Grooming Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year the Company Took Nothing',
 'price_text': 'A year in which the corporation itself was paid nothing is $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. An invoice in the company&rsquo;s name, a contract, a deposit or a sale of the van anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years the Company Stood Still',
 'strip': [
   ('Still Grooming, Company Dormant', 'What you earn yourself is yours to report, not the company&rsquo;s.'),
   ('One Invoice Ends It', 'A single job billed by the corporation makes the year ordinary.'),
   ('Signed on Screen', 'A T183CORP for each tax year, from wherever you work.'),
 ],
 'chk_yes': [
   'No job was invoiced in the corporation&rsquo;s name during the year',
   'No money was paid into the corporation&rsquo;s account by a client',
   'No kennel, rescue or breeder contract ran under the company',
   'No deposit was taken for grooming or boarding',
   'The van, the tables and the dryers were all still owned at the year end',
 ],
 'chk_no': [
   'The corporation invoiced a client, a single groom included',
   'A client paid into the corporation&rsquo;s bank account',
   'A kennel or rescue paid the company for regular work',
   'A deposit or a package of appointments was sold',
   'The van, a table or the clippers were sold out of the company',
 ],
 'chk_both': [
   'The first tax year runs from incorporation, not from the first dog',
   'The van and the equipment carry a written-down value each year end',
   'Finance still owed on the van is reported until it clears',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
   ('I still groom a few regulars myself. Is my company&rsquo;s year nil?',
    'It can be. If they paid you rather than the corporation, that is your income to report personally and the corporate year had nothing in it.'),
   ('How do I tell which it was?',
    'By who was named and where the money went. An invoice in the company&rsquo;s name, or a payment into the company&rsquo;s account, is corporate revenue. Cash or a transfer to you is not.'),
   ('We closed the shop but kept the van. Does the company still file?',
    'Yes. Owning the van is not earning from it, and the corporation files for every year it exists until it is formally dissolved.'),
   ('A rescue paid the company for a day of grooming. Does that end it?',
    'Yes. One contract paid to the corporation makes that year an ordinary return, whatever the amount was.'),
   ('We sold the van this year and groomed nothing. Nil?',
    'No. The sale is a disposal and puts revenue into that year even though no animal was groomed in it.'),
   ('A year of insurance and finance payments only. What does that cost?',
    '$300.00 plus HST per tax year. Expect the loss on the return to be larger than the money that actually left your bank, because the van keeps depreciating on Schedule 8 whether or not it moved.'),
   ('Does the company&rsquo;s GST/HST account close when we stop trading?',
    'No. It stays open until it is closed on Form RC145, and a nil GST/HST return is a separate filing from the T2 either way.'),
   ('I took a job at a grooming salon. Does my corporation still file?',
    'Yes. Your wages are yours. The corporation files for each year it remains registered, employed owner or not.'),
   ('Three quiet years while I worked privately. All at once?',
    'Yes, oldest first. Note that your own returns for those years are a separate matter: the grooming you did personally belongs on them, and bringing the company up to date does nothing about that side of it.'),
   ('I want to close the company now the van is gone. What comes first?',
    'The outstanding returns, then the clearance certificate, and any GST/HST or payroll account is closed separately.'),
 ],
 'fee': FEE, 'overflow': OVER,
},


# ---------------------------------------------------------------- 3 of 5 ---
'snow-removal-corporations': {
 'name': 'Snow Removal Corporations',
 'plural': 'snow removal corporations',
 'short': 'snow removal corporation',
 'kw': 'snow removal corporation nil t2',
 'h1': 'Nil T2 Filing for Snow Removal Corporations',
 'title': 'Snow Removal Corporation Nil T2',
 'desc': 'One winter can fall into two tax years, or a tax year can hold no winter at all. Why the year end decides it, and what a quiet year costs.',
 'lede': 'A season runs from November to March and a tax year rarely lines up with it. Where no contract was billed inside the year, it is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for a Snow Removal Corporation With No Season',
 'intro': [
   'Snow removal is the clearest case in this family of a trade that does not fit a tax year. The work sits in four or five months straddling New Year, so where the fiscal year end falls decides everything. A June year end puts one whole winter inside one tax year. A December or January year end cuts a single season in half and drops the two halves into different years. Owners reading their own bank statements often cannot see which year the money belongs to, and that is before anybody stops trading.',
   'The question the return asks is narrower than the season. It asks what was billed or received inside those twelve months, not what was ploughed. A year that caught no part of a working season, because the contracts were not renewed or the equipment was off the road, is reported as nil at $300.00 plus HST per tax year. A deposit for the coming winter, a seasonal retainer, a salting call-out or a summer landscaping sideline all put revenue into the year they arrived, whatever the weather did.',
 ],
 'why_h': 'Why a Snow Removal Corporation With No Season Files This Way',
 'why': [
   ('Built for the Winter That Was Not Worked',
    'A return showing a truck, a plough blade and no revenue needs nothing discussed before it is prepared.'),
   ('A Lost Season Can Mean Two Quiet Years',
    'Each is $300.00 plus HST per tax year. With a mid-winter year end, one missed season shows up across two returns.'),
   ('The Twelve Months Are Tested, Not the Weather',
    'Retainers, deposits, call-outs and any summer work get checked first, and a year holding one of them is routed elsewhere.'),
   ('Filed Before the Next Tender',
    'A property manager awarding a contract, and an insurer renewing cover, both read the corporation before they commit.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves a Snow Removal Corporation',
 'notnil_text': [
   'The gap usually opens on a year the contracts went elsewhere. A condominium board moves to a larger contractor, a commercial lot is bundled into a national agreement, and a two-truck operation suddenly has a winter with nothing booked. The plough and the salter stay on the yard, the insurance is kept so the truck can be put back on the road, and the year ends with costs on one side and nothing on the other. It still carries a return.',
   'The reckoning tends to arrive with the next tender. Property managers ask contractors to show they are in good standing, and so do the insurers behind the liability cover this trade cannot work without. Both are slow to accept a company with open years. Meanwhile the Canada Revenue Agency can demand those years and raise its own assessment, which then has to be displaced rather than simply filed over.',
 ],
 'notnil_boxes': [
   ('The Year End Decides, Not the Season',
    'A fiscal year that caught no part of a working winter is a nil year even though winter happened.'),
   ('A Deposit for Next Winter Is This Year&rsquo;s Money',
    'Money taken in the autumn for a season that has not started arrived when it was paid, and that year is not nil.'),
   ('Summer Work Counts Too',
    'Landscaping, hauling or yard work invoiced between seasons is revenue like any other, and ends the nil year.'),
   ('Tenders Look at the Company',
    'A property manager and a liability insurer both check standing before a contract or a renewal.'),
 ],
 'sched_h': 'Schedules a Snow Removal Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the truck, the plough blade and the salter, salt or sand still in the yard, anything owed on finance, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with insurance, storage, licence and finance interest shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Answers who put the figures together and whether anybody audited or reviewed them, which for a seasonal contractor is nobody.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a small contractor is often two partners with a truck each.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which here is frequently the autumn before a first season that never came.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Trucks, blades and salters are exactly this schedule&rsquo;s assets, and they depreciate through a winter spent in the yard.'),
 ],
 'sched_boxes': [
   ('Salt Left in the Yard Is Stock',
    'Bulk salt or sand held at the year end is an asset carried forward, not an expense of a year it was not spread in.'),
   ('A Seasonal Retainer Is Revenue When Paid',
    'A flat-rate winter contract paid up front lands in the year the payment arrived, not the year the snow fell.'),
   ('Selling the Plough Ends the Nil Year',
    'A truck, a blade or a salter sold puts a disposal into that year even if nothing was ploughed in it.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to a snow removal corporation that billed nothing inside the tax year. Reviewed 16 December 2026.',
 'proc_h': 'Filing the Years Between Seasons',
 'proc_lede': 'Four steps, and the first one puts each payment into the right twelve months.',
 'steps': [
   ('Place Every Payment in Its Tax Year',
    'A season straddles New Year, so an autumn deposit and a March final invoice can belong to different returns. The year end decides which.'),
   ('Look for Work Outside the Season',
    'Summer landscaping, hauling or yard work billed by the corporation is revenue and takes the year out of nil.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'What landed inside the twelve months, not what fell from the sky, decides the year:',
 'geo_h': 'Snow Removal Corporations Filed Across Canada',
 'svc_h': 'What a Snow Removal Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year With No Season in It',
 'price_text': 'A tax year with nothing billed inside it is $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A retainer, a deposit, a call-out or any summer work inside that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years Between Seasons',
 'strip': [
   ('No Season, Year Still Ends', 'The fiscal year closes on its own date whatever the winter did.'),
   ('An Autumn Deposit Ends It', 'Money for the coming winter arrived in the year it was paid.'),
   ('Signed on Screen', 'A T183CORP for each tax year, signed from anywhere.'),
 ],
 'chk_yes': [
   'No seasonal contract or retainer was billed inside the tax year',
   'No deposit was taken for the coming winter',
   'No per-event or salting call-out was invoiced',
   'No summer landscaping, hauling or yard work was billed',
   'No truck, blade, salter or bulk salt was sold',
 ],
 'chk_no': [
   'A seasonal contract was invoiced or paid inside the year',
   'A deposit for next winter arrived before the year end',
   'A single salting or per-event call-out was billed',
   'Summer work was invoiced by the corporation',
   'A truck, a plough blade or the salt pile was sold',
 ],
 'chk_both': [
   'The first tax year runs from incorporation, not from the first snowfall',
   'Trucks, blades and salters carry a written-down value each year end',
   'Bulk salt held at the year end is stock, not a spent expense',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
   ('Our year end is December 31 and a season spans it. Which year is which?',
    'Each payment belongs to the twelve months it falls in. An autumn deposit sits in one return and a February invoice in the next, so one season routinely appears across two.'),
   ('We lost every contract and ploughed nothing all winter. Nil?',
    'It can be. If nothing was billed or received inside the tax year, the year had no revenue in it whatever the weather was doing.'),
   ('A board paid a flat seasonal rate in October. Does that end the nil year?',
    'Yes. The money arrived in October, so that tax year is an ordinary return even if the work itself ran into the next one.'),
   ('We did some landscaping in the summer under the same company. Does that matter?',
    'It does. Any work the corporation invoiced takes the year out of nil, whether or not it had anything to do with snow.'),
   ('The truck was off the road and insured but parked. Does it go on the return?',
    'It does, at its written-down value, along with the blade and the salter. Parked equipment still depreciates.'),
   ('There is a salt pile left over. Is that an expense or an asset?',
    'An asset at the year end. Salt you have not spread is stock carried into the next year rather than a cost of the year you bought it in.'),
   ('A mild winter with two call-outs. Is that nil?',
    'No. Two call-outs billed are revenue, so the year is an ordinary T2. A light year is not the same thing as a nil year.'),
   ('A property manager wants proof we are current before tendering. How long?',
    'Each outstanding year is its own return and its own confirmation, so a company two years behind receives two. What a manager is usually shown is the most recent confirmation, which arrives within 3 business days of that year being transmitted.'),
   ('Two tax years with no season between them. Both together?',
    'Yes, oldest first. With a mid-winter year end the thing to get right is which return each payment belongs to, because an autumn deposit and the following March invoice can sit in different years even though the client thinks of them as one job.'),
   ('We are selling the truck and closing. What order does that go in?',
    'The outstanding returns first. The sale is reported in the year the buyer pays, and the clearance certificate is requested last.'),
 ],
 'fee': FEE, 'overflow': OVER,
},

# ---------------------------------------------------------------- 4 of 5 ---
'forestry-corporations': {
 'name': 'Forestry Corporations',
 'plural': 'forestry corporations',
 'short': 'forestry corporation',
 'kw': 'forestry corporation nil t2',
 'h1': 'Nil T2 Filing for Forestry Corporations',
 'title': 'Forestry Corporation Nil T2',
 'desc': 'A skidder on finance through a year with no cut is a cost, not income. What a contractor&rsquo;s year with nothing hauled costs to file.',
 'lede': 'Iron sits when the market or the fire season stops the cut, and the payments do not. Where nothing was hauled or invoiced, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for a Forestry Contractor With No Cut',
 'intro': [
   'Most forestry corporations are contractors rather than licence holders. They own the iron and sell the work: a skidder, a processor, a log truck, bought on finance against a block that was expected to run. When the block does not run, the reasons are rarely the contractor&rsquo;s. A mill curtails. Prices fall below what makes hauling worth doing. A fire season closes the bush for months, or a wet spring leaves the roads unusable. The crew goes to another outfit and the machines sit on the landing.',
   'The finance does not pause for any of that, so the year fills with payments going out and nothing coming in. That year is reported, not skipped, at $300.00 plus HST per tax year. What would make it an ordinary T2 is the corporation being paid: a load scaled and invoiced, a block finished and settled, machine time hired out to another contractor, silviculture or road work billed, or a machine sold off the landing.',
 ],
 'why_h': 'Why a Forestry Contractor With No Cut Files This Way',
 'why': [
   ('Built for the Year the Iron Sat',
    'A return listing a skidder, a finance balance and no revenue needs no discussion before it is prepared.'),
   ('A Curtailment Can Outlast a Fiscal Year',
    'Each quiet year is $300.00 plus HST per tax year. Mill curtailments and fire closures do not keep to twelve-month cycles.'),
   ('Settlements Are Tested, Not Activity',
    'Scaled loads, block settlements, machine hire, silviculture and road work get checked first, and a year with any of them is routed elsewhere.'),
   ('Filed Before the Next Contract',
    'A licensee putting a contractor back on, and a lender restructuring equipment finance, both read the company first.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves a Forestry Corporation',
 'notnil_text': [
   'The unfiled year is usually the second one. The first quiet year gets filed because the accountant is still engaged and the contractor still expects to be back in the bush by spring. When spring brings nothing, the engagement lapses with it, and the second and third years go by with the machines parked and nobody looking at the company. Each of those years ended on the registry&rsquo;s date and carried a return.',
   'It comes to a head when the work returns or the iron goes. A licensee putting a contractor back on a block checks standing. A lender asked to restructure finance on a parked processor looks at the filings before it agrees to anything. A buyer for a used skidder asks what is outstanding against the company that owns it. All of those stall on open years, and the Canada Revenue Agency can demand them and assess the corporation on figures it works out itself.',
 ],
 'notnil_boxes': [
   ('A Parked Machine Still Reaches a Year End',
    'The fiscal year closes on its registered date whether the skidder worked eleven months or none.'),
   ('Finance and Insurance Are Costs',
    'Payments on iron nobody is running are money leaving the corporation, so the year is reported as a loss.'),
   ('Machine Hire Ends the Nil Year',
    'Renting a processor or a truck to another contractor is the corporation being paid, and that year is ordinary.'),
   ('Licensees and Lenders Check Standing',
    'Going back on a block, restructuring finance and selling a machine all start with the company&rsquo;s filing history.'),
 ],
 'sched_h': 'Schedules a Forestry Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the skidder, processor and log truck at written-down values, parts and fuel held, the finance balance, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with insurance, storage, finance interest and any minimum crew cost shown as the year&rsquo;s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Records that the statements were compiled, not audited and not reviewed, which is the position for almost every bush contractor.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a contracting outfit is often a family holding between two and four names.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where iron was financed before the first block.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Heavy equipment is the centre of this schedule here, and a machine parked for a season keeps depreciating on it.'),
 ],
 'sched_boxes': [
   ('A Settlement Arriving Late Still Counts',
    'A block finished in one year and settled in the next is revenue in the year the money reached the corporation.'),
   ('Parts and Fuel Held Are Stock',
    'Inventory on the landing at the year end sits on the balance sheet rather than in the expenses of a year it was not burned in.'),
   ('Selling a Machine Ends It',
    'A skidder or a truck sold off the landing puts a disposal into that year however little was cut in it.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to a forestry corporation that invoiced nothing during the year. Reviewed 16 December 2026.',
 'proc_h': 'Filing the Years the Bush Was Closed',
 'proc_lede': 'Four steps, and the first one looks for settlements rather than for work.',
 'steps': [
   ('Find Every Settlement and Invoice',
    'Scaled loads, block settlements, machine hire, silviculture and road work. One of them and the year is a revenue year.'),
   ('Value the Iron and What Is Owed on It',
    'Machines keep a written-down value while parked, and the finance balance against them is reported alongside.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'Money settled to the corporation, not time spent in the bush, decides the year:',
 'geo_h': 'Forestry Corporations Filed Across Canada',
 'svc_h': 'What a Forestry Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year With Nothing Hauled',
 'price_text': 'Nothing invoiced or settled in the year puts it at $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A scaled load, a block settlement, machine hire, silviculture or road work anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years the Iron Sat',
 'strip': [
   ('Machines Parked, Year Still Ends', 'A curtailment does not pause the corporation&rsquo;s year.'),
   ('A Late Settlement Ends It', 'Money for an earlier block lands in the year it arrives.'),
   ('Signed on Screen', 'A T183CORP for each tax year, signed from camp or anywhere.'),
 ],
 'chk_yes': [
   'No load was scaled and invoiced during the year',
   'No block settlement was received from a licensee or a mill',
   'No machine or truck was hired out to another contractor',
   'No silviculture, road building or brushing was billed',
   'No machine, truck, parts or fuel stock was sold',
 ],
 'chk_no': [
   'A load was scaled and paid for, a single one included',
   'A settlement arrived for a block finished in an earlier year',
   'A processor, skidder or truck was hired out for a fee',
   'Silviculture, road work or brushing was invoiced',
   'A machine was sold off the landing',
 ],
 'chk_both': [
   'The first tax year runs from incorporation, not from the first block',
   'Parked machines carry a written-down value at every year end',
   'Equipment finance is reported each year until it is cleared',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
   ('The mill curtailed and we cut nothing for a year. Is that nil?',
    'It can be. If no load was scaled, no settlement arrived and no machine was hired out, the year had no revenue in it.'),
   ('A settlement for last year&rsquo;s block came in this year. Which return?',
    'The one for the year the money reached the corporation. When the timber was cut does not decide it.'),
   ('We hired the processor to another contractor for three weeks. Nil?',
    'No. Machine hire is the corporation being paid, so that year is an ordinary return.'),
   ('Fire season closed the bush for most of the summer. Does that help?',
    'Not by itself. What matters is whether anything was invoiced or settled inside the twelve months, not why the bush was shut.'),
   ('The skidder sat on the landing all year. Does it still go on the return?',
    'It does, at its written-down value, and the finance still owed on it is reported next to it.'),
   ('We did some brushing to keep a crew together. Does that end it?',
    'Yes. Brushing, silviculture or road work invoiced by the corporation is revenue and takes the year out of nil.'),
   ('A year of finance and insurance and nothing else. What is the charge?',
    '$300.00 plus HST per tax year. A loss reported now is not wasted: it is tracked on the return and is there to be used against the year the cut resumes and the settlements start arriving again.'),
   ('We have parts and fuel sitting in the shop. Expense or asset?',
    'An asset at the year end. Inventory you have not used is carried forward rather than written off in the year it was bought.'),
   ('Three years parked. Can they be filed in one go?',
    'Yes, oldest first. Where a settlement landed partway through the run, the year it arrived in stops being nil, so the sequence decides which of the three is an ordinary return and which two are not.'),
   ('A licensee wants us back on a block but asks for standing. How long?',
    'Rarely the long pole. Returns for the parked years are prepared and transmitted in sequence, and the Agency confirms each within 3 business days, which is usually faster than the contract paperwork moving the other way.'),
 ],
 'fee': FEE, 'overflow': OVER,
},

# ---------------------------------------------------------------- 5 of 5 ---
'oil-and-gas-service-corporations': {
 'name': 'Oil and Gas Service Corporations',
 'plural': 'oil and gas service corporations',
 'short': 'oil and gas service corporation',
 'kw': 'oil and gas service corporation nil t2',
 'h1': 'Nil T2 Filing for Oil and Gas Service Corporations',
 'title': 'Oil and Gas Service Corporation Nil T2',
 'desc': 'A downturn parks the iron and sends the crews home, and the company keeps reaching year ends. What a year with no tickets costs to file.',
 'lede': 'Service work stops long before the company does. Where no field ticket was billed and nothing was sold, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for a Service Company With No Field Tickets',
 'intro': [
   'Oilfield service companies are built to scale down to nothing and then wait. When activity drops the crews leave first, then the rental iron goes back, and what remains is a corporation holding a yard, a picker truck or a few tanks, with its insurance kept current because the alternative is being unable to start again. Owners describe these as years when the company did nothing, and for once that is literally what the return reports.',
   'The test is the field ticket, not the downturn. A year in which nothing was billed and nothing was sold is reported as nil at $300.00 plus HST per tax year. A ticket for a single call-out, a standby or day rate while a rig waited, equipment rented to another operator, scrap or surplus iron sold, or a receivable from an earlier job finally paid all put revenue into the year they arrived, and that year is an ordinary T2.',
 ],
 'why_h': 'Why a Service Company With No Tickets Files This Way',
 'why': [
   ('Built for the Year the Yard Was Quiet',
    'A return with iron on one side and an empty revenue line on the other needs no meeting ahead of it.'),
   ('Downturns Run Longer Than Fiscal Years',
    'Each quiet year is $300.00 plus HST per tax year, and these companies routinely sit through two or three of them.'),
   ('Tickets Are Tested, Not Headcount',
    'Call-outs, standby and day rates, equipment rental and asset sales get checked first, and a year with any of them is routed elsewhere.'),
   ('Filed Before Work Comes Back',
    'A prequalification, a master service agreement and a renewal of liability cover all begin with the corporation.'),
 ],
 'notnil_h': 'What the Quiet Years Do to a Service Company',
 'notnil_text': [
   'The pattern is consistent and it is not carelessness. Activity stops, the bookkeeper is let go with everybody else, and the company goes quiet in every sense, including administratively. A corporation with no staff generates no reminders. Its year end passes, the six months pass, and nobody is left whose job it was to notice.',
   'It becomes a problem the moment work returns, which is the worst possible timing. Getting back on an operator&rsquo;s approved list means prequalification, and prequalification asks for the corporation in good standing. Insurers behind a service company&rsquo;s liability cover ask the same at renewal. A lender financing iron to restart asks before advancing. Each of those stalls on open years, and by then the Canada Revenue Agency may have demanded the returns and assessed the corporation itself.',
 ],
 'notnil_boxes': [
   ('A Quiet Yard Still Reaches Its Year End',
    'The fiscal year closes on its registered date whether the crews ran all year or were laid off in January.'),
   ('Insurance Kept Current Is a Cost',
    'Cover carried so the company can start again is money going out, and a year of only that is reported as a loss.'),
   ('A Single Standby Ticket Ends It',
    'Day rate or standby billed while a rig waited is revenue, and the year it was invoiced is an ordinary return.'),
   ('Coming Back Means Being Checked',
    'Prequalification, a master service agreement and an insurance renewal all read the corporation first.'),
 ],
 'sched_h': 'Schedules a Service Company Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, trucks, tanks and surface equipment at written-down values, the yard if owned, finance balances, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil. The expenses are whatever it costs to stay able to restart: cover, the yard, interest, and a supervisor if one was kept.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'States the basis the statements were prepared on. A service company between programs reports compiled figures with no audit and no review.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a service company often catches a founder and one or two working partners.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation. On a service company that is often the year the yard was leased and nothing was billed.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Trucks, tanks and surface equipment sit here and keep depreciating through a year parked in the yard.'),
 ],
 'sched_boxes': [
   ('An Old Receivable Paid Is This Year&rsquo;s Revenue',
    'A ticket from two years ago that finally settles lands in the year the money arrived, not the year the work was done.'),
   ('Selling Surplus Iron Ends the Nil Year',
    'Scrap, a tank or a truck sold out of the yard puts a disposal into that year even with no tickets in it.'),
   ('A Retained Supervisor Is Still a Cost',
    'Keeping one person on to mind the yard is an expense, and gives the year a loss to report rather than nothing.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, read against a service company that issued no field tickets in the year. Reviewed 16 December 2026.',
 'proc_h': 'Filing the Years Between Programs',
 'proc_lede': 'Four steps, and the first one goes looking for tickets and for old receivables.',
 'steps': [
   ('Find Every Ticket and Every Late Payment',
    'Call-outs, standby and day rates, rentals out, and receivables from earlier work that settled inside the year.'),
   ('Value the Iron and the Yard',
    'Parked equipment keeps a written-down value, and what is still owed against it is reported alongside.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'What was billed or collected, not how quiet the yard was, decides the year:',
 'geo_h': 'Oil and Gas Service Corporations Filed Across Canada',
 'svc_h': 'What a Service Company Commonly Needs Alongside',
 'price_h': 'What a Year Between Programs Costs',
 'price_text': 'A year with no ticket and no collection in it is $300.00 plus HST per tax year. That covers the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A field ticket, standby or day rate, equipment rented out, an asset sold or an old receivable settled anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years the Yard Was Quiet',
 'strip': [
   ('Crews Gone, Year Still Ends', 'Laying everybody off does not retire the company or its year ends.'),
   ('One Standby Ticket Ends It', 'Day rate billed while a rig waited is revenue for that year.'),
   ('Signed on Screen', 'A T183CORP for each tax year, signed from anywhere.'),
 ],
 'chk_yes': [
   'No field ticket was issued or billed during the year',
   'No standby or day rate was charged while a rig waited',
   'No equipment was rented out to another operator',
   'No receivable from earlier work was collected in the year',
   'No truck, tank, surplus iron or scrap was sold',
 ],
 'chk_no': [
   'A field ticket was billed, a single call-out included',
   'Standby or a day rate was invoiced to an operator',
   'Equipment was rented out for any period',
   'An old receivable was finally paid inside the year',
   'Surplus iron, scrap, a tank or a truck was sold',
 ],
 'chk_both': [
   'Your first tax year began at incorporation, before any crew was hired',
   'Parked trucks and tanks carry a written-down value each year end',
   'Finance against the iron is reported every year until it clears',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
   ('We laid everybody off and billed nothing all year. Is that nil?',
    'It can be. If no ticket was issued, nothing was rented out and no old receivable was collected, the year had no revenue in it.'),
   ('A customer finally paid a two-year-old ticket. Which year?',
    'The year the money arrived. A late payment is revenue then, even though the work belongs to an earlier year.'),
   ('We billed standby while a rig waited on us. Does that end the nil year?',
    'Yes. Standby and day rate are billed work, so the year is an ordinary return.'),
   ('The trucks and tanks sat in the yard. Do they still go on the return?',
    'They do, at their written-down values, with whatever is still owed on them reported alongside.'),
   ('We sold scrap and some surplus tanks. Nil?',
    'No. A disposal is money in, and that puts revenue into a year that had no tickets in it.'),
   ('A year of insurance and yard costs only. What does that cost to file?',
    '$300.00 plus HST per tax year. Note that a year can carry a wage on the books and still report nil revenue, and that the payroll account behind that wage has its own filings which this fee does not cover.'),
   ('Does the Alberta AT1 come into this?',
    'If the corporation is in Alberta, yes, as a separate provincial return that this fee does not cover. Saskatchewan corporations file only the federal T2.'),
   ('We kept one supervisor on to mind the yard. Does that break the nil year?',
    'No. Paying somebody is a cost, not revenue. The year can still be nil while carrying a wage expense.'),
   ('Three downturn years unfiled. All at once?',
    'Yes, oldest first. Watch for an old receivable settling mid-sequence: the year the money arrived is an ordinary return even though no ticket was written in it, so the three years are not necessarily all nil.'),
   ('We want back on an operator&rsquo;s approved list. Do the filings matter?',
    'Usually yes. Prequalification asks for the corporation in good standing, and open years are what stalls it.'),
 ],
 'fee': FEE, 'overflow': OVER,
},

}

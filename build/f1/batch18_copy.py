# -*- coding: utf-8 -*-
"""Family 1 batch 18: the next five Appendix A industry tokens.

HOW THE FIVE WERE PICKED. Appendix A lists 215 Family 1 tokens. Seventy-four
pages are live, 64 of them on-plan, so 151 tokens are uncovered. Taking the
uncovered set in Appendix A's own order gives:

   1  real-estate-numbered-corporations    deferred, batch 17, see below
   2  medical-professional-corporations    STRUCK, duplicate, see below
   3  ecommerce-corporations               STRUCK, duplicate, see below
   4  engineering-professional-corporations   built here
   5  land-surveying-corporations             built here
   6  insurance-brokerage-corporations        built here
   7  music-recording-corporations            built here
   8  esthetics-corporations                  built here

So this batch is tokens #4 to #8 of the uncovered set, in plan order, with the
three above them resolved rather than skipped silently.

#1 real-estate-numbered-corporations stays deferred on batch 17's reasoning:
real-estate-holding-corporations, numbered-holding-corporations and
numbered-corporations already answer it three ways, and the only hook that
would make a fourth page distinct is the bare-trustee arrangement, which needs
Sharad Gondaliya's sign-off because a page that gets beneficial ownership
wrong is worse than no page.

#2 medical-professional-corporations is struck as a duplicate of the live
medicine-professional-corporations. Batch 16 logged this exact pair as the
family's reference case for a near-duplicate token: in Ontario the CPSO
authorises a "medicine professional corporation", which is what the live slug
says, and "medical" is the same entity under a looser word. One subject, one
page.

#3 ecommerce-corporations is struck as a spelling variant of the live
e-commerce-corporations. Nothing distinguishes them but a hyphen. Worth a
301 from the unhyphenated form if anybody ever links it; not worth a page.

THE OVERLAP PROBLEM. Four of the five have a live sibling close enough to
write the page out of the sibling's vocabulary, so each was given a hook the
sibling cannot carry:

  engineering-professional  architecture-corporations is live and is about a
                 design practice in general. This page is about the Certificate
                 of Authorization and the seal: a corporation may not offer
                 engineering to the public without the certificate, and the
                 deliverable that ends a quiet year is a sealed drawing.

  insurance-brokerage  mortgage-brokerage and real-estate-brokerage are both
                 live. Neither handles client money the way this one does. The
                 hook is the premium trust account: six figures can move
                 through a brokerage in a year in which the corporation itself
                 earned no commission, because premium money in trust was never
                 the corporation's to begin with.

  music-recording  film-production and photography are live and both bill per
                 project. A catalogue does not. The hook is that masters earn
                 while nobody works, so the usual test inverts: the question is
                 not whether anyone recorded anything but whether a royalty
                 arrived.

  esthetics      hair-salon-corporations is live and is the same kind of
                 storefront. The hook here is financed equipment and prepaid
                 packages: treatment beds and light-based devices on finance
                 through a closed year, and a package or gift certificate sold
                 being money received whatever month the sessions land in.

land-surveying needed no separation: nothing live touches it. Its own hook is
that a surveyor's records outlive the surveying, so the corporation is often
kept alive for the file rather than for the work.

RULE 8. music-recording carries royalty income, which is the family's
investment-income case, so the page states plainly and more than once that a
royalty arriving makes the year an ordinary T2. No page in this batch implies
that holding a catalogue, a trust account or financed equipment is by itself
a nil year.

Facts used: the schedules a T2 carries, the six-month filing date, the
$25.00-a-day non-resident exposure and the $300.00 plus HST fee, all as the
rest of the family states them. No regulator's fee, licence price or renewal
date is quoted anywhere in this batch, because none of those was sourceable
when it was written and an invented one would be worse than its absence.
"""

FEE = '$300.00 plus HST per tax year'
OVER = '$350.00 plus HST per year'

BATCH18 = {

# ---------------------------------------------------------------- 1 of 5 ---
'engineering-professional-corporations': {
 'name': 'Engineering Professional Corporations',
 'plural': 'engineering professional corporations',
 'short': 'engineering professional corporation',
 'kw': 'engineering professional corporation nil t2',
 'h1': 'Nil T2 Filing for Engineering Professional Corporations',
 'title': 'Engineering Professional Corporation Nil T2',
 'desc': 'A certificate of authorization can stay current through a year with no drawing sealed and nothing invoiced. What that year costs to file.',
 'lede': 'An engineering corporation can hold its authorization, carry its insurance and seal nothing for a full year. Where no drawing went out and nothing was invoiced, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for an Engineering Corporation With Nothing Sealed',
 'intro': [
   'An engineering corporation is a permission before it is a business. A corporation may not offer engineering to the public until it holds a certificate of authorization, and the certificate is applied for well ahead of the first retainer. The usual shape is a licensed engineer who incorporates, obtains the authorization, keeps professional liability cover in force, and then spends a year still employed somewhere else while the corporation waits for work that has not arrived. That year reached a year end and carries a T2 behind it.',
   'What ends the quiet year is a deliverable leaving the office, not a permission being held. A drawing or report issued under the seal, a site review invoiced, a review of somebody else\'s design signed off, an expert opinion written for counsel: any of those is work the corporation was paid for, and the year it was paid is an ordinary return. Holding the certificate, paying the insurance premium and renewing a membership are all money going the other way. None of them in the year, and the year is $300.00 plus HST per tax year.',
 ],
 'why_h': 'Why an Engineering Corporation With Nothing Sealed Files This Way',
 'why': [
   ('Built for the Year Between Authorization and Retainer',
    'A return showing an insurance premium, a bank balance and one share does not need an hour of anybody\'s time ahead of it.'),
   ('The Gap Between Authorization and Work Runs Into Years',
    'Each waiting year is $300.00 plus HST per tax year. Engineers commonly incorporate and authorize while still employed, then wait for the first retainer.'),
   ('The Test Is the Invoice, Not the Seal in the Drawer',
    'Sealed drawings issued, site reviews, design reviews and expert work get checked first, and a year holding any of them is routed elsewhere.'),
   ('Filed Before a Prime Consultant Asks',
    'Going on a consultant team, qualifying for a public tender and renewing cover all start with somebody reading the corporation.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves an Engineering Corporation',
 'notnil_text': [
   'Engineers who incorporate early tend to discover the gap late. Nothing happened in the year, so nothing about it stuck in the memory, and the only entries are payments going out for permissions nobody was using yet. The corporation itself had been alive since registration day, which is the part that matters: its year end came and went on the registered date, and six months after that a return fell due on a company with no clients.',
   'What forces the issue is almost always somebody else\'s due diligence. Prequalification for public work asks for the corporate filings. A prime consultant checks a sub-consultant before putting it on a team. Cover will not renew and a lender will not advance against a contract while the record has holes in it. Meanwhile the Canada Revenue Agency can demand the missing years and raise its own assessment, which then has to be displaced rather than simply filed over.',
 ],
 'notnil_boxes': [
   ('Nothing Sealed Does Not Mean No Year',
    'The fiscal year ends on its registered date whether the corporation issued forty drawings or none at all.'),
   ('Holding the Authorization Is a Cost, Not Income',
    'A certificate of authorization and the insurance behind it are money leaving the corporation, and a year of only that is a loss year to report.'),
   ('One Site Review Ends It',
    'A single attendance billed to an owner is revenue, and the year it was invoiced is an ordinary return.'),
   ('Teams Check the Corporation First',
    'A prime consultant, a public owner running a prequalification and an insurer at renewal all read the company before they act.'),
 ],
 'sched_h': 'Schedules an Engineering Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, any prepaid insurance, a workstation or plotter if one was bought, the shareholder loan that funded the premiums and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with the insurance, authorization and software costs shown as the year\'s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'States who prepared the figures and whether an audit or a review was done, which for a one-engineer corporation is neither.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a professional corporation normally means the one licensed holder.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which on this page is very often the year being filed.'),
   ('Schedule 8', 'Capital cost allowance', 'Only with equipment',
    'Appears where a workstation, plotter or survey instrument was bought. A corporation that bought none files none.'),
 ],
 'sched_boxes': [
   ('An Insurance Premium Is Not Revenue',
    'Professional liability cover paid through a quiet year is a cost. It gives you a loss to report, not a year to skip.'),
   ('A Design Review Is Billable Work',
    'Checking another engineer\'s design for a fee is revenue in the year it was paid, with nothing of your own ever sealed.'),
   ('Expert Work Counts Too',
    'An opinion written for counsel or a report for a tribunal is engineering income like any other.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to an engineering professional corporation that invoiced nothing during the year. Reviewed 16 December 2026.',
 'proc_h': 'Filing the Years Before the First Retainer',
 'proc_lede': 'Four steps. The first one settles whether the year was billable at all.',
 'steps': [
   ('List Every Deliverable That Carried a Fee',
    'Sealed drawings and reports, site reviews, design reviews for another firm, expert opinions. If one of them was paid for, the year is a revenue year and goes elsewhere.'),
   ('Separate the Permissions From the Work',
    'The certificate of authorization, the licence and the insurance are costs. Holding them through a year with no deliverable does not make that year billable.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'Money invoiced by the corporation, not a seal held in a drawer, ends a quiet year:',
 'geo_h': 'Engineering Professional Corporations Filed Across Canada',
 'svc_h': 'What an Engineering Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year With Nothing Sealed',
 'price_text': 'Nothing invoiced in the year puts it at $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A sealed deliverable, a site review, a design review or expert work billed anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years Before the First Retainer',
 'strip': [
   ('Authorized but Idle, Year Still Ends', 'The clock starts at incorporation, not at the first retainer.'),
   ('One Invoice Ends It', 'A single site review billed is revenue for that year.'),
   ('Signed on Screen', 'A T183CORP for each tax year, wherever you are working.'),
 ],
 'chk_yes': [
   'No drawing or report was issued under seal for a fee',
   'No site review or field attendance was invoiced',
   'No design review was done for another firm for payment',
   'No expert opinion or tribunal report was billed',
   'Nothing the corporation owns was sold, instruments included',
 ],
 'chk_no': [
   'A sealed drawing or report went out and was invoiced',
   'A site review was attended and billed to an owner',
   'Another firm paid for a design review or a second opinion',
   'Counsel paid for an opinion, a report or testimony',
   'A plotter, workstation or instrument was sold',
 ],
 'chk_both': [
   'The first tax year starts at incorporation, not at authorization',
   'Prepaid insurance is carried at each year end until it is used',
   'A shareholder loan funding the premiums is reported every year',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
   ('We hold the certificate of authorization and have billed nothing. File?',
    'Yes. The corporation\'s first tax year began at incorporation, and the authorization you hold is a permission to practise rather than a start date for the filing. A year with nothing billed in it is reported as a nil year, not left out.'),
   ('I am still employed and the corporation is dormant. Does it still file?',
    'It does. Your salary is yours, not the corporation\'s, and the corporation files for every year it exists whatever you were doing in it.'),
   ('I sealed a drawing as a favour and charged nothing. Nil?',
    'It can be. Nothing invoiced means nothing received, so the year can still be nil. The seal matters professionally; the fee is what matters to the return.'),
   ('We reviewed another firm\'s design for a fee. Does that end it?',
    'Yes. Checking somebody else\'s design is engineering income, and the year you were paid for it is an ordinary return.'),
   ('The year was nothing but insurance premiums. What is the charge?',
    '$300.00 plus HST per tax year. The premium and the authorization are deductible, so the year goes in as a loss rather than as nothing, and the return carries that loss forward for a later year of fees to use.'),
   ('Counsel paid us for an expert opinion. Nil?',
    'No. An opinion or a report written for a fee is revenue in the year it was paid, with nothing designed and nothing sealed.'),
   ('Does letting the authorization lapse end the filing?',
    'No. Losing the permission to offer engineering does not dissolve the corporation, and the corporation files until it is formally dissolved.'),
   ('Two years unfiled since we incorporated. Both at once?',
    'Yes, oldest first. Prepaid insurance, any equipment and the shareholder loan carry out of one year into the opening figures of the next.'),
   ('A prime consultant wants our filings before adding us to a team. How long?',
    'Once each outstanding year has been transmitted, the Agency confirms it within 3 business days, and that confirmation is usually the document a prime consultant is actually asking to see.'),
   ('We are winding the corporation up without ever practising. What comes first?',
    'Every open year has to be filed before a clearance certificate can be requested, and that certificate is what lets the dissolution finish. Surrendering the seal and the authorization is a separate matter with the regulator and changes none of the returns.'),
 ],
 'fee': FEE, 'overflow': OVER,
},


# ---------------------------------------------------------------- 2 of 5 ---
'land-surveying-corporations': {
 'name': 'Land Surveying Corporations',
 'plural': 'land surveying corporations',
 'short': 'land surveying corporation',
 'kw': 'land surveying corporation nil t2',
 'h1': 'Nil T2 Filing for Land Surveying Corporations',
 'title': 'Land Surveying Corporation Nil T2',
 'desc': 'A surveying corporation often outlives the surveying, because the records have to be kept. What a year holding only the file costs to file.',
 'lede': 'A surveying corporation can keep instruments, a vehicle and a cabinet of plans through a year with no field work billed. Where nothing was invoiced, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for a Surveying Corporation With No Field Work',
 'intro': [
   'Surveying corporations stay alive longer than surveying practices do. The work is episodic to begin with, tied to developments that start and stall, and when a surveyor retires or takes a salaried post the corporation is rarely wound up, because the records are the reason it exists. Plans, field notes and the evidence behind a boundary have to be kept and can be asked for years after the crew packed up. So the company continues, holding a cabinet and a total station, reaching a year end every twelve months.',
   'A year like that is reported, not skipped. What would end it is money arriving: a plan of survey invoiced, a reference plan deposited for a client, a boundary opinion written for a lawyer, a retracement done for a neighbour dispute, a file retrieved from the archive for a fee. None of those in the year, and the year is $300.00 plus HST per tax year.',
 ],
 'why_h': 'Why a Surveying Corporation With No Field Work Files This Way',
 'why': [
   ('Shaped for the Year the Crew Did Not Go Out',
    'A return listing instruments, a vehicle and a records cabinet does not need a planning meeting ahead of it.'),
   ('A Quiet Stretch Can Run Several Year Ends',
    'Each one is $300.00 plus HST per tax year. Development cycles stall for longer than a fiscal year, and so do retirements that were meant to be temporary.'),
   ('Receipts Are Tested, Not Instruments',
    'Plans invoiced, deposits of reference plans, boundary opinions, retracements and archive retrievals get checked first, and a year holding any of them is routed elsewhere.'),
   ('Filed Before the File Is Asked For',
    'A lawyer chasing a boundary, a successor practice buying the records and an insurer at renewal all begin with somebody reading the corporation.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves a Surveying Corporation',
 'notnil_text': [
   'The unfiled years tend to come after the practice rather than before it. The surveyor stops taking instructions, keeps the records because they must be kept, pays the storage and the insurance, and stops thinking of the company as a company. Its year end still arrives on the registered date, and the return behind it is still due six months later whether or not a single plan left the office.',
   'It becomes urgent when somebody wants the file or the company. A solicitor needs the field notes behind a boundary that is now in dispute. A successor practice wants to buy the archive and asks to see the corporation first. An insurer will not renew run-off cover on a company whose filings have stopped. Any of those can stall, and the Canada Revenue Agency may by then have demanded the returns and assessed the corporation on figures of its own.',
 ],
 'notnil_boxes': [
   ('No Field Work Does Not Mean No Year',
    'The fiscal year ends on its registered date whether the crew went out thirty times or not at all.'),
   ('Keeping the Records Is a Duty, Not Income',
    'Storage, insurance and the obligation to retain plans are all costs. A year of only those is a loss year to report.'),
   ('A Retrieval Fee Ends It',
    'Charging to pull an old plan or a set of field notes out of the archive is revenue in the year it was paid.'),
   ('Successors Check the Corporation First',
    'A practice buying the archive, a solicitor chasing notes and a run-off insurer all read the company before they act.'),
 ],
 'sched_h': 'Schedules a Surveying Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the total station and other instruments at their written-down value, the vehicle, the records held and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with storage, insurance and vehicle costs shown as the year\'s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'States who prepared the figures and whether an audit or a review was done, which for a one-surveyor corporation is neither.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which here is normally the licensed surveyor and sometimes a retiring partner still holding shares.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters on this page where a corporation was set up before the practice began.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Instruments and a survey vehicle are exactly the assets this schedule is for, and they keep depreciating through a year with no work.'),
 ],
 'sched_boxes': [
   ('Idle Instruments Still Depreciate',
    'A total station that sat in a case all year still has a written-down value, and the schedule still carries it.'),
   ('Selling the Instruments Ends the Nil Year',
    'Disposing of a total station, a vehicle or the archive itself is money in, and that year is an ordinary return.'),
   ('Storage and Run-Off Cover Make a Loss Year',
    'Paying to keep records and to stay insured through a year with no plans gives you a loss to report, not a year to skip.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to a land surveying corporation that invoiced no work during the year. Reviewed 16 December 2026.',
 'proc_h': 'Filing the Years After the Last Plan',
 'proc_lede': 'Four steps, and the first asks who paid you when the crew stayed in.',
 'steps': [
   ('Ask What Was Invoiced, and to Whom',
    'Plans of survey, reference plans deposited, boundary opinions, retracements, archive retrievals. One of them and the year is a revenue year.'),
   ('Value the Instruments and the Vehicle',
    'Equipment that sat unused still carries a written-down value into the next year, and so does anything financed against it.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'Money reaching the corporation, not a cabinet of plans, ends a quiet year:',
 'geo_h': 'Land Surveying Corporations Filed Across Canada',
 'svc_h': 'What a Surveying Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year With No Field Work',
 'price_text': 'Nothing invoiced in the year puts it at $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A plan, a deposited reference plan, a boundary opinion, a retracement or a retrieval fee anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years After the Last Plan',
 'strip': [
   ('Records Kept, Year Still Ends', 'The corporation files for every year it exists, work or no work.'),
   ('A Retrieval Fee Ends It', 'Charging to pull an old file is revenue for that year.'),
   ('Signed on Screen', 'A T183CORP for each tax year, signed wherever you are.'),
 ],
 'chk_yes': [
   'No plan of survey was invoiced to a client in the year',
   'No reference plan was deposited for a fee',
   'No boundary opinion or retracement was billed',
   'No fee was charged for retrieving a plan or field notes',
   'Nothing the corporation owns was sold, instruments included',
 ],
 'chk_no': [
   'A plan of survey was invoiced, a single small one included',
   'A reference plan was deposited and charged for',
   'A solicitor paid for a boundary opinion or a retracement',
   'Somebody paid to have an archived file pulled and copied',
   'A total station, a vehicle or the archive was sold',
 ],
 'chk_both': [
   'The first tax year starts at incorporation, not at the first plan',
   'Instruments and vehicles carry a written-down value every year',
   'Finance on an instrument is reported at each year end until it clears',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
   ('I stopped surveying but keep the records. Does the corporation still file?',
    'Yes. Retaining plans and field notes is an obligation, not a business, and the corporation files for every year it exists until it is formally dissolved.'),
   ('No field work at all last year. Is that a nil return?',
    'It can be. A year with no plan invoiced, no reference plan deposited and no retrieval charged had no revenue in it, and holding the archive through that year does not create any.'),
   ('A lawyer paid us to pull an old plan. Does that end the nil year?',
    'Yes. A retrieval or copying fee is money the corporation received, so that year is an ordinary return.'),
   ('We deposited a reference plan for a client and billed it. Nil?',
    'No. That is surveying work invoiced, and the year it was paid for is a full return however small the job was.'),
   ('Our total station sat in its case all year. Does it go on the return?',
    'It does. An instrument is reported at the value it has been written down to, and that figure moves into the next year whether the tripod came out of the van or not.'),
   ('We sold the instruments and the truck. Which year does that land in?',
    'The year the sale happened. That is money in, so the year is not nil even if no surveying was done in it.'),
   ('A year of storage costs and run-off insurance only. What is the charge?',
    '$300.00 plus HST per tax year. You are paying to meet a retention duty rather than to run a practice, and the return shows precisely that: costs on one side, no revenue on the other.'),
   ('Three years unfiled since I retired. Can they go together?',
    'Yes, and they are prepared from the oldest forward so each year opens where the one before it closed. On a surveying corporation that means the instrument values and any finance balance moving through three sets of figures in order.'),
   ('A practice wants to buy our archive. Do the filings matter?',
    'Usually. The archive is the asset being bought, and a practice taking it on will want to see that the company holding it has no open years sitting behind it.'),
   ('We want to dissolve once the retention period ends. What comes first?',
    'The outstanding returns. The instruments and the archive are dealt with in the year they are sold or transferred, and the clearance certificate is requested last.'),
 ],
 'fee': FEE, 'overflow': OVER,
},

# ---------------------------------------------------------------- 3 of 5 ---
'insurance-brokerage-corporations': {
 'name': 'Insurance Brokerage Corporations',
 'plural': 'insurance brokerage corporations',
 'short': 'insurance brokerage corporation',
 'kw': 'insurance brokerage corporation nil t2',
 'h1': 'Nil T2 Filing for Insurance Brokerage Corporations',
 'title': 'Insurance Brokerage Corporation Nil T2',
 'desc': 'Premium money moving through a trust account is not the brokerage earning. What a year with no commission received costs to file.',
 'lede': 'A brokerage can pass premiums through a trust account all year and earn no commission of its own. Where no commission arrived, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for a Brokerage With No Commission Received',
 'intro': [
   'An insurance brokerage is the clearest case on this site of money moving without income. Premiums collected from a client belong to the insurer and are held in trust on the way through, so a brokerage can show a trust account with a great deal passing through it and a corporation that earned nothing at all. People read the trust balance as turnover and conclude the year cannot be nil. It can.',
   'What the return tests is what the corporation was paid for its own work: commission on a policy placed, a fee charged to a client instead of commission, a renewal or profit commission from an insurer, or an override on business placed through somebody else. None of those in the year, and the year is $300.00 plus HST per tax year. Premium money that only ever belonged to the insurer is not among them.',
 ],
 'why_h': 'Why a Brokerage With No Commission Files This Way',
 'why': [
   ('Built for the Year the Book Produced Nothing',
    'A return showing a trust balance, an operating balance and one share does not need an hour of anybody\'s time ahead of it.'),
   ('A Licence Can Be Held Before a Book Exists',
    'Each waiting year is $300.00 plus HST per tax year. Brokerages are commonly incorporated and licensed while the principal is still employed elsewhere.'),
   ('Commission Is Tested, Not Premium Flow',
    'Commission, client fees, renewal and profit commission and overrides get checked first, and a year holding any of them is routed elsewhere.'),
   ('Filed Before an Insurer Appoints You',
    'A binding authority, an agency appointment and an errors and omissions renewal all start with somebody reading the corporation.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves a Brokerage',
 'notnil_text': [
   'The unfiled year is usually the one before the first appointment, or one after a book was sold. In both the corporation is holding permissions and paying for cover while producing nothing: the licence, the errors and omissions policy, a management system subscription, perhaps a trust account that still has to be reconciled every month. None of that is revenue, and all of it is a reason the company was never thought of as needing a return.',
   'The reckoning comes from the regulator\'s side or the insurer\'s. An agency appointment, a binding authority or a renewal of errors and omissions cover can all require the corporation to be shown as it stands, and a buyer for the book will ask for the filings before anything else. Those stall on unfiled years, and the Canada Revenue Agency may by then have demanded the returns and assessed the corporation itself.',
 ],
 'notnil_boxes': [
   ('No Commission Does Not Mean No Year',
    'The fiscal year ends on its registered date whether the brokerage placed four hundred policies or none.'),
   ('Premiums in Trust Are Not Your Money',
    'Premium held for an insurer passes through the corporation. It is not revenue, and a year of nothing but that flow can still be nil.'),
   ('One Commission Ends It',
    'A single policy placed and paid on is revenue, and the year the commission arrived is an ordinary return.'),
   ('Insurers Check the Corporation First',
    'An agency appointment, a binding authority and a renewal of cover all read the company before they are granted.'),
 ],
 'sched_h': 'Schedules a Brokerage Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The operating balance, the trust balance with the matching amount owed to insurers, prepaid errors and omissions cover, any shareholder loan and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with the licence, the cover and any system subscription shown as the year\'s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'States who prepared the figures and whether an audit or a review was done, which for a small brokerage is usually neither.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a brokerage often catches a principal broker and a silent shareholder both.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, and on this page that is very often the year being filed.'),
   ('Schedule 8', 'Capital cost allowance', 'Only with equipment',
    'Appears where office equipment was bought. A brokerage that has bought none files none.'),
 ],
 'sched_boxes': [
   ('The Trust Balance Has a Matching Liability',
    'Premium held in trust appears as an asset and as the amount owed to the insurer. The two offset, and neither is income.'),
   ('A Client Fee Counts Like Commission',
    'Charging a client a fee instead of taking commission is still the corporation being paid, and that year is not nil.'),
   ('Profit Commission Arrives Late and Still Counts',
    'A profit or renewal commission paid on an earlier year\'s book is revenue in the year it reaches you.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to an insurance brokerage corporation that received no commission during the year. Reviewed 16 December 2026.',
 'proc_h': 'Filing the Years With No Commission',
 'proc_lede': 'Four steps, and the first separates your money from the insurer\'s.',
 'steps': [
   ('Ask What the Corporation Was Paid',
    'Commission on policies placed, fees charged instead of commission, renewal or profit commission, overrides. One of them and the year is a revenue year.'),
   ('Set the Trust Money Aside',
    'Premium held for an insurer is shown with the matching amount owed. It passes through the corporation and is not revenue in any year.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'What the corporation earned, not what passed through its trust account, ends a quiet year:',
 'geo_h': 'Insurance Brokerage Corporations Filed Across Canada',
 'svc_h': 'What a Brokerage Commonly Needs Alongside',
 'price_h': 'The Fee for a Year With No Commission',
 'price_text': 'No commission received in the year puts it at $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. Commission, a client fee, renewal or profit commission or an override anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years With No Commission',
 'strip': [
   ('Trust Flow Is Not Turnover', 'Premium held for an insurer was never the corporation\'s income.'),
   ('One Commission Ends It', 'A single policy paid on makes the year an ordinary return.'),
   ('Signed on Screen', 'A T183CORP for each tax year, signed wherever you are.'),
 ],
 'chk_yes': [
   'No commission was received on any policy placed',
   'No fee was charged to a client in place of commission',
   'No renewal or profit commission arrived from an insurer',
   'No override was received on business placed through another broker',
   'Nothing the corporation owns was sold, the book included',
 ],
 'chk_no': [
   'Commission arrived on a policy, a single small one included',
   'A client paid a placement or service fee',
   'An insurer paid renewal or profit commission on an earlier book',
   'An override arrived on another broker\'s business',
   'Part or all of the book of business was sold',
 ],
 'chk_both': [
   'The first tax year starts at incorporation, not at the first appointment',
   'Trust money is reported with the matching amount owed to insurers',
   'Prepaid errors and omissions cover is carried at each year end',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
   ('Our trust account had a lot moving through it. Can the year be nil?',
    'Yes. Premium held for an insurer is not the corporation\'s income. If no commission or fee reached the corporation, the year had no revenue in it.'),
   ('We are licensed but have no insurer appointment yet. File?',
    'Yes. The first tax year runs from the date on the certificate of incorporation to the first year end, appointment or no appointment.'),
   ('A profit commission landed on business we wrote two years ago. Which year?',
    'The year it reached you. It is revenue then, even though the policies it was calculated on belong to an earlier year.'),
   ('We charged a client a service fee instead of commission. Nil?',
    'No. The corporation was paid for its own work, so the year that fee arrived is an ordinary return.'),
   ('We sold the book and have been quiet since. Do those years still file?',
    'They do. The sale itself is a revenue year, and every year after it files too until the corporation is formally dissolved.'),
   ('A year of licence fees and errors and omissions cover only. What is the charge?',
    '$300.00 plus HST per tax year. Those are costs, so you have a loss to report and a nil revenue year at once.'),
   ('Does interest earned on the trust account change anything?',
    'It depends who is entitled to it. Where interest belongs to the corporation it is income and the year is not nil, so it is checked before anything is prepared.'),
   ('An override came through on another broker\'s placement. Does that count?',
    'Yes. An override is the corporation being paid, and the year it was received is a full return.'),
   ('Two years unfiled since we incorporated. Both at once?',
    'Yes, oldest first. On a brokerage the trust position has to tie out at each year end before the next year can open, so the order matters more here than it does for most corporations.'),
   ('Does the trust account have to be reconciled before you can file?',
    'The trust position at each year end does have to be known, because it goes on the return with the matching amount owed to insurers. Reconciling it is usually the one piece of work a quiet brokerage year still needs.'),
 ],
 'fee': FEE, 'overflow': OVER,
},


# ---------------------------------------------------------------- 4 of 5 ---
'music-recording-corporations': {
 'name': 'Music Recording Corporations',
 'plural': 'music recording corporations',
 'short': 'music recording corporation',
 'kw': 'music recording corporation nil t2',
 'h1': 'Nil T2 Filing for Music Recording Corporations',
 'title': 'Music Recording Corporation Nil T2',
 'desc': 'A catalogue earns while nobody works, so a royalty arriving makes the year an ordinary T2. Where none did, the year is filed as nil.',
 'lede': 'A recording corporation can hold masters for years without anybody in a studio. Where no royalty, advance or fee arrived, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for a Recording Corporation With No Royalties',
 'intro': [
   'A recording corporation is unusual on this site because it can earn without anybody doing anything. A catalogue of masters sits there and collects: streaming distributions, performance royalties, neighbouring rights, a sync fee when an old track turns up in an advertisement. The corporation can have no staff, no studio time booked and no release planned, and still be paid. So the usual question on these pages inverts. It is not whether anyone recorded anything. It is whether a payment arrived.',
   'That makes the dividing line sharp and worth stating plainly. A royalty of any size reaching the corporation in the year means the year is an ordinary T2, not a nil one, and it goes to gondaliyacpa.ca at $350.00 plus HST per year. A nil year is one where the catalogue genuinely paid nothing: masters recorded and never released, a release that earned below a distributor\'s payment threshold so nothing was remitted, or rights that have reverted to somebody else. Nothing in, and the year is $300.00 plus HST per tax year.',
 ],
 'why_h': 'Why a Recording Corporation With No Royalties Files This Way',
 'why': [
   ('Shaped for the Year the Catalogue Paid Nothing',
    'A return listing masters, a small balance and one share does not need an hour of anybody\'s time ahead of it.'),
   ('Unreleased Masters Can Sit for Years',
    'Each of those years is $300.00 plus HST per tax year. A record made and shelved does not stop the corporation\'s year from ending.'),
   ('Every Statement Is Read Before Anything Is Prepared',
    'Distributor statements, performing-rights payments, neighbouring rights, sync and advances get checked first, and a year holding any of them is routed elsewhere.'),
   ('Filed Before a Licence Is Negotiated',
    'A sync licence, a catalogue sale and a distribution deal all start with somebody reading the corporation.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves a Recording Corporation',
 'notnil_text': [
   'These corporations go quiet because the people in them moved on, not because anything was wound up. A record got made. It came out to nothing, or it never came out, and the company that owns it carried on existing with a cupboard of hard drives. Nobody files for a cupboard. The year end still landed on its registered date though, and the return behind it was due six months later however many streams were counted, including none.',
   'The problem appears at the moment the catalogue becomes worth something again. A music supervisor wants a sync licence and the paperwork has to show who owns the master. A publisher or a buyer wants the catalogue and asks for the corporation\'s filings first. A collecting society wants the registration brought up to date before it will release accumulated money. Any of those can stall on unfiled returns, and the Canada Revenue Agency may by then have demanded them and assessed the corporation on figures of its own.',
 ],
 'notnil_boxes': [
   ('No Sessions Does Not Mean No Year',
    'The fiscal year ends on its registered date whether the corporation released an album or shelved one.'),
   ('A Royalty of Any Size Ends It',
    'Streaming, performance, neighbouring rights, a sync fee, an advance. Any payment reaching the corporation makes that year an ordinary return.'),
   ('Owning Masters Is Not Earning From Them',
    'A catalogue nobody licensed and nobody streamed produced nothing, and a year of only that can be nil.'),
   ('Buyers and Supervisors Check the Company First',
    'A sync licence, a catalogue sale and a distribution agreement all read the corporation before they proceed.'),
 ],
 'sched_h': 'Schedules a Recording Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, recording equipment at its written-down value, any capitalised recording costs, the shareholder loan that paid for the sessions and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with any royalty, advance or sync fee placed in the year the corporation was paid it.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'States who prepared the figures and whether an audit or a review was done, which for an artist-owned corporation is neither.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a band\'s corporation can catch three or four members at once.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which is often the year a project was recorded and not released.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Recording and monitoring equipment is what this schedule is for, and it keeps depreciating through a year with nothing recorded.'),
 ],
 'sched_boxes': [
   ('An Advance Is Money Received',
    'A distributor\'s or label\'s advance reaches the corporation when it is paid, and that year is not nil even if nothing was released.'),
   ('Below the Payment Threshold Is Still Checked',
    'A distributor that holds a small balance rather than remitting it has not paid you. The statement is read before the year is called nil.'),
   ('Shelved Recording Costs Still Appear',
    'Studio time and mixing paid for in a year with no income give you a loss to report, not a year to skip.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to a music recording corporation that received no royalties, advances or fees during the year. Reviewed 16 December 2026.',
 'proc_h': 'Filing the Years the Catalogue Was Quiet',
 'proc_lede': 'Four steps. Nothing is prepared until every statement for the year has been read.',
 'steps': [
   ('Read Every Statement for the Year',
    'Distributor, performing rights, neighbouring rights, sync, publishing, advances. Any payment and the year is a revenue year.'),
   ('Establish Who Owns the Masters',
    'Rights that have reverted, been assigned or never been registered change what the corporation holds at the year end and what it can be paid for.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'A payment arriving, not a session happening, is what ends a quiet year here:',
 'geo_h': 'Music Recording Corporations Filed Across Canada',
 'svc_h': 'What a Recording Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year With No Royalties',
 'price_text': 'No royalty, advance or fee received in the year puts it at $300.00 plus HST per tax year, covering the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A streaming distribution, a performance or neighbouring-rights payment, a sync fee or an advance anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years the Catalogue Was Quiet',
 'strip': [
   ('Shelved Masters, Year Still Ends', 'The corporation files whether the record came out or not.'),
   ('Any Royalty Ends It', 'A payment of any size makes the year an ordinary return.'),
   ('Signed on Screen', 'A T183CORP for each tax year, signed from anywhere.'),
 ],
 'chk_yes': [
   'No streaming or download distribution was received',
   'No performance or neighbouring-rights payment arrived',
   'No sync or master-use fee was paid to the corporation',
   'No advance arrived from a label, distributor or publisher',
   'Nothing the corporation owns was sold, masters and equipment included',
 ],
 'chk_no': [
   'A distributor remitted streaming or download income',
   'A performing-rights or neighbouring-rights payment arrived',
   'A sync or master-use licence was paid for',
   'An advance was received against future releases',
   'A master, a catalogue or recording equipment was sold',
 ],
 'chk_both': [
   'The first tax year starts at incorporation, not at the first release',
   'Masters and equipment are carried at each year end until disposed of',
   'A shareholder loan that funded the sessions is reported every year',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
   ('We recorded an album and never released it. Does the corporation file?',
    'Yes. The first tax year runs from the date on the certificate of incorporation to the first year end, and a shelved record does not change that.'),
   ('Our catalogue earned about forty dollars in streaming. Is that still nil?',
    'No. A royalty of any size is money the corporation received, so that year is an ordinary return rather than a nil one.'),
   ('The distributor is holding a small balance and has not paid it out. Nil?',
    'It can be. Money held below a payment threshold has not reached the corporation, so the statement is read carefully before the year is called nil.'),
   ('A sync licence came through on an old track. Which year does it land in?',
    'The year the corporation was paid. The recording date and the release date do not matter to the return.'),
   ('Rights reverted to the artist personally. Does the corporation still file?',
    'Yes, for as long as it exists. Holding no rights at all does not dissolve it, and the years still have returns behind them.'),
   ('A year of studio costs and no income. What is the charge?',
    '$300.00 plus HST per tax year. Studio time and mixing paid for in a year nothing earned are that year\'s expenses, so the return reports a loss rather than an absence.'),
   ('A label paid us an advance and nothing has come out yet. Nil?',
    'No. The advance reached the corporation, and the year it arrived is a full return whatever happens to the release.'),
   ('Three band members each hold a quarter. Does that change the schedules?',
    'It brings in Schedule 50 for each of them, because it applies to any shareholder at ten per cent or more.'),
   ('Four years unfiled while the masters sat there. All at once?',
    'Yes, oldest first. Equipment values and recording costs carry from one year into the next, and where royalties restarted partway through the run, the year they restarted is the one that stops being nil.'),
   ('A publisher wants to buy the catalogue. Do the filings matter?',
    'Usually. A catalogue is bought out of the company that owns the masters, so a buyer\'s lawyers read the filing history before a price is agreed.'),
 ],
 'fee': FEE, 'overflow': OVER,
},

# ---------------------------------------------------------------- 5 of 5 ---
'esthetics-corporations': {
 'name': 'Esthetics Corporations',
 'plural': 'esthetics corporations',
 'short': 'esthetics corporation',
 'kw': 'esthetics corporation nil t2',
 'h1': 'Nil T2 Filing for Esthetics Corporations',
 'title': 'Esthetics Corporation Nil T2',
 'desc': 'Treatment beds and devices on finance through a closed year are costs, not income. What a year with no client paid for costs to file.',
 'lede': 'An esthetics corporation can carry financed equipment and a lease through a closed year. Where no client paid anything, the year is $300.00 plus HST per tax year.',
 'price_eyebrow': 'Flat Per Year',
 'intro_h': 'Nil T2 Filing for an Esthetics Corporation With No Clients',
 'intro': [
   'Esthetics corporations close quietly and expensively. The equipment is the reason: treatment beds, a steriliser, a light-based device bought on four or five years of finance against a room that was meant to be open the whole time. When the room closes the finance does not, so the corporation keeps paying, keeps the lease if it could not be assigned, and keeps reaching a year end every twelve months with nobody coming in.',
   'A year like that is reported rather than skipped. What would end it is a client paying: a treatment given, a course of sessions sold, a gift certificate bought, a room or chair let to a self-employed esthetician, a retail product sold off the shelf. Money reaching the corporation at any point in the year makes that year an ordinary return. None of it, and the year is $300.00 plus HST per tax year.',
 ],
 'why_h': 'Why an Esthetics Corporation With No Clients Files This Way',
 'why': [
   ('Built for the Year the Room Stayed Shut',
    'A closed studio has a short balance sheet and an empty revenue line, and a return of that shape needs no meeting ahead of it.'),
   ('Finance Outlasts the Closure',
    'Each year is $300.00 plus HST per tax year. Equipment finance commonly runs years past the month the room stopped taking bookings.'),
   ('What a Client Handed Over Is the Test',
    'Treatments, packages, gift certificates, room rent and retail sales get checked first, and a year holding any of them is routed elsewhere.'),
   ('Filed Before the Lease Is Settled',
    'Assigning a lease, selling the equipment and closing the finance all start with somebody reading the corporation.'),
 ],
 'notnil_h': 'Where an Unfiled Year Leaves an Esthetics Corporation',
 'notnil_text': [
   'Two things usually outlast an esthetics business, and neither of them looks like trading. One is the finance agreement on the equipment, which keeps collecting monthly from an account nobody is paying into. The other is whatever clients had already bought: courses of sessions and certificates that were paid for and never taken, which the corporation still owes even after the door is shut. A company carrying both of those is a company with a balance sheet, and a balance sheet reaches a year end every twelve months.',
   'It becomes urgent when somebody wants to end one of those obligations early. Settling the finance, assigning the lease to another tenant or handing unredeemed packages to a salon that will honour them all involve a counterparty who reads the company first. None of them proceeds smoothly against a filing record with years missing from it, and the Canada Revenue Agency can meanwhile demand those years and assess the corporation on figures of its own making.',
 ],
 'notnil_boxes': [
   ('A Dark Studio Still Reaches Its Year End',
    'The date the fiscal year closes is fixed at incorporation and does not move because the door stayed locked.'),
   ('Finance Payments Run the Wrong Way',
    'Money leaving monthly for equipment nobody is using is a cost, and a year made only of costs is reported as a loss.'),
   ('A Gift Certificate Sold Is Money In',
    'A package or certificate bought in the year reached the corporation then, whatever month the sessions were meant to land in.'),
   ('Every Exit Needs a Counterparty',
    'Settling finance early, assigning a lease or transferring unredeemed packages each depend on somebody who will look at the company first.'),
 ],
 'sched_h': 'Schedules an Esthetics Corporation Files',
 'sched_rows': [
   ('Schedule 100', 'Balance sheet information', 'Yes',
    'The bank balance, the fit-out and treatment equipment, what is still owed on the finance, any packages sold but not yet delivered, and the shares.'),
   ('Schedule 125', 'Income statement information', 'Yes',
    'Revenue at nil, with rent, finance interest and insurance shown as the year\'s expenses.'),
   ('Schedule 141', 'Notes checklist', 'Yes',
    'Records the name of whoever put the figures together and confirms that no audit and no review were performed, which is the normal answer for a single studio.'),
   ('Schedule 50', 'Shareholder information', 'Usually',
    'Comes in at the ten per cent mark, which on a studio normally means the owner and sometimes a partner who put money in.'),
   ('Schedule 24', 'First-time filer information', 'First return only',
    'Attaches to the first return after incorporation, which matters where a studio was incorporated and fitted out before it opened.'),
   ('Schedule 8', 'Capital cost allowance', 'Usually',
    'Runs where the studio was fitted out, because leasehold improvements and treatment equipment both belong here and both outlast the trading.'),
 ],
 'sched_boxes': [
   ('Unredeemed Packages Are Still a Liability',
    'Sessions paid for and never taken are owed to the client. They sit on the balance sheet, not in the revenue line of the year they are finally used.'),
   ('A Lease You Could Not Assign Keeps Running',
    'Rent on a room nobody entered is the single largest cost on most of these years, and it is deductible in full.'),
   ('Letting the Room Out Ends the Nil Year',
    'Rent from a self-employed esthetician using your space is the corporation being paid, so that year is not nil.'),
 ],
 'sched_note': 'Source: the schedules a T2 carries, applied to an esthetics corporation that took nothing from a client during the year. Reviewed 16 December 2026.',
 'proc_h': 'Filing the Years After the Room Closed',
 'proc_lede': 'Four steps. The first one is about money in, not about the room.',
 'steps': [
   ('Ask Who Paid, and For What',
    'Treatments, courses of sessions, gift certificates, room or chair rent, retail product. One of them and the year is a revenue year.'),
   ('Account for Anything Already Paid For',
    'Packages and certificates sold in an earlier year are sessions the corporation still owes. They are carried as a liability rather than counted again.'),
   ('Confirm the Year-End the Agency Holds',
    'A return filed against the wrong fiscal year end is rejected at transmission, so the date on file is checked before anything is prepared.'),
   ('Sign and Transmit',
    'You sign one T183CORP for each tax year. The CRA confirmation is emailed within 3 business days.'),
 ],
 'proc_note': 'What a client handed over, not what the room was doing, decides the year:',
 'geo_h': 'Esthetics Corporations Filed Across Canada',
 'svc_h': 'What an Esthetics Corporation Commonly Needs Alongside',
 'price_h': 'The Fee for a Year the Studio Took Nothing',
 'price_text': 'A year in which no client handed the corporation anything is $300.00 plus HST per tax year. That covers the T2, the GIFI schedules, Schedule 50, Schedule 24 where it is a first return, CPA review and electronic filing. A treatment, a package, a gift certificate, room rent or a retail sale anywhere in that year takes it out of nil and over to gondaliyacpa.ca at $350.00 plus HST per year.',
 'cta_h': 'File the Years After the Room Closed',
 'strip': [
   ('Closed All Year, Still Filed', 'A locked door does not end the corporation or the years behind it.'),
   ('A Certificate Sold Ends It', 'Money for future sessions arrived in the year it was paid.'),
   ('Signed on Screen', 'A T183CORP for each tax year, signed wherever you are.'),
 ],
 'chk_yes': [
   'No treatment was paid for by a client in the year',
   'No course of sessions or package was sold',
   'No gift certificate was bought from the corporation',
   'No room, chair or bed was let to anybody for rent',
   'No fit-out, device or shelf stock was disposed of during the year',
 ],
 'chk_no': [
   'A client paid for a treatment, a single one included',
   'A package or course of sessions was sold',
   'A gift certificate was bought, whatever month it was redeemed',
   'A self-employed esthetician paid to use a room or a chair',
   'A bed, a device or retail product stock was sold',
 ],
 'chk_both': [
   'Your first tax year began the day the company did, before any fit-out',
   'Equipment carries a written-down value at every year end',
   'Finance still owed on equipment is reported until it clears',
   'Every unfiled year stays open until its return is transmitted',
   'Returns go oldest first so the opening balances line up',
 ],
 'faq': [
   ('The studio closed but the equipment finance runs on. Do we still file?',
    'Yes. Finance payments are costs, not income, and the corporation files for every year it exists until it is formally dissolved.'),
   ('Nobody came in all year. Is that a nil return?',
    'It can be. No treatment paid for, no package or certificate sold and nothing off the retail shelf means the year had no revenue, even though the lease and the finance ran the whole way through it.'),
   ('We sold gift certificates in December that nobody has used. Nil?',
    'No. The money reached the corporation when the certificates were bought, so that year is an ordinary return.'),
   ('Another esthetician rents our back room. Does that end the nil year?',
    'Yes. Rent from somebody using your space is the corporation being paid, and the year it arrived is a full return.'),
   ('Our laser sat unused for the whole year. Does it go on the return?',
    'It does, at its written-down value. A device earns nothing sitting idle but it is still an asset of the corporation, and whatever is still owed on it is reported next to it.'),
   ('We sold the beds and the steriliser when we closed. Which year?',
    'Whichever year the buyer paid in. Selling the fit-out is a disposal, and a disposal puts revenue into a year that had no clients in it.'),
   ('A year of rent and finance payments only. What is the charge?',
    '$300.00 plus HST per tax year. Only the interest on equipment finance is an expense; the principal you repay reduces what the corporation owes and is reported on the balance sheet side instead.'),
   ('I went to work at somebody else\'s salon. Does my corporation still file?',
    'Yes. Being paid personally somewhere else is yours, not the corporation\'s, and the corporation files for each year it exists.'),
   ('Two years unfiled since we shut. Can they go together?',
    'Yes, oldest first. The finance balance falls year by year as it is repaid, so the years have to be prepared in order for those figures to come out right.'),
   ('We want to close the company once the finance clears. What comes first?',
    'The returns. A clearance certificate cannot be requested while any year is open, and the equipment is reported in whichever year it is finally sold or written off, which is often after the finance has been settled.'),
 ],
 'fee': FEE, 'overflow': OVER,
},

}

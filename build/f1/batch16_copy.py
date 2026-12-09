# -*- coding: utf-8 -*-
"""Family 1 batch 16: the four footer labels that still had no page of their own.

WHAT THIS BATCH IS. The footer's "Industries" column lists twelve labels. After
batch 14 and 15, seven resolved to a page with that exact name. Five did not,
and they are not the same problem:

  Consulting            only dormant-consulting-corporations was live
  IT and Tech           only dormant-it-consulting-corporations was live
  Law Professional      only inactive-law-professional-corporations was live
  Trucking              only inactive-trucking-corporations was live
  Medical Professional  medicine-professional-corporations IS the page

The first four are built here. Medical Professional is not, and the reason is
in decisions.md: "medicine professional corporation" is the term the College
authorises in Ontario and "medical" is the colloquial form of the same thing.
A second page would be one topic twice. The footer label points at the live
medicine page instead.

THE HARD PART IS NOT THE WRITING, IT IS THE OVERLAP. Each of these four has a
live sibling carrying a dormant- or inactive- prefix, and those siblings are
not thin. inactive-trucking already covers parked plates, IFTA accounts,
insurance running and capital cost allowance in a dormant year.
inactive-law-professional already covers trust-to-general draws, a contingency
file settling late and referral fees. dormant-it-consulting already covers the
bench between contracts, the workstation still on the books and the six-dollar
cloud account.

So the base forms take the OTHER half of the lifecycle. The prefixed pages are
about a business that stopped. These four are about one that has not started,
or that is held alongside other work:

  consulting        incorporated ahead of a first engagement, or held while the
                    consultant is on a client payroll or inside a non-compete
  it-consulting     the technology corporation that has not earned yet: code
                    written and not sold, an app live with no payout
  law-professional  the certificate taken out before the practice, or carried
                    while the lawyer is employed, in government or on leave
  trucking          the truck bought and financed before the first load, or the
                    driver running under somebody else's authority on a T4

Each page was also given receipts its sibling does not discuss, because the
receipt that ends a nil year is what the reader actually came for:

  consulting        a retainer taken, a subcontract through a prime contractor
  it-consulting     an app-store or platform payout, sponsorship, an affiliate
                    payment, a grant or credit paid in cash
  law-professional  a disbursement recovered, an escrow or undertaking released
                    to the corporation rather than held for a client
  trucking          the first carrier settlement, a deposit forfeited to the
                    corporation, a trailer let out to another operator

CONSULTING IS OFF-PLAN. Appendix A has no bare consulting-corporations token.
Token #1 is dormant-consulting-corporations and every other consulting entry is
prefixed (spousal-, single-director-, federal-, non-resident-owned-,
immigrant-founder-). The bare form is built because the footer asks for it, and
is logged as an off-plan addition beside numbered-corporations from batch 14.
The other three are Appendix A tokens #8, #49 and #3.

THE FEE WORDING. As batches 13 to 15: "$300.00 plus HST per tax year", the
family form, in full every time. The 'fee' and 'overflow' keys stay the
migration's mechanism.
"""

FEE = '$300.00 plus HST per tax year'
OVER = '$350.00 plus HST per year'
REVIEWED = 'Reviewed 8 December 2026.'

BATCH16 = {}

BATCH16['consulting-corporations'] = {
    'name': 'Consulting Corporations',
    'short': 'consulting corporation',
    'plural': 'consulting corporations',
    'kw': 'consulting corporation nil t2',
    'title': 'Nil T2 Filing for Consulting Corporations',
    'desc': 'A consulting corporation can exist for a year before its first '
            'engagement, or beside a salary. Why a retainer ends a nil year, '
            'and what a quiet one costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Consulting Corporations',
    'lede': 'The company can be ready long before the work is. Where no '
            'engagement was billed and no retainer was taken, the year costs '
            + FEE + '.',
    'intro_h': 'Nil T2 Filing Before the First Engagement, or Beside a Salary',
    'intro': [
        'A consulting corporation is often incorporated in advance of the work '
        'rather than because of it. A client asks to contract with a company '
        'instead of a person, so one is set up while the statement of work is '
        'still being negotiated. A consultant leaving a firm incorporates '
        'early and then spends a year inside a non-competition period. Someone '
        'takes a staff position and keeps the company in place for the '
        'independent work they intend to return to.',
        'In each of those cases the corporation exists for a full fiscal year '
        'without earning. That is a nil year, and nil is a narrower test than '
        'it sounds. It is not about whether you worked; it is about whether '
        'the corporation was paid. A retainer taken against future advice, a '
        'day subcontracted through another firm, or a share of a fee billed by '
        'a prime contractor are all money reaching the company, and a year '
        'with any of them in it is a full return rather than a nil one.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Consulting Corporation',
    'notnil_boxes': [
        ('Incorporating Starts the Clock',
         'The first tax year begins at incorporation, not at the first '
         'invoice, and it ends on its own date whether or not work has begun.'),
        ('A Retainer Is Money Received',
         'A payment held against advice not yet given has still reached the '
         'corporation, and the year it arrived is not nil.'),
        ('Salary Is Yours, Not the Company’s',
         'Being employed while the corporation waits puts the income on your '
         'personal return and leaves the corporate year capable of being nil.'),
        ('Clients Check Standing Before Contracting',
         'A procurement team, an insurer or a prime contractor will ask about '
         'the corporation before the first engagement is signed.'),
    ],
    'notnil_text': [
        'The year before the work starts is the one most often missed, because '
        'nothing about it feels like a year of business. There is no client, '
        'no invoice and no bank activity beyond the incorporation fee. The '
        'corporation exists from the day it was registered, so its first '
        'fiscal year end arrives on schedule and the return falls due six '
        'months later, often before a single engagement has been signed.',
        'It surfaces at the worst possible moment, which is the moment the '
        'company is finally needed. A client wants a supplier number, a prime '
        'contractor wants proof of standing before subcontracting, or an '
        'insurer wants the corporation on paper before binding a policy. Any '
        'of those can stall while outstanding returns are filed, and the '
        'Canada Revenue Agency can issue a demand and assess the corporation '
        'on its own figures in the meantime.',
    ],
    'sched_h': 'Schedules a Consulting Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'The bank balance, incorporation costs, any computer or equipment '
         'bought before the first engagement, any shareholder loan, and the '
         'shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any retainer, subcontract share or fee split '
         'entered against the year the corporation received it.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and that no audit or review was '
         'performed, which is the usual position for a single-consultant '
         'company.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more, which on a '
         'consulting corporation is normally the consultant alone.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which for this page '
         'is very often the year in question.'),
        ('Schedule 8', 'Capital cost allowance', 'Only with equipment',
         'Filed where a computer or office equipment was bought by the '
         'corporation. A company that has bought nothing yet files none.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'consulting corporation that has not yet billed an '
                  'engagement. ' + REVIEWED,
    'sched_boxes': [
        ('Incorporation Costs Sit on the Balance Sheet',
         'The registry fee and the legal cost of setting the company up belong '
         'to the corporation and appear in its first return, which is often '
         'the only figure in it.'),
        ('A Non-Competition Period Is Still a Tax Year',
         'A year spent contractually unable to work is a year the corporation '
         'existed, so it ends and it owes a return like any other.'),
        ('Proposal Costs Are Not Revenue',
         'Money spent chasing an engagement that was never won is cost. Only '
         'money arriving decides whether the year stops being nil.'),
    ],
    'chk_yes': [
        'No engagement, day rate or deliverable was invoiced',
        'No retainer or advance was received against future work',
        'No share of a fee came through a prime contractor or another firm',
        'No training, speaking or writing was paid for through the company',
        'Nothing the corporation owns was sold or transferred for value',
    ],
    'chk_no': [
        'An engagement was invoiced, however short',
        'A retainer or deposit was received before the work began',
        'A day was subcontracted through another firm for a fee',
        'A workshop, talk or article was paid for through the corporation',
        'A commission, affiliate payment or finder’s fee arrived',
    ],
    'chk_both': [
        'The first tax year starts at incorporation, not at the first invoice',
        'Incorporation costs and any equipment are reported at each year end',
        'A shareholder loan carries forward until it is repaid or forgiven',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so the opening balances line up',
    ],
    'why_h': 'Why a Waiting Consulting Corporation Files This Way',
    'why': [
        ('Built for the Year Before the Work',
         'The service assumes a company that has billed nothing. There is no '
         'discovery call in front of a return that reports a bank balance and '
         'a share.'),
        ('A Non-Compete Can Outlast a Year End',
         'Each quiet year costs ' + FEE + '. A restriction measured in months '
         'routinely crosses two fiscal year ends rather than one.'),
        ('Receipts Are Tested, Not Effort',
         'Retainers, subcontract shares and fee splits are checked before '
         'anything is charged. A year with any of them is routed to the right '
         'service.'),
        ('Filed Before the First Client Asks',
         'Supplier onboarding and professional insurance both look at the '
         'corporation, and both go faster when its filings are complete.'),
    ],
    'strip': [
        ('Registered, Not Yet Trading',
         'The clock starts at incorporation.'),
        ('A Retainer Ends It',
         'Money held against future advice is still received.'),
        ('One Form Per Year',
         'A T183CORP for each tax year, signed online.'),
    ],
    'svc_h': 'What a Consulting Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years Before the Engagements Started',
    'proc_lede': 'Four steps. Every way a consultancy can be paid is checked '
                 'before a year is called nil.',
    'proc_note': 'Money reaching the company, not work done, ends a quiet '
                 'year:',
    'steps': [
        ('Check Every Route Money Could Have Taken',
         'Direct invoices, retainers, subcontract shares through a prime, fee '
         'splits and paid speaking or writing are each tested. One of them '
         'makes the year a revenue year.'),
        ('Date the First Tax Year From the Registry',
         'The first year runs from the date on the certificate of '
         'incorporation, which is frequently months earlier than the owner '
         'remembers and sets everything that follows.'),
        ('Match the Year-End to the CRA Record',
         'A first year end is set when the corporation registers and is often '
         'not the date the owner expects, so it is confirmed before anything '
         'is prepared.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year With No Engagement',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which the corporation billed nothing is ' + FEE +
                  '. That covers the T2, the GIFI schedules, Schedule 50, '
                  'Schedule 24 on a first return, CPA review and electronic '
                  'filing. A year with a retainer, a subcontract share or an '
                  'invoice in it is not nil and moves to gondaliyacpa.ca at '
                  + OVER + '.',
    'geo_h': 'Consulting Corporations Filed Across Canada',
    'cta_h': 'File the Years the Company Was Waiting',
    'faq': [
        ('We incorporated last year and have not signed a client yet. File?',
         'Yes. The first tax year runs from the date of incorporation to the '
         'first year end, so it exists and the return is owed even with no '
         'client on the books.'),
        ('A client paid a deposit before the project started. Is it nil?',
         'No. The deposit reached the corporation, so the year it arrived is a '
         'full return rather than a nil one, whatever stage the work was at.'),
        ('I was on staff somewhere else all year. Does the company file?',
         'It does. Your salary is personal income and belongs on your own '
         'return. The corporation existed alongside it and owes a T2 for the '
         'year regardless.'),
        ('I was inside a non-competition period. Does that excuse the year?',
         'No. Being unable to work is not the same as not existing. The '
         'corporation reached a year end during the restriction and the return '
         'is owed for that year.'),
        ('I billed a day through a friend’s firm. Does that count?',
         'Yes, if the fee reached your corporation. A share passed to the '
         'company by a prime contractor or another firm is revenue, and the '
         'year it was received is a full T2.'),
        ('Are the incorporation costs a deduction in that first year?',
         'They belong to the corporation and appear in its first return. They '
         'are costs rather than revenue, so they do not stop the year being '
         'nil for this purpose.'),
        ('How is this different from a dormant consulting corporation?',
         'A dormant consultancy had engagements and they stopped. This page is '
         'the other end: a company registered before the work, or held beside '
         'employment, which has not started billing yet.'),
        ('We have three unfiled years from before launch. All at once?',
         'Yes. They are prepared from the earliest forward, so the '
         'incorporation costs and any equipment carry into the opening figures '
         'of the year that follows.'),
        ('Can one signature cover all of the outstanding years?',
         'No. Each year is transmitted on its own and carries its own '
         'T183CORP, so three outstanding years mean three forms, signed '
         'online in one sitting.'),
        ('We decided not to go ahead at all. What happens to the company?',
         'Every outstanding year is filed, anything the corporation owns is '
         'dealt with, and a clearance certificate is requested last. Unfiled '
         'years stop that sequence before it starts.'),
    ],
}

BATCH16['it-consulting-corporations'] = {
    'name': 'IT Consulting Corporations',
    'short': 'IT consulting corporation',
    'plural': 'IT consulting corporations',
    'kw': 'it consulting corporation nil t2',
    'title': 'Nil T2 Filing for IT Consulting Corporations',
    'desc': 'A technology corporation can write code for a year and earn '
            'nothing. Why the first platform payout ends a nil year, and what '
            'a pre-revenue one costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for IT Consulting Corporations',
    'lede': 'Shipping is not the same as earning. Where nothing was invoiced '
            'and no platform paid out, the year costs ' + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Technology Company That Has Not Earned Yet',
    'intro': [
        'A technology corporation can be busy for a year and still have a nil '
        'one. Code gets written, a product reaches beta, an application goes '
        'into a store, and none of that is revenue until somebody pays. The '
        'same is true of the corporation incorporated ahead of a first '
        'contract, and of the one a developer keeps in place while taking a '
        'salaried role, intending to return to independent work later.',
        'What ends the quiet year in this trade is unusually easy to miss, '
        'because it rarely looks like an invoice. A platform remits a payout '
        'for in-app purchases. A sponsorship arrives against an open-source '
        'project. An affiliate link pays out, or a grant is received in cash '
        'rather than as a credit. Every one of those is money reaching the '
        'corporation, and the year it arrives is a full return rather than a '
        'nil one.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Technology Corporation',
    'notnil_boxes': [
        ('Shipped Is Not Sold',
         'A product in a store with no purchases produces no revenue, so the '
         'year it launched can still be a nil year.'),
        ('A Platform Payout Is Revenue',
         'A remittance from an app store, marketplace or ad network is money '
         'received by the corporation, however small the amount.'),
        ('Sponsorship Counts the Same Way',
         'Money given to support an open-source project reaches the company '
         'that maintains it, and the year it arrives is not nil.'),
        ('Acquirers Read the Filings First',
         'Any conversation about buying the company, the product or the code '
         'starts with what the corporation has filed.'),
    ],
    'notnil_text': [
        'The pre-revenue year is easy to leave unfiled because the work feels '
        'like the business. Commits land, users sign up, a roadmap moves, and '
        'nothing about any of it generates a tax document. The corporation '
        'reached its fiscal year end somewhere in the middle of all that, and '
        'its return fell due six months later with nothing in it but costs and '
        'a share balance.',
        'The gap tends to matter when the work finally pays. An acquirer, an '
        'investor or an accelerator wants the corporate history. A platform '
        'asks for business details before it will remit. The Canada Revenue '
        'Agency can issue a demand and assess the corporation on figures of '
        'its own while any of that is in progress, and the outstanding years '
        'then have to be filed in order and at speed.',
    ],
    'sched_h': 'Schedules a Technology Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'Workstations and servers owned, software licences bought outright, '
         'any development cost that was capitalised, any shareholder loan, and '
         'the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any platform payout, sponsorship or affiliate '
         'payment entered against the year it was received.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and on what basis, which matters '
         'where an investor or accelerator has asked for statements.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more, which '
         'covers the solo founder and the two-founder company alike.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which for a product '
         'company is usually a year of building and no selling.'),
        ('Schedule 8', 'Capital cost allowance', 'Usually',
         'Filed where hardware or purchased software sits on the books. A '
         'company running entirely on monthly services may have none.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'technology corporation that received no payment in the '
                  'year. ' + REVIEWED,
    'sched_boxes': [
        ('Code Is Not an Asset Until It Is Capitalised',
         'Development written off as it is incurred leaves nothing on the '
         'balance sheet. Development capitalised appears there and carries '
         'into the following year.'),
        ('Credits Are Not Cash',
         'Cloud or platform credits that can only be spent with the provider '
         'are not a payment to the corporation. A grant paid in money is.'),
        ('Users Are Not Revenue',
         'A free product with a large number of accounts is still a product '
         'nobody has paid for, and the year stays nil until somebody does.'),
    ],
    'chk_yes': [
        'No client, licence or subscription was invoiced to anybody',
        'No app store, marketplace or ad network remitted a payout',
        'No sponsorship, donation or affiliate payment was received',
        'No grant or rebate was paid to the corporation in cash',
        'No hardware, domain or code was sold or transferred for value',
    ],
    'chk_no': [
        'A client was invoiced, for work of any size',
        'A platform remitted earnings, however small the amount',
        'Sponsorship or a donation reached the corporation',
        'An affiliate or referral link paid out',
        'A grant, rebate or prize was received as money',
    ],
    'chk_both': [
        'A year of building with no sales still ends and still owes a return',
        'Hardware and purchased licences are reported at every year end',
        'Capitalised development carries forward from one year to the next',
        'Every unfiled year stays open until its return is transmitted',
        'Returns are filed oldest first so the opening balances line up',
    ],
    'why_h': 'Why a Pre-Revenue Technology Corporation Files This Way',
    'why': [
        ('Built for the Year Before the First Payout',
         'The service assumes a company that received nothing. The return '
         'reports equipment, a loan and a share balance, and that is all of '
         'it.'),
        ('Building Takes More Than One Year',
         'Each quiet year costs ' + FEE + '. A product that takes two years to '
         'reach its first paying customer is two returns, not an exception.'),
        ('Payouts Are Tested Before Anything Is Charged',
         'Store remittances, sponsorship, affiliate payments and cash grants '
         'are each checked, because any one of them means a different service '
         'applies.'),
        ('Filed Because Diligence Will Ask',
         'An acquirer, an investor or an accelerator reads the corporate '
         'filings early, and a gap there is the kind that slows a deal.'),
    ],
    'strip': [
        ('Shipped, Not Paid',
         'A launch with no purchases is still a nil year.'),
        ('One Payout Ends It',
         'A platform remittance is revenue like any other.'),
        ('A Form For Each Year',
         'One T183CORP per tax year, signed online.'),
    ],
    'svc_h': 'What a Technology Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years Before the Product Paid',
    'proc_lede': 'Four steps. Every way a technology company can be paid is '
                 'checked before a year is called nil.',
    'proc_note': 'A payment received, not a release shipped, ends a quiet '
                 'year:',
    'steps': [
        ('Check Every Platform That Could Have Paid',
         'App stores, marketplaces, ad networks, sponsorship platforms and '
         'affiliate programmes are each tested. A payout from any of them '
         'makes the year a revenue year.'),
        ('Decide What Was Capitalised and What Was Not',
         'Development written off as incurred leaves the balance sheet empty. '
         'Development capitalised sits there as an asset and carries into the '
         'next year, so the treatment is settled before the figures are set.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which on a company incorporated in a hurry is often not the '
         'date the founder assumes.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year Before the First Payment',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which nothing was received is ' + FEE +
                  ', however much was built in it. That covers the T2, the '
                  'GIFI schedules, Schedule 50, Schedule 24 on a first '
                  'return, Schedule 8 where hardware is owned, CPA review and '
                  'electronic filing. A year with a payout, a sponsorship or '
                  'an invoice in it is not nil and moves to gondaliyacpa.ca at '
                  + OVER + '.',
    'geo_h': 'IT Consulting Corporations Filed Across Canada',
    'cta_h': 'File the Years Before the Product Paid',
    'faq': [
        ('We shipped the app but nobody has paid. Is that year nil?',
         'It can be. A launch is not a sale. The year stays nil until a '
         'platform remits something or a customer pays, whichever happens '
         'first.'),
        ('The store paid out about forty dollars. Does that break it?',
         'Yes. A remittance is revenue of the corporation regardless of size, '
         'so that year is a full T2 handled at ' + OVER + '.'),
        ('Someone sponsors our open-source project. Does that count?',
         'If the money reaches the corporation, it does. Sponsorship is '
         'income in the year it is received, whatever it was given for.'),
        ('We received cloud credits, not money. Is the year still nil?',
         'Credits that can only be spent with the provider are not a payment '
         'to the corporation, so they leave the year nil. A grant paid in '
         'cash does not.'),
        ('Should the development work be capitalised or written off?',
         'Either can be right, and the choice changes the balance sheet rather '
         'than whether the year was nil. It is settled before the figures are '
         'prepared, because it carries into every year after.'),
        ('I took a salaried job while the company kept building. Does it file?',
         'Yes. The salary is personal income on your own return. The '
         'corporation existed through the year and owes a T2 for it.'),
        ('How is this different from a dormant IT consulting corporation?',
         'A dormant IT company had contracts and is between them or past them. '
         'This page is the company that has not been paid yet at all, where '
         'the first platform payout is the event that matters.'),
        ('Two years of building went unfiled. Can both be caught up?',
         'Yes, both together. They are prepared from the earlier one forward '
         'so the equipment and any capitalised development open the year that '
         'follows.'),
        ('Do we sign once for both years or once each?',
         'Once each. The T183CORP authorises a single transmission for a '
         'single tax year, so two outstanding years mean two forms.'),
        ('We are shutting the product down. What order does that take?',
         'Returns before anything else, in date order. Hardware, domains and '
         'any capitalised development are disposed of in whichever year that '
         'actually happens, and that year may well stop being nil as a '
         'result. The clearance certificate is the last thing asked for, not '
         'the first.'),
    ],
}

BATCH16['law-professional-corporations'] = {
    'name': 'Law Professional Corporations',
    'short': 'law professional corporation',
    'plural': 'law professional corporations',
    'kw': 'law professional corporation nil t2',
    'title': 'Nil T2 Filing for Law Professional Corporations',
    'desc': 'A law corporation can hold its certificate for a year before the '
            'first account. Why a recovered disbursement ends a nil year, and '
            'what a quiet one costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Law Professional Corporations',
    'lede': 'The certificate can come years before the practice does. Where no '
            'account was rendered and nothing was recovered, the year costs '
            + FEE + '.',
    'intro_h': 'Nil T2 Filing for a Law Corporation That Rendered No Account',
    'intro': [
        'A law professional corporation is frequently set up before it is '
        'used. A lawyer takes out the certificate of authorization on being '
        'called, intending to go out on their own eventually, and then spends '
        'two or three years employed at a firm. Another is carried through a '
        'parental leave, a secondment into government or a term as in-house '
        'counsel, with the certificate renewed each year and no file opened '
        'under it.',
        'Everything turns on one account. Client money held in trust is never '
        'the corporation’s, however large the balance sitting there, '
        'so the only question worth asking is what was credited to the general '
        'account during the year: an account rendered, a disbursement '
        'recovered after being advanced, a fee shared by another firm, or '
        'funds released out of an escrow to the company rather than to the '
        'client.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Law Professional Corporation',
    'notnil_boxes': [
        ('The Certificate Is Not the Return',
         'The annual filing a law society requires says nothing to the Canada '
         'Revenue Agency, and neither one stands in for the other.'),
        ('A Recovered Disbursement Is a Receipt',
         'Money advanced on a file and later repaid comes back into the '
         'corporation, and the year it does is not a nil year.'),
        ('Two Records, Neither Reconciled',
         'The law society tracks the certificate and the Agency tracks the '
         'return. Being current with one tells you nothing about the other.'),
        ('Practice Insurance Asks About the Company',
         'Starting to practise through the corporation brings coverage and '
         'standing questions that reach the filing history.'),
    ],
    'notnil_text': [
        'The years before a practice starts are quiet in a way that leaves no '
        'trace. The certificate is renewed, a registered office address is '
        'maintained, and otherwise nothing happens inside the company at all. '
        'Its fiscal year end arrives regardless, and the return falls due six '
        'months afterwards whether or not a single matter has been opened '
        'under the corporation.',
        'What brings it to the surface is the decision to finally use the '
        'company. Insurance, a trust account application, a lease or a lender '
        'will all look at the corporation, and the regulator keeps its own '
        'record that is separate from the tax one. The Canada Revenue Agency '
        'can also demand the missing returns and assess the corporation on '
        'figures of its own while the practice is being set up.',
    ],
    'sched_h': 'Schedules a Law Professional Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'The general account balance, any library or equipment bought by the '
         'corporation, prepaid insurance or certificate fees, any shareholder '
         'loan, and the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any account rendered or disbursement recovered '
         'entered against the year the corporation received it.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and that no audit or review was '
         'performed, which is the usual position for a single-lawyer company.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more. A law '
         'professional corporation is normally held by the practitioner.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which here is often '
         'years before the first account is rendered.'),
        ('Schedule 8', 'Capital cost allowance', 'Only with equipment',
         'Filed where the corporation bought a computer, furniture or a '
         'library. A company holding only a certificate files none.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a law '
                  'professional corporation that rendered no account in the '
                  'year. ' + REVIEWED,
    'sched_boxes': [
        ('Client Money Is Never Corporate Money',
         'Funds held for a client belong to the client. They are not revenue '
         'and they are not an asset of the corporation while they are held.'),
        ('A Prepaid Certificate Is an Asset',
         'A fee paid for a term running past the year end is carried forward '
         'rather than consumed in one year, and it appears on the balance '
         'sheet until the term ends.'),
        ('The Regulator and the Agency Keep Separate Records',
         'Being in good standing with a law society says nothing about whether '
         'the corporation has filed, and the two are never reconciled for you.'),
    ],
    'chk_yes': [
        'No account was rendered to any client through the corporation',
        'No disbursement advanced on a file was recovered',
        'Nothing was released to the corporation out of an escrow',
        'No fee was shared with the corporation by another firm',
        'No equipment, library or furniture was sold for value',
    ],
    'chk_no': [
        'An account was rendered, however small',
        'A disbursement advanced earlier was repaid into the corporation',
        'Funds held under an undertaking were released to the company',
        'Another firm paid a share of a fee to the corporation',
        'Equipment or a library the corporation owns was sold',
    ],
    'chk_both': [
        'A certificate renewed each year files nothing with the Agency',
        'The general account balance appears in every return',
        'Prepaid insurance and certificate terms sit as assets until they run out',
        'An outstanding year blocks a clearance certificate on dissolution',
        'Earlier years set the opening figures for the ones after them',
    ],
    'why_h': 'Why a Law Corporation Before Practice Files This Way',
    'why': [
        ('Built for the Year With No Account',
         'The service assumes a corporation that rendered nothing. There is no '
         'discovery call in front of a return reporting a certificate and a '
         'share balance.'),
        ('A Certificate Can Sit for Years',
         'Each quiet year costs ' + FEE + '. Three years at a firm before '
         'going out on your own is three returns, which is an ordinary '
         'pattern rather than an exception.'),
        ('The Certificate Is Not Evidence Either Way',
         'A current certificate does not make a year active and a lapsed one '
         'does not close it. Only the general account answers the question.'),
        ('Filed Before the Practice Opens',
         'Insurance, a trust account and a lease all look at the corporation, '
         'and all three go more smoothly with its filings complete.'),
    ],
    'strip': [
        ('Certificate Held, Nothing Rendered',
         'Holding the certificate is not practising through it.'),
        ('A Recovery Ends It',
         'A disbursement repaid is money received.'),
        ('One Form Per Year',
         'A T183CORP for each tax year, signed online.'),
    ],
    'svc_h': 'What a Law Professional Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years Before the First Account',
    'proc_lede': 'Four steps, and the first one asks what the general '
                 'account did rather than what the lawyer did.',
    'proc_note': 'An account rendered or a recovery banked ends a quiet year:',
    'steps': [
        ('Read the General Account, Not the Diary',
         'Every credit to the corporation general account is examined. A busy '
         'year at a firm leaves that account untouched, and an untouched '
         'account is what a nil year looks like.'),
        ('Trace Anything That Came Out of Trust',
         'Client funds are not corporate funds, so what matters is whether '
         'anything moved from trust or escrow to the corporation itself '
         'rather than back to the client.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which on a corporation that has never traded is often not '
         'the date the owner expects.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year Without an Account',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which the corporation rendered nothing is ' + FEE +
                  '. That covers the T2, the GIFI schedules, Schedule 50, '
                  'Schedule 24 on a first return, CPA review and electronic '
                  'filing. A year with an account, a recovered disbursement or '
                  'a fee share in it is not nil and moves to gondaliyacpa.ca '
                  'at ' + OVER + '.',
    'geo_h': 'Law Professional Corporations Filed Across Canada',
    'cta_h': 'File the Years Before the Practice Started',
    'faq': [
        ('I took out the certificate but still work at a firm. Do we file?',
         'Yes. The corporation exists from incorporation and reaches a year '
         'end whether or not a file has ever been opened under it.'),
        ('My salary from the firm went up. Does that affect the company?',
         'No. Employment income is yours and belongs on your personal return. '
         'It says nothing about whether the corporate year was nil.'),
        ('I advanced a disbursement and the client repaid it. Is it nil?',
         'Not that year. The money came back into the general account, and '
         'the general account is exactly what the nil test looks at, so the '
         'return for that year is a full one.'),
        ('Funds were released to us from an undertaking. Does that count?',
         'If they were released to the corporation rather than held for the '
         'client, yes. That is money received and the year is not nil.'),
        ('Does the annual filing with the law society cover the T2?',
         'No. The regulator and the Canada Revenue Agency keep separate '
         'records and neither filing substitutes for the other.'),
        ('Is the prepaid certificate fee deductible in that year?',
         'Not the whole of it. Whatever covers months falling after the year '
         'end stays on the books as something the corporation has paid for '
         'and not yet used, and it is released into the year that follows '
         'instead.'),
        ('How is this different from an inactive law corporation?',
         'An inactive law corporation practised and stopped, so its questions '
         'are about accounts rendered after closing and files settling late. '
         'This page is the corporation that has not started.'),
        ('Three years passed before I opened the practice. Catch up?',
         'Yes, all three. They are prepared from the earliest forward so the '
         'balances at one year end open the next.'),
        ('Is a single signature enough for three years?',
         'No. Each year is transmitted separately under its own T183CORP, so '
         'three outstanding years mean three forms.'),
        ('I never used the corporation and want it gone. What order?',
         'Every outstanding year is filed first, anything it owns is dealt '
         'with, and the clearance certificate is requested at the end. The '
         'certificate of authorization is surrendered to the regulator '
         'separately.'),
    ],
}

BATCH16['trucking-corporations'] = {
    'name': 'Trucking Corporations',
    'short': 'trucking corporation',
    'plural': 'trucking corporations',
    'kw': 'trucking corporation nil t2',
    'title': 'Nil T2 Filing for Trucking Corporations',
    'desc': 'A trucking corporation can own a truck for a year before its '
            'first load. Why one carrier settlement ends a nil year, and what '
            'a year before the road costs.',
    'fee': FEE,
    'overflow': OVER,
    'h1': 'Nil T2 Filing for Trucking Corporations',
    'lede': 'The truck can be bought and financed long before the first load '
            'moves. Where no settlement arrived, the year costs ' + FEE + '.',
    'intro_h': 'Nil T2 Filing Before the First Load, or While Driving for Somebody Else',
    'intro': [
        'An owner-operator corporation often exists for a year before it hauls '
        'anything. The company is set up because a carrier will only onboard a '
        'business, a tractor is bought and financed while the paperwork is '
        'arranged, and the safety and authority side takes longer than '
        'anybody expected. The same gap appears when a driver keeps the '
        'corporation but spends a year on a carrier payroll instead, earning a '
        'wage personally while the company waits.',
        'A year like that is nil, and what would end it is narrower than '
        'being busy. The corporation stops being nil when money reaches it: a '
        'carrier settlement for a load hauled under its own number, a deposit '
        'forfeited to it, a trailer let out to another operator for a fee, or '
        'anything it owns sold. A wage paid to the driver personally by '
        'somebody else is not one of those things.',
    ],
    'notnil_h': 'Where an Unfiled Year Leaves a Trucking Corporation',
    'notnil_boxes': [
        ('Owning the Truck Starts Nothing',
         'Buying a tractor does not begin a trade, but the corporation that '
         'bought it reaches a year end and owes a return for it.'),
        ('The First Settlement Ends the Nil Year',
         'A carrier settlement for a load moved under the corporation is '
         'revenue, whatever part of the year it fell in.'),
        ('The Balance Sheet Exists From Day One',
         'A financed tractor is the largest figure the company will ever '
         'report, and it appears in full long before any revenue does.'),
        ('Carriers Onboard the Company, Not the Driver',
         'Before the first load, a carrier or broker checks the corporation, '
         'and that check reaches its filing record.'),
    ],
    'notnil_text': [
        'The year before the first load leaves almost no paper in the '
        'corporation. There are no settlements, no fuel receipts under its '
        'own number and no dispatch records, because none of that starts until '
        'the authority is live. What exists is a tractor, a loan against it '
        'and whatever was spent getting ready, and the fiscal year end arrives '
        'in the middle of that with the return due six months later.',
        'The reckoning usually comes with the onboarding. A carrier or broker '
        'wants the corporation checked before it will assign a load, a lender '
        'refinancing the tractor wants statements, and an insurer wants the '
        'company on paper. Any of those can wait while outstanding returns are '
        'filed, and the Canada Revenue Agency can demand them and assess the '
        'corporation on its own figures in the meantime.',
    ],
    'sched_h': 'Schedules a Trucking Corporation Files',
    'sched_rows': [
        ('Schedule 100', 'Balance sheet information', 'Yes',
         'The tractor and any trailer at cost, the loan against them, a '
         'deposit paid to a dealer, any shareholder loan, and the shares.'),
        ('Schedule 125', 'Income statement information', 'Yes',
         'Revenue at nil, with any settlement, trailer rental or disposal '
         'entered against the year the corporation received it.'),
        ('Schedule 141', 'Notes checklist', 'Yes',
         'Confirms who prepared the figures and on what basis, which matters '
         'where a lender financing the tractor has asked for statements.'),
        ('Schedule 50', 'Shareholder information', 'Usually',
         'Required where a shareholder holds ten per cent or more, which on an '
         'owner-operator corporation is the driver alone.'),
        ('Schedule 24', 'First-time filer information', 'First return only',
         'Filed on the first return after incorporation, which for this page '
         'is usually the year the tractor was bought.'),
        ('Schedule 8', 'Capital cost allowance', 'Yes',
         'The tractor is depreciable property from the day it is owned, so '
         'Schedule 8 is filed in the year before the first load as in any '
         'other.'),
    ],
    'sched_note': 'Source: the schedules a T2 carries, read here against a '
                  'trucking corporation that hauled nothing in the year. '
                  + REVIEWED,
    'sched_boxes': [
        ('A Deposit With a Dealer Is an Asset',
         'Money paid down on a tractor that has not been delivered belongs to '
         'the corporation and is reported at the year end like anything else '
         'it owns.'),
        ('The Loan Is Reported in Full',
         'Financing against the tractor sits on the balance sheet at its '
         'outstanding balance, which is a figure a lender will ask to see '
         'later.'),
        ('Getting Ready Is Cost, Not Revenue',
         'Licensing, training and compliance spending in the year before the '
         'first load is money going out, and only money arriving ends a nil '
         'year.'),
    ],
    'chk_yes': [
        'No load was hauled under the corporation’s own authority',
        'No carrier settlement, advance or bonus reached the company',
        'No trailer or equipment was let out to another operator',
        'No deposit was forfeited to the corporation by anybody',
        'Nothing the corporation owns was sold or traded in',
    ],
    'chk_no': [
        'A settlement arrived for a load moved under the corporation',
        'A carrier paid a signing advance or an onboarding bonus',
        'A trailer was rented out to another driver or carrier',
        'A deposit left by somebody else was kept by the corporation',
        'The tractor, a trailer or equipment was sold or traded',
    ],
    'chk_both': [
        'The year ends on its own date with the tractor standing still',
        'Equipment enters its capital cost allowance class the day it is bought',
        'Financing is reported at its outstanding balance each year',
        'An outstanding year blocks a clearance certificate on dissolution',
        'Equipment figures at one year end open the next one',
    ],
    'why_h': 'Why a Trucking Corporation Before the Road Files This Way',
    'why': [
        ('Built for the Year Before the First Load',
         'The service assumes a corporation that hauled nothing. The return '
         'reports a tractor, a loan and a share balance, and that is the whole '
         'of it.'),
        ('Getting On the Road Takes Time',
         'Each quiet year costs ' + FEE + '. Buying the tractor in one fiscal '
         'year and starting work in the next makes two returns, not one.'),
        ('An Idle Truck Still Depreciates on Paper',
         'The tractor moves through its class whether or not it moves on the '
         'road, and that history is what a lender asks to see later.'),
        ('Filed Because the Carrier Will Check',
         'Onboarding, equipment finance and insurance all look at the '
         'corporation, and all three move faster when its filings are '
         'complete.'),
    ],
    'strip': [
        ('Truck Owned, Nothing Hauled',
         'Owning the tractor does not start a trading year.'),
        ('One Settlement Ends It',
         'A single carrier settlement makes the year a full return.'),
        ('A Form For Each Year',
         'One T183CORP per tax year, signed online.'),
    ],
    'svc_h': 'What a Trucking Corporation Commonly Needs Alongside',
    'proc_h': 'Filing the Years Before the Truck Started Earning',
    'proc_lede': 'Four steps, and most of the work sits in the equipment '
                 'figures rather than the revenue ones.',
    'proc_note': 'A settlement banked ends a quiet year. Nothing else does:',
    'steps': [
        ('Build the Equipment Picture First',
         'The tractor at cost, any trailer, the financing balance and a '
         'deposit sitting with a dealer are assembled. On a pre-revenue '
         'trucking return that is nearly the whole document.'),
        ('Set the Capital Cost Allowance Classes',
         'A tractor and a trailer do not sit in the same class, and the '
         'treatment chosen in the first year carries through every year the '
         'truck is owned.'),
        ('Match the Year-End to the CRA Record',
         'The fiscal year end on the return has to match the one the Agency '
         'holds, which on a corporation set up quickly for onboarding is often '
         'not the date the owner assumes.'),
        ('Sign and Transmit',
         'You sign one T183CORP for each tax year. The CRA confirmation is '
         'emailed within 3 business days.'),
    ],
    'price_h': 'The Fee for a Year Before the First Load',
    'price_eyebrow': 'Flat Per Year',
    'price_text': 'A year in which the corporation hauled nothing is ' + FEE +
                  ', whatever the truck cost. That covers the T2, the GIFI '
                  'schedules, Schedule 50, Schedule 24 on a first return, '
                  'Schedule 8 for the tractor, CPA review and electronic '
                  'filing. A year with a settlement, a rental or a disposal in '
                  'it is not nil and moves to gondaliyacpa.ca at ' + OVER + '.',
    'geo_h': 'Trucking Corporations Filed Across Canada',
    'cta_h': 'File the Years Before the First Load',
    'faq': [
        ('We incorporated and bought a truck but have not hauled yet. File?',
         'Yes. The corporation existed through the year and reached its year '
         'end. Owning a tractor does not start a trade, but it does not '
         'excuse the return either.'),
        ('I drove for a carrier on a T4 all year. Does my company file?',
         'It does. The wage is yours and belongs on your personal return. The '
         'corporation reached its own year end alongside it.'),
        ('A carrier paid a signing advance before the first load. Nil?',
         'No. The advance reached the corporation, so the year it arrived is a '
         'full return rather than a nil one.'),
        ('We rented our spare trailer to another driver. Does that count?',
         'Yes. Rent received by the corporation is income, so that year is a '
         'full T2 even if the tractor never moved.'),
        ('Does the truck go on the return before it earns anything?',
         'Yes, on Schedule 8 and Schedule 100. It is depreciable property from '
         'the day the corporation owns it, whatever it has or has not done.'),
        ('We paid a deposit on a tractor not delivered yet. Where is that?',
         'On the balance sheet as an asset of the corporation. It is money the '
         'company has put out, not money it has received, so the year stays '
         'nil.'),
        ('How is this different from an inactive trucking corporation?',
         'An inactive trucking corporation hauled and stopped, so its '
         'questions are about parked plates, fuel tax accounts and selling the '
         'truck. This page is the company that has not started hauling.'),
        ('Two years passed getting the authority sorted. Both at once?',
         'Yes. They are prepared from the earlier year forward so the tractor '
         'and loan figures at one year end open the next.'),
        ('Can one form cover both of those years?',
         'No. Each tax year is transmitted on its own with its own T183CORP, '
         'so two outstanding years mean two forms, both signed online.'),
        ('We gave up before starting and want to sell the truck. Order?',
         'Start with the truck, because it is the whole transaction. Its sale '
         'lands in that year and brings a disposition against the capital '
         'cost allowance class with it, so that year is a full return. The '
         'years in front of it go in first, earliest to latest, and a '
         'clearance certificate is only worth requesting once they are all '
         'transmitted.'),
    ],
}

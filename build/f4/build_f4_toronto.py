# -*- coding: utf-8 -*-
"""Family 4 service x place pages for Toronto: all twelve.

THE FIRST CITY. Family 4 is 336 URLs: 12 services x 13 jurisdictions = 156,
and 12 services x 15 cities = 180 (plan line 1142). Twelve jurisdictions are
live. The city half has had nothing in it, which is why all twelve Family 3
city hubs have been live since November and December linking none of their
children -- plan line 337 gives each hub a Loop Grid of "the 12 Family 4 pages
for that city" and there were none to list. Line 1526 calls these 180 URLs
"the largest orphan risk"; until today the orphans were the hubs.

Toronto goes first on size: 105,854 active federal registered offices, against
Brampton's 67,666 and Mississauga's 36,498, and it is the hub with the most to
gain from having children.

DESIGN. Imported from build_f4_bc and build_f4_qc exactly as the eleven
jurisdiction builders do, so the city half cannot drift from the jurisdiction
half. The differences are only the ones a city forces:

  * areaServed is City, not State.
  * The data row comes from city_data.py, which reads Corporations Canada
    rather than the CRA table -- there is no CRA count for a city. The
    province's CRA count sits beside it as context, each row carrying its own
    source.
  * TAX_SLUG. gate.py decides the price wording from PLACE_SLUG, and
    'toronto' is in neither its HST nor its non-HST list, so a city would have
    been gated as a non-HST place and required to say "applicable sales tax"
    in Ontario. The builder now exposes TAX_SLUG, the slug of the province
    whose tax applies, and the gate reads it where it exists. Eleven
    jurisdiction builders define no TAX_SLUG and are unaffected.

THE ANGLE, AND WHY IT IS TORONTO'S ALONE. Every jurisdiction angle is taken:
British Columbia opens a corporation's life, Saskatchewan closes it, Manitoba
sits flat in the middle, Nova Scotia separates existing from trading, the
Northwest Territories declines. Ontario's own twelve pages, live since October,
are written about first-time filers -- 87,990 of 199,800 in 2023 -- so Toronto
had to avoid that too or the city page and its parent province page would say
the same thing.

Toronto's fact is the amalgamation. 25,429 of the 105,854 registered offices,
24.0 per cent, are filed under Scarborough, North York, Etobicoke, East York or
York: municipalities that ceased to exist on January 1, 1998. Scarborough alone
carries 9,210, more than Guelph and Windsor together. That is the registered
office of a corporation whose registered office is, in law, in Toronto.

It earns its place on a nil-filing site rather than being local colour. A
registered office is a record that stays as entered until somebody files a
change, and a corporation that has gone quiet is the last one to file anything.
The 24 per cent is the same inertia the unfiled T2 is, measured on a register
that publishes its figures. It is also why /scarborough/, /etobicoke/ and
/north-york/ are not hubs: plan line 1743 drops them under the 6(k) test, and
these 25,429 are exactly why -- their offices are already inside Toronto's
count, so no distinct value can be returned for them.

WHAT IS NOT CLAIMED. The Corporations Canada figure counts ACTIVE FEDERAL
corporations only. An Ontario Business Corporations Act corporation is not in
that file, so no page says "corporations in Toronto": every label says federal.
Nothing is said about how many of the 105,854 are dormant, because the file
records existence and address, not activity. _recheck_place_claims() re-asserts
every comparative sentence against city_data at build time; the Northwest
Territories batch shipped a first draft claiming a uniqueness Newfoundland also
had, and that is what checks of this kind exist to catch.

PRICE. Ontario is an HST province, so the fee reads "$300.00 plus HST per tax
year" and the build asserts it on every page. No rate and no tax-inclusive
total: the live Ontario pages' "plus $39.00 HST at 13 per cent" arithmetic is
the defect build_f4_bc was written away from.
"""
import io, json, os

from build_f4_bc import NOT_NIL_1, NOT_NIL_2, a, SITE, FORM
from build_f4_qc import CSS           # the 2026-11-12 container fix

import city_data as CD
import jur_data as JD

HERE = os.path.dirname(os.path.abspath(__file__))
PLACE_SLUG = 'toronto'
C = CD.CITIES[PLACE_SLUG]
PLACE = C['name']
PROV = C['province_name']
TAX_SLUG = C['province']              # gate.py reads this; see the docstring
HUB = SITE + C['hub']
TODAY, ISO = 'December 28, 2026', '2026-12-28'
FEE = CD.fee(PLACE_SLUG)
FEE_TITLE = CD.fee_title(PLACE_SLUG)
OVERFLOW = CD.overflow(PLACE_SLUG)
PROV_RETURN = JD.prov_return(TAX_SLUG)          # None: Ontario has no AT1/CO-17
PLACE_PARA = CD.PLACE_PARA[PLACE_SLUG]

TOTAL = CD.n(C['total'])              # 105,854
FORMER = CD.n(CD.former_total(PLACE_SLUG))      # 25,429
SHARE = '%.1f per cent' % CD.former_share(PLACE_SLUG)
SCAR = CD.n(dict(C['former'])['Scarborough'])   # 9,210
AMALG = C['amalgamated_on']

# British Columbia's not-nil paragraph names the sales-tax overflow price,
# which is the wrong tax in Ontario. Rewritten from the shared string rather
# than retyped, and asserted to have actually changed.
NOT_NIL_2_ON = NOT_NIL_2.replace(
    '$350.00 plus applicable sales tax per year', OVERFLOW)
assert NOT_NIL_2_ON != NOT_NIL_2, 'overflow price substitution did not apply'
assert 'applicable sales tax' not in NOT_NIL_2_ON
assert '$350.00 plus HST per year' in NOT_NIL_2_ON

QUAL = ('A true nil return carries no percentage late-filing penalty, because '
        'that penalty is a percentage of tax owing and the corporation owes '
        '$0.00. The unfiled year still stays open forever, invites a demand to '
        'file and an arbitrary assessment, blocks a clearance certificate and '
        'dissolution, and costs a non-resident-owned corporation $25.00 per '
        'day up to $2,500.00.')

# Toronto's counterpart to the jurisdiction pages' one-return block. Worded
# away from Nova Scotia's and from the live Ontario pages' version of the same
# fact: the fact is mandatory, the sentence is not, and 6(k) measures the
# sentence.
ONE_RETURN = (
 'A Toronto corporation files one corporate income tax return, not two. '
 '%s collects its corporate income tax on the federal T2 rather than on a '
 'return of its own, so the return we transmit answers to both levels at once '
 'and no provincial assessment follows it. Quebec and Alberta are the only '
 'two places in Canada where a second corporate return exists, through the '
 'CO-17 and the AT1 respectively.' % PROV)

# The separate Ontario registry filing, hard rule 8's neighbour. Existence
# only: no due date, no fee, no statute, no strike-off threshold, because the
# Ontario Business Registry was not read in this pass.
REGISTRY_NOTE = (
 'Your %s annual return through the %s Business Registry. It is a registry '
 'filing rather than a tax return, it carries no tax, and it is not covered '
 'by the $300.00 fee.' % (PROV, PROV))

# The twelve cnf_service terms, verbatim from plan line 304.
SERVICE_SLUGS = (
 'nil-t2-filing', 'catch-up-nil-t2-filing', 'dormant-corporation-filing',
 'final-t2-before-dissolution', 't2-short-filing', 'nil-t2-filing-cost',
 'unfiled-corporate-tax-returns', 'no-activity-corporation-tax-return',
 'numbered-corporation-nil-filing', 'inactive-holding-corporation-t2-filing',
 'nil-t2-filing-deadline', 'nil-t2-filing-for-non-resident-owned-corporations')

SERVICES = [

 dict(
  slug='nil-t2-filing-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing',
  title='Nil T2 Filing in Toronto',
  keyword='nil t2 filing toronto',
  national=('/nil-t2-filing/', 'nil T2 filing'),
  lead_h2='The Address on the Record Does Not Decide the Return',
  lead=['A Toronto corporation owes a T2 for every tax year it existed, and '
        'the registered office on its record has no bearing on that. A year '
        'with no customer, no invoice and no money moving through the account '
        'is reported rather than skipped, within six months of the fiscal '
        'year-end, in that year and in every year after it until the '
        'corporation is formally dissolved. We prepare it, a CPA reviews it, '
        'and we transmit it electronically for ' + FEE + '.',
        ONE_RETURN],
  extra=[('What Makes a Return Nil',
          ['A nil return reports no income and no expenses for the tax year. '
           'The corporation still exists, still holds a Business Number and '
           'still has a year end, so the return is still expected. Filing it '
           'is what keeps the corporation&rsquo;s record with the Canada '
           'Revenue Agency current.']),
         ('Two Registers, and the Return Answers to Only One',
          ['The registered office sits on the Corporations Canada record. The '
           'Business Number, the fiscal year-end and the filing history sit '
           'with the Canada Revenue Agency. Those are separate records kept '
           'by separate bodies, and a corporation can be entirely in order on '
           'one of them while years behind on the other.',
           'It is worth knowing before anything gets tidied up. Correcting an '
           'address at Corporations Canada does not file a return, and filing '
           'a return does not update an address. The T2 is prepared from the '
           'second record and from the corporation&rsquo;s own figures, so an '
           'office recorded under a name the map dropped is no obstacle to '
           'bringing the filings up to date.'])],
  excerpt='Nil T2 filing for a Toronto corporation that existed through the '
          'tax year and did nothing in it. ' + FEE + '.'),

 dict(
  slug='catch-up-nil-t2-filing-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='catch-up-nil-t2-filing',
  title='Catch-Up Nil T2 Filing in Toronto',
  keyword='catch-up nil t2 filing toronto',
  national=('/catch-up-nil-t2-filing/', 'catch-up nil T2 filing'),
  lead_h2='Several Quiet Years, Filed From the Oldest Forward',
  lead=['Where a Toronto corporation has a run of quiet years behind it, the '
        'returns are prepared from the earliest forward rather than all at '
        'once. A corporate return opens on the closing position of the return '
        'before it, so the order is what lets the figures carry rather than a '
        'preference about how to work. Each year is its own return at '
        + FEE + '.',
        ONE_RETURN],
  extra=[('Why the Earliest Year Has to Go In First',
          ['Share capital as issued, retained earnings brought forward, any '
           'shareholder loan balance and the closing balance sheet all pass '
           'out of one return and into the next. File the most recent year '
           'first and every older year is left without an opening position, '
           'and the account without a reconciliation that ties.',
           'Order is also what stops six years costing six times the effort. '
           'Once the earliest year is settled, each later one opens on figures '
           'that are already established.']),
         ('Nothing About the Gap Closes It',
          ['No later filing reaches back to cover an earlier one. A '
           'corporation that files this year punctually with four older years '
           'outstanding has four outstanding years and one filed one, and the '
           'four stay exactly as open as they were.',
           'The register carries the corporation throughout. Going quiet is '
           'not a route off it, which is the whole reason a dormant year '
           'still produces a return to file.'])],
  excerpt='Several unfiled nil years on a Toronto corporation, prepared '
          'oldest year first so the figures carry. ' + FEE + '.'),

 dict(
  slug='dormant-corporation-filing-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='dormant-corporation-filing',
  title='Dormant Corporation Filing in Toronto',
  keyword='dormant corporation filing toronto',
  national=('/dormant-corporation-filing/', 'dormant corporation filing'),
  lead_h2='Nothing Anywhere Records That a Corporation Has Gone Quiet',
  lead=['A dormant Toronto corporation has stopped trading without being '
        'dissolved, and it files a T2 for every year it stays in that '
        'condition. No dormant status is registered with the Canada Revenue '
        'Agency, none is registered with the ' + PROV + ' Business Registry, '
        'and nothing about being dormant pauses the return. The corporation '
        'exists, so the year is reported, at ' + FEE + '.',
        ONE_RETURN],
  extra=[('There Is No Box That Says Dormant',
          ['A corporation does not notify anyone that it has stopped. It '
           'simply stops, and every record about it carries on saying what it '
           'said before: the same registered office, the same directors, the '
           'same Business Number. The register is a record of what was filed, '
           'not a report on what the company is doing.',
           'That is why dormancy cannot be a reason not to file. Nothing has '
           'been told to anyone, so nothing has changed about what is '
           'expected.']),
         ('What Dormant Does Not Stretch To Cover',
          ['Dormant means no trading. A corporation drawing rent, holding an '
           'investment portfolio that pays out, or paying or receiving a '
           'dividend is doing something, and a return reporting those amounts '
           'is not a nil return however little attention the company gets.',
           'The distinction is worth settling before you pay rather than '
           'after. If it turns out the year was not nil, we route the file to '
           'our sister office rather than file the wrong return.'])],
  excerpt='A Toronto corporation that has stopped trading but has not been '
          'dissolved still files a T2 each year. ' + FEE + '.'),

 dict(
  slug='final-t2-before-dissolution-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='final-t2-before-dissolution',
  title='Final T2 Before Dissolution in Toronto',
  keyword='final t2 before dissolution toronto',
  national=('/final-t2-before-dissolution/', 'final T2 before dissolution'),
  lead_h2='The Last Return Is What Lets the Record Be Closed',
  lead=['The final T2 for a Toronto corporation covers the short tax year '
        'that ends on the date of dissolution, and it is due within six '
        'months of that date. It is the return that lets the corporation stop '
        'being a corporation rather than simply stop operating, and until it '
        'is filed the wind-up is unfinished whatever the directors have '
        'decided. We prepare and transmit it for ' + FEE + '.',
        ONE_RETURN],
  extra=[('Dissolving Is an Act, Not a Lapse',
          ['A corporation is dissolved when a certificate says so. It is not '
           'dissolved by the shareholders agreeing it is finished, by the '
           'bank account closing, or by years of silence. Until the '
           'certificate exists the corporation is on the register and every '
           'tax year it spends there produces a return.',
           'This is the point at which the quiet years matter most. A company '
           'that went dormant years ago and now wants to close still owes a '
           'return for each of those years before the closing one.']),
         ('What a Clearance Certificate Is Protecting',
          ['Distributing a corporation&rsquo;s remaining property before the '
           'Canada Revenue Agency has issued a clearance certificate can '
           'leave the directors personally answerable for amounts the '
           'corporation turns out to owe. The certificate is the confirmation '
           'that nothing is outstanding, and it cannot be issued while a '
           'return is.',
           'So the final return is not paperwork tidied up after the event. '
           'It is on the path to the certificate, and the certificate is what '
           'makes the distribution safe to make.'])],
  excerpt='The last T2 for a Toronto corporation being wound up, due within '
          'six months of dissolution. ' + FEE + '.'),

 dict(
  slug='t2-short-filing-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='t2-short-filing',
  title='T2 Short Filing in Toronto',
  keyword='t2 short filing toronto',
  national=('/t2-short-filing/', 'T2 Short filing'),
  lead_h2='A Shorter Form, on the Canada Revenue Agency&rsquo;s Conditions',
  lead=['The T2 Short is a two-page return the Canada Revenue Agency allows '
        'in place of the full T2, and only where every condition it sets is '
        'met. For a Toronto corporation that means a Canadian-controlled '
        'private corporation with a nil or loss year, no reserves and a '
        'permanent establishment in one province only. We check the '
        'conditions before we use it, at ' + FEE + '.',
        ONE_RETURN],
  extra=[('Eligibility Is Decided by the Conditions, Not by the Figures',
          ['A quiet year does not by itself qualify a corporation for the '
           'short form. The conditions are about what kind of corporation it '
           'is and where it has a permanent establishment, so a corporation '
           'with nothing in its year can still fail them, and a corporation '
           'that fails them files the full T2 instead.',
           'Nothing is lost by failing them. The full return reports the same '
           'nil year and costs the same here.']),
         ('One Province, Which Toronto Usually Satisfies',
          ['The single-province condition refers to permanent establishments, '
           'not to the registered office. A corporation with its registered '
           'office in Toronto and a permanent establishment in another '
           'province does not meet it, and a corporation with its office '
           'recorded under one of the former municipalities meets it or fails '
           'it on exactly the same test as any other.',
           'We ask the question rather than infer the answer from the address, '
           'because an address is where documents are served and an '
           'establishment is where business is carried on.'])],
  excerpt='The two-page T2 Short return for a Toronto corporation, where '
          'every CRA condition for using it is met. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-cost-in-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-cost',
  title='Nil T2 Filing Cost in Toronto',
  keyword='nil t2 filing cost toronto',
  national=('/pricing/nil-t2-filing-cost/', 'nil T2 filing cost'),
  cost_h2='What the Fee Covers for a Toronto Corporation',
  lead_h2='One Price, One Tax Year, Stated Before You Start',
  lead=['Filing a nil T2 for a Toronto corporation costs ' + FEE + '. The fee '
        'is per tax year, so a corporation with three quiet years behind it '
        'pays three times, and it is the same figure whether the corporation '
        'is numbered or named and whichever of the city&rsquo;s former '
        'municipalities its registered office is recorded under. You see the '
        'total before you pay.',
        ONE_RETURN],
  extra=[('What Is Inside the Fee',
          ['Preparation of the T2 for the year, the GIFI schedules a nil year '
           'requires, CPA review, Form T183CORP for signature, and electronic '
           'transmission to the Canada Revenue Agency by a registered EFILE '
           'electronic filer. Your confirmation follows by email.',
           'What is outside it is set out further down this page, and the '
           'registry filings in particular are not covered at any price '
           'because they are not tax returns.']),
         ('Why Each Year Is Charged Again',
          ['Each tax year is a separate return with its own figures, its own '
           'opening position and its own T183CORP. Six quiet years are six '
           'returns, not one return covering six years, and the Canada '
           'Revenue Agency receives them as six transmissions.',
           'That is also why the years are filed in sequence rather than '
           'bundled. The work is repeated because the filing is.'])],
  excerpt='What a nil T2 return costs for a Toronto corporation, and what the '
          'fee does not cover. ' + FEE + '.'),

 dict(
  slug='unfiled-corporate-tax-returns-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='unfiled-corporate-tax-returns',
  title='Unfiled Corporate Tax Returns in Toronto',
  keyword='unfiled corporate tax returns toronto',
  national=('/unfiled-corporate-tax-returns/', 'unfiled corporate tax returns'),
  lead_h2='An Unfiled Year Stays Open Until It Is Filed',
  lead=['A tax year a Toronto corporation never filed does not close with '
        'time. It stays open, and it stays open indefinitely: there is no '
        'point at which an unfiled corporate year becomes unnecessary to '
        'file. What accumulates is not interest on a nil balance but exposure '
        'to a demand to file and to an assessment raised without the '
        'corporation&rsquo;s figures. We file the years at ' + FEE + '.',
        ONE_RETURN],
  extra=[('What the Canada Revenue Agency Can Do With the Silence',
          ['An unfiled year invites a demand to file, and after a demand an '
           'arbitrary assessment: an assessment raised on the Canada Revenue '
           'Agency&rsquo;s own estimate rather than on the '
           'corporation&rsquo;s records. An arbitrary assessment of a '
           'genuinely nil year can show tax owing that the corporation never '
           'earned, and it stands as assessed until a return replaces it.',
           QUAL]),
         ('Filing Is What Replaces It',
          ['The remedy for an assessment raised without your figures is the '
           'return carrying them. Filing the year puts the actual position on '
           'the record in place of the estimate, which is why the order of '
           'work is to file rather than to dispute.',
           'Where several years are outstanding they go in from the oldest '
           'forward, for the same reason they always do: each return opens on '
           'the one before it.'])],
  excerpt='Corporate tax years a Toronto corporation never filed stay open '
          'until they are filed. ' + FEE + ' each.'),

 dict(
  slug='no-activity-corporation-tax-return-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='no-activity-corporation-tax-return',
  title='No Activity Corporation Tax Return in Toronto',
  keyword='no activity corporation tax return toronto',
  national=('/no-activity-corporation-tax-return/',
            'no activity corporation tax return'),
  lead_h2='No Revenue, No Bank Movement, and Still a Return',
  lead=['A Toronto corporation with no revenue, no movement through its bank '
        'account and no employees in the tax year still files a T2 for that '
        'year. The obligation attaches to the corporation existing, not to '
        'the corporation doing anything, and the return simply reports that '
        'there was nothing to report. We prepare and transmit it for '
        + FEE + '.',
        ONE_RETURN],
  extra=[('The Register Records Existence, Not Activity',
          ['A register says which corporations exist and where documents can '
           'be served on them. It says nothing at all about which of them are '
           'trading. The ' + TOTAL + ' active federal corporations registered '
           'in Toronto include every quiet one, because being quiet is not a '
           'state anything records.',
           'So a filing obligation framed around existence catches exactly the '
           'corporation this page is about, and no amount of inactivity moves '
           'it outside.']),
         ('What Counts as Activity for This Purpose',
          ['Activity for this purpose is not only sales. Interest credited to '
           'the account, rent received, a dividend paid or received, or a '
           'management fee charged to a related company are all amounts to '
           'report, and a year containing any of them is not nil.',
           'A year with none of them, on a corporation that is otherwise '
           'ordinary, is the year this service is for.'])],
  excerpt='No revenue, no bank activity and no employees, and the T2 is still '
          'filed for the year. ' + FEE + '.'),

 dict(
  slug='numbered-corporation-nil-filing-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='numbered-corporation-nil-filing',
  title='Numbered Corporation Nil Filing in Toronto',
  keyword='numbered corporation nil filing toronto',
  national=('/numbered-corporation-nil-filing/',
            'numbered corporation nil filing'),
  lead_h2='A Number Is a Name, and It Files Like One',
  lead=['A numbered Toronto corporation files exactly what a named one files. '
        'The number is the corporate name, assigned on incorporation because '
        'nobody chose a word instead, and it carries no different status, no '
        'lighter obligation and no separate form. A numbered corporation that '
        'was incorporated and never traded still owes a T2 for each year it '
        'has existed, at ' + FEE + '.',
        ONE_RETURN],
  extra=[('Incorporated and Never Used Is the Common Case Here',
          ['A great many numbered corporations exist because a transaction '
           'was planned, the vehicle was incorporated to hold it, and the '
           'transaction did not happen. The corporation then sits with no '
           'trading history at all, which is a complete fact pattern rather '
           'than a missing one.',
           'The return for such a year is short because there is nothing in '
           'it. It is still a return, and the years still accumulate one per '
           'year until the corporation is dissolved.']),
         ('Finding the Details the Return Needs',
          ['A numbered corporation&rsquo;s owner often does not have the '
           'Business Number or the exact incorporation date to hand, because '
           'nothing has needed them for years. Both are recoverable from the '
           'federal register, and our form fills them from the corporate name '
           'so they do not have to be found first.',
           'The registered office on that record may well read Scarborough, '
           'North York or Etobicoke. That changes nothing about the return and '
           'needs no correction before filing.'])],
  excerpt='A numbered Toronto corporation that was incorporated and never '
          'traded still files a T2 each year. ' + FEE + '.'),

 dict(
  slug='inactive-holding-corporation-t2-filing-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='inactive-holding-corporation-t2-filing',
  title='Inactive Holding Corporation T2 Filing in Toronto',
  keyword='inactive holding corporation t2 filing toronto',
  national=('/inactive-holding-corporation-t2-filing/',
            'inactive holding corporation T2 filing'),
  lead_h2='A Holding Corporation With Anything Coming In Is Not Nil',
  lead=['A holding corporation is usually not a nil corporation, and the '
        'distinction has to be settled before a return is prepared rather '
        'than after. A Toronto holding corporation with investment income, '
        'rental income, or dividends paid or received is not nil, whatever '
        'else is quiet about it. Where a year genuinely has none of those, we '
        'file it at ' + FEE + '.',
        ONE_RETURN],
  extra=[('Quiet and Nil Are Not the Same Condition',
          ['A holding corporation can look entirely inactive and still have a '
           'reportable year. Interest credited on a deposit, a distribution '
           'received from a subsidiary, rent on a property held inside the '
           'corporation, or a dividend paid up to a shareholder are each '
           'amounts the return must carry.',
           'None of them needs anybody to do anything during the year. That is '
           'precisely why holding corporations are the case where a nil '
           'assumption most often turns out to be wrong.']),
         ('Where Yours Turns Out Not to Be Nil',
          ['We say so before you pay, and we route the file to our sister '
           'office at gondaliyacpa.ca at ' + OVERFLOW + '. If we only find it '
           'after you have paid, you are refunded in full.',
           'That is the same route any not-nil year takes. It exists so that '
           'the answer to a borderline holding year is a correct return '
           'somewhere, rather than a nil return filed here.'])],
  excerpt='A Toronto holding corporation with investment income, rent or '
          'dividends is not nil. ' + FEE + ' where a year is.'),

 dict(
  slug='nil-t2-filing-deadline-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-deadline',
  title='Nil T2 Filing Deadline in Toronto',
  keyword='nil t2 filing deadline toronto',
  national=('/nil-t2-filing-deadline/', 'nil T2 filing deadline'),
  lead_h2='Six Months After the Year-End, Again Every Year',
  lead=['A Toronto corporation&rsquo;s nil T2 is due within six months of its '
        'fiscal year-end, and that date comes from the Income Tax Act rather '
        'than from anything provincial or municipal. A corporation with a '
        'December 31 year-end files by June 30. The date repeats for every '
        'year the corporation exists, and it stops only on dissolution. We '
        'file at ' + FEE + '.',
        ONE_RETURN],
  extra=[('The Year-End Is the Corporation&rsquo;s Own',
          ['A corporation&rsquo;s tax year ends on the date it chose, which is '
           'frequently not December 31 and is sometimes a date nobody now '
           'remembers choosing. The six months run from that date, so the '
           'deadline differs between two corporations at the same address.',
           'The incorporation record carries the information needed to work it '
           'out, and our form reads it from the corporate name so the date '
           'does not have to be recalled.']),
         ('Missing It Does Not Remove It',
          ['A deadline that has passed is not a deadline cancelled. The '
           'return for that year is late and still required, and the year '
           'stays open until it is filed, which is the condition the '
           'catch-up service exists to end.',
           QUAL])],
  excerpt='A nil T2 is due within six months of the fiscal year-end, every '
          'year until dissolution. ' + FEE + '.'),

 dict(
  slug='nil-t2-filing-for-non-resident-owned-corporations-toronto',
  reviewed=TODAY, reviewed_iso=ISO,
  service='nil-t2-filing-for-non-resident-owned-corporations',
  title='Nil T2 Filing for Non-Resident Owned Corporations in Toronto',
  keyword='nil t2 filing non-resident owned corporations toronto',
  national=('/nil-t2-filing-for-non-resident-owned-corporations/',
            'nil T2 filing for non-resident owned corporations'),
  lead_h2='Where the Shareholders Live Changes What Lateness Costs',
  lead=['A Toronto corporation whose shareholders are outside Canada files '
        'the same nil T2 on the same date as any other, and we prepare it at '
        + FEE + '. What differs is the consequence of filing it late. A '
        'corporation owned by non-residents faces a penalty measured in days '
        'rather than as a percentage of tax, so a nil year with nothing owing '
        'is not a year with nothing at stake.',
        ONE_RETURN],
  extra=[('The Penalty That Does Not Depend on Tax Owing',
          [QUAL,
           'That daily figure is the reason this page exists separately. '
           'Everywhere else a nil year&rsquo;s lateness costs nothing '
           'directly; here it has a price per day and a ceiling.']),
         ('A Foreign Shareholder Is Not a Foreign Corporation',
          ['A corporation incorporated in Canada with its registered office '
           'in Toronto is a Canadian corporation whoever owns it, and it '
           'files a Canadian corporate return. Where the owners live affects '
           'the penalty exposure and may bring other reporting with it; it '
           'does not move the T2 obligation elsewhere.',
           'Where ownership means the corporation is not a '
           'Canadian-controlled private corporation, the year is outside this '
           'service and we route the file before you pay.'])],
  excerpt='Nil T2 filing where the shareholders are outside Canada, and the '
          'daily late penalty that follows. ' + FEE + '.'),

]

def build(s):
    url = SITE + '/' + s['slug'] + '/'
    b = ['<!-- wp:html -->', CSS + '<div class="cnf-hero"><div class="cnf-hero-in">'
         '<h1>' + s['title'] + '</h1><p class="cnf-hero-sub">' + FEE_TITLE +
         '</p><p class="cnf-hero-lede">We are a registered EFILE electronic '
         'filer. Your return is transmitted to the Canada Revenue Agency '
         'electronically.</p>'
         '<p><a class="cnf-hero-btn" href="' + FORM + '">Start Nil T2 Filing NOW</a>'
         '</p></div></div>']
    b.append('<div class="cnf-w">')
    b.append('<nav class="cnf-crumb" aria-label="Breadcrumb">'
             + a(SITE + '/', 'Nil T2 filing in Canada') + ' &rsaquo; '
             + a(HUB, 'Nil T2 filing in ' + PLACE) + ' &rsaquo; '
             '<span aria-current="page">' + s['title'] + '</span></nav>')
    b.append('<p class="cnf-by">Written and reviewed by '
             + a(SITE + '/sharad-gondaliya-cpa/', 'Sharad Gondaliya, CPA (Ontario)')
             + ', CPA Ontario Membership 61040184.</p>')
    b.append('<p class="cnf-rev">Last reviewed: ' + s.get('reviewed', TODAY) + '</p>')

    b.append('<h2>' + s['lead_h2'] + '</h2>')
    for p in s['lead']:
        b.append('<p>' + p + '</p>')

    # Plan line 1212: the place data row and the place paragraph.
    b.append('<h2>' + PLACE + ' Data</h2>')
    b.append('<table class="cnf-tbl"><thead><tr><th scope="col">Item</th>'
             '<th scope="col">' + PLACE + '</th><th scope="col">Source</th></tr>'
             '</thead><tbody>')
    for item, val, src in CD.place_rows(PLACE_SLUG):
        b.append('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (item, val, src))
    b.append('</tbody></table>')
    b.append('<p>' + PLACE_PARA + '</p>')
    # The caption carries the limits of BOTH sources, because this table mixes
    # them. The federal-only limit is the one a reader is most likely to
    # overstate, so it goes first.
    b.append('<p class="cnf-cap">The T2 due date comes from the Income Tax Act '
             'and does not vary by city. The Toronto figures count active '
             'federal corporations only, by the registered-office city on the '
             'corporation&rsquo;s record, which is not necessarily where it '
             'operates; a provincially incorporated corporation is not in that '
             'file. Offices filed under a former municipality are counted with '
             'Toronto. They are refreshed monthly from Corporations Canada '
             'open data. The ' + PROV + ' corporation count is the Canada '
             'Revenue Agency&rsquo;s own, rounded to the nearest ten, taken '
             'from the jurisdiction code on the T2 return, and it includes '
             'tax-exempt and inactive corporations.</p>')

    for h2, paras in s['extra']:
        b.append('<h2>' + h2 + '</h2>')
        for p in paras:
            b.append('<p>' + p + '</p>')

    b.append('<h2>Who This Is For</h2>')
    b.append('<p>' + NOT_NIL_1 + '</p>')
    b.append('<p>' + NOT_NIL_2_ON + '</p>')

    b.append('<h2>How ' + s['title'] + ' Works</h2>')
    b.append('<ol><li>Type your corporation name. We fill the Business Number '
             'and incorporation date.</li><li>Pick the tax years to file and '
             'confirm the corporation had no activity in each of them.</li>'
             '<li>Complete the attestation and identity check, then pay '
             + FEE + '.</li><li>Sign '
             'Form T183CORP. We transmit your return electronically.</li></ol>')
    b.append('<p>Your CRA confirmation is emailed within 3 business days. '
             'Business days are Monday to Friday and exclude ' + PROV
             + ' statutory holidays.</p>')

    b.append('<h2>' + s.get('cost_h2', s['title'].replace(' in ' + PLACE, '')
                            + ' Cost in ' + PLACE) + '</h2>')
    b.append('<p>' + FEE + '. Each tax year is a separate return and carries '
             'the same fee. See the full '
             + a(SITE + '/pricing/nil-t2-filing-cost/', 'nil T2 filing cost')
             + '.</p>')

    b.append('<h2>Filings This Does Not Cover</h2>')
    b.append('<div class="cnf-box"><ul>')
    # Existence only. No due date, no fee, no statute and no strike-off
    # threshold for the Ontario annual return: see the docstring.
    b.append('<li>' + REGISTRY_NOTE + '</li>')
    b.append('<li>A federal Corporations Canada annual return, at $12.00, if '
             'your corporation is federally incorporated.</li>')
    b.append('<li>A nil GST/HST return or a nil payroll return.</li>')
    b.append('<li>RC145 closure of a GST/HST or payroll account.</li>')
    b.append('<li>Any change to the registered office on the corporate '
             'record. Filing a return neither requires one nor makes one.</li>'
             '</ul>')
    b.append('<p>We tell you which of these you still owe.</p></div>')

    nh, nl = s['national']
    b.append('<p>Read the national page on ' + a(SITE + nh, nl) + ', or see '
             'every ' + PLACE + ' page on the '
             + a(HUB, 'nil T2 filing in ' + PLACE + ' hub') + '.</p>')
    b.append('<p><a class="cnf-btn" href="' + FORM + '">Start Nil T2 Filing NOW</a></p>')
    b.append('<p class="cnf-foot">Your return is prepared and transmitted in '
             'Canada. Our credentials are never shared and no part of your '
             'file is sent offshore. ' + a(SITE + '/', 'Nil T2 filing in Canada')
             + '</p>')
    b.append('</div>')

    # areaServed is City here, not State. containedInPlace carries the
    # province so the city is not left floating.
    area = {"@type": "City", "name": PLACE,
            "containedInPlace": {"@type": "State", "name": PROV}}
    schema = {"@context": "https://schema.org", "@graph": [
      {"@type": "Service", "@id": url + "#service", "name": s['title'],
       "serviceType": "Nil T2 corporate income tax return filing", "url": url,
       "description": NOT_NIL_1,
       "areaServed": area,
       "provider": {"@id": SITE + "/#accountingservice"},
       "offers": {"@type": "Offer", "name": s['title'], "price": "300.00",
                  "priceCurrency": "CAD",
                  "description": FEE, "url": FORM,
                  "areaServed": area}},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Nil T2 filing in Canada",
         "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Nil T2 filing in " + PLACE,
         "item": HUB},
        {"@type": "ListItem", "position": 3, "name": s['title'], "item": url}]}]}
    b.append('<script type="application/ld+json">' + json.dumps(schema) + '</script>')
    b.append('<!-- /wp:html -->')
    return '\n'.join(b)


def meta(s):
    return {
     'site-sidebar-layout': 'no-sidebar', 'site-content-layout': 'page-builder',
     'ast-site-content-layout': 'full-width-container',
     'site-post-title': 'disabled', 'ast-breadcrumbs-content': 'disabled',
     'ast-featured-img': 'disabled',
     'cnf_service_slug': s['service'], 'cnf_place_slug': PLACE_SLUG,
     'cnf_place_name': PLACE, 'cnf_place_type': 'city',
     # NO cnf_in_province / cnf_in_province_slug / cnf_local_data_source here.
     # The first Toronto publish sent all three and WordPress returned them as
     # meta_ignored: they are not registered with show_in_rest for
     # nil_service_place, so they are silently dropped. The same facts are
     # already inside cnf_unique_data_block_json, which IS registered, as
     # in_province, in_province_slug and registered_offices_source, so nothing
     # is lost by not sending them. cnf_price and cnf_overflow_price below are
     # also unregistered and also dropped, but they are kept because every
     # jurisdiction builder sends them: that pair is a known open item with
     # Sharad Gondaliya and the pages should carry them the day it is closed.
     'cnf_jurisdiction_return': 'T2',
     'cnf_provincial_return_name':
        'None. ' + PROV + ' corporate income tax is reported through the '
        'federal T2 return.',
     # Ontario charges HST, so the word is correct here. The RATE is not
     # sourced in this pass, so no tax-inclusive total is computed and these
     # two fields stay empty rather than carrying an arithmetic nobody
     # checked. Same open item with Sharad Gondaliya as on the jurisdictions.
     'cnf_price_incl_hst': '', 'cnf_overflow_price_incl_hst': '',
     'cnf_price': FEE, 'cnf_overflow_price': OVERFLOW,
     'cnf_deadline_rule':
        "The T2 is due within six months of the corporation's fiscal year-end, "
        "every year until the corporation is formally dissolved.",
     'cnf_unique_data_block_json': json.dumps(CD.unique_block(PLACE_SLUG)),
     'cnf_last_verified_et': s.get('reviewed_iso', ISO),
     'cnf_primary_keyword': s['keyword'],
    }


def _recheck_place_claims():
    """Re-assert Toronto's claims against city_data at build time.

    The Northwest Territories batch drafted a uniqueness claim that
    Newfoundland and Labrador also satisfied, and only a check of this shape
    caught it. A sentence verified once by hand is not verified.
    """
    assert C['total'] == 105854, C['total']
    assert C['literal'] == 80425, C['literal']
    f = dict(C['former'])

    # "25,429 of them are filed under a city that stopped existing", and the
    # components add up to the total. city_data asserts the arithmetic too;
    # this pins the figures the COPY names.
    assert CD.former_total(PLACE_SLUG) == 25429, CD.former_total(PLACE_SLUG)
    assert C['literal'] + sum(f.values()) == C['total']

    # "That is 24.0 per cent of the total."
    assert abs(CD.former_share(PLACE_SLUG) - 24.0) < 0.05, \
        CD.former_share(PLACE_SLUG)
    assert '24.0 per cent' in PLACE_PARA

    # "Scarborough alone accounts for 9,210 of them, more than Guelph and
    # Windsor hold between them."
    assert f['Scarborough'] == 9210, f
    peers = C['peers']
    assert f['Scarborough'] > peers['Guelph'] + peers['Windsor'], \
        (f['Scarborough'], peers['Guelph'], peers['Windsor'])
    # and it is the largest of the five former municipalities, which is what
    # "alone" is doing in that sentence.
    assert f['Scarborough'] == max(f.values()), f

    # "more registered offices than any other city in the country". Only the
    # cities actually pulled can be compared, so the claim is checked against
    # them and the docstring names the two nearest.
    assert all(C['total'] > v for v in peers.values()), peers
    assert peers['Brampton'] == 67666 and peers['Mississauga'] == 36498, peers

    # Ontario reports corporate income tax through the federal T2: no second
    # return. Only Quebec and Alberta have one, which is ONE_RETURN's claim.
    assert PROV_RETURN is None, PROV_RETURN
    assert sorted(JD.OWN_CORPORATE_TAX) == ['alberta', 'quebec'], \
        sorted(JD.OWN_CORPORATE_TAX)

    # Ontario is an HST province, which is why these pages name HST. A city
    # takes its province's tax wording; TAX_SLUG is what carries that to the
    # gate, so it is asserted rather than assumed.
    assert TAX_SLUG in JD.HST, TAX_SLUG
    assert FEE == '$300.00 plus HST per tax year', FEE

    # The province context figure the data row shows.
    assert JD.count(TAX_SLUG) == '1,108,730', JD.count(TAX_SLUG)

    for t in (TOTAL, FORMER, SCAR, AMALG):
        assert t in PLACE_PARA, t


if __name__ == '__main__':
    # Toronto is built complete: all twelve of line 304's services, making it
    # the first of the fifteen cities and 1 of 15 on the city half.
    N = 12
    _recheck_place_claims()
    assert len(SERVICES) == N, 'Toronto is complete at twelve of twelve'
    assert len({s['slug'] for s in SERVICES}) == N
    assert len({s['service'] for s in SERVICES}) == N, 'one page per cnf_service'
    assert len({s['keyword'] for s in SERVICES}) == N, 'line 1717: distinct keywords'
    assert len({s['title'] for s in SERVICES}) == N, 'line 1717: distinct H1s'
    firsts = {s['lead'][0][:120] for s in SERVICES}
    assert len(firsts) == N, 'line 1717: the first 120 words must differ'
    heads = {s['lead_h2'] for s in SERVICES}
    assert len(heads) == N, 'the lead H2 must differ page to page'
    # Every extra-section heading distinct across the batch: the NWT batch
    # shipped seven extra blocks lifted from Yukon and pushed the family's
    # same-service similarity maximum from 0.81 to 0.83.
    h2s = [h for s in SERVICES for h, _ in s['extra']]
    assert len(set(h2s)) == len(h2s), 'duplicate extra-section heading'
    assert set(s['service'] for s in SERVICES) <= set(SERVICE_SLUGS), (
        'service slugs do not match line 304: %s'
        % sorted({s['service'] for s in SERVICES} - set(SERVICE_SLUGS)))
    for s in SERVICES:
        c = build(s)
        assert 'T183' not in c or 'T183CORP' in c, '%s: bare T183' % s['slug']
        assert '$300.00 plus HST' in c, '%s: price string missing' % s['slug']
        assert 'including HST' not in c, '%s: rule 9 including HST' % s['slug']
        assert 'applicable sales tax' not in c, (
            '%s: names the wrong tax for an HST province' % s['slug'])
        # The converse of hard rule 8, as the jurisdiction pages assert it.
        assert 'on the federal T2 rather than on a return of its own' in c, (
            '%s: must state that provincial corporate income tax is reported '
            'on the federal T2' % s['slug'])
        # The federal-only limit on the local figure must be on every page.
        assert 'active federal corporations only' in c, (
            '%s: the Corporations Canada figure must be qualified as federal'
            % s['slug'])
        io.open(os.path.join(HERE, s['slug'] + '.html'), 'w',
                encoding='utf-8').write(c)
        print('%-62s %6d bytes   excerpt %d' % (s['slug'], len(c.encode()),
                                                len(s['excerpt'])))

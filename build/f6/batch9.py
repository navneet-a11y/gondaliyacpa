# -*- coding: utf-8 -*-
"""Family 6 batch 9: the last F6 URL the plan names by hand.

WHY THIS PAGE AND NOT ANOTHER.

After batch 8 the family's Appendix A list is closed. Of its 38 slugs: 17
built, 17 struck as restatements of subjects already published, 4 held
(British Columbia, shelf-corporation maintenance, dormant-corporation
upkeep, no-bookkeeping). Every one of those four holds was taken with a
positive reason and none of them has changed, so none is reopened here.

What is left is not in Appendix A at all. Plan line 1144 names three example
F6 URLs, and batch 7 noted at the time that only one of the three was in
Appendix A:

  /best/nil-t2-filing-services-in-canada/               the pilot, live
  /best/order-to-file-six-unfiled-t2-years/             built in batch 7
  /best/ways-to-catch-up-unfiled-corporate-tax-returns/ THIS PAGE

This one is specified harder than any other URL in the family. Plan line 1167
gives it a full row: the URL, the SEO title, the meta description and the H1,
all written out, plus the instruction "No negative claim about any named
provider". Line 1240's F6 keyword list carries "best way to catch up unfiled
corporate returns" as well. It is the last F6 URL the plan names by hand and
it was never built.

IT IS NOT THE STRUCK `cheapest-way-to-catch-up-on-unfiled-corporate-tax-
returns/`. Batch 8 struck that Appendix A slug as a restatement of
multiple-back-years, and that strike stands. This is a different page with a
different axis, which is the next thing to establish.

THE AXIS, AND WHY FOUR LIVE PAGES DO NOT ALREADY HOLD IT. The catch-up
neighbourhood is the most crowded in the family, so the screen here was run
against all four live pages in it rather than against the family as a whole:

  multiple-back-years        how MANY years are open, and what the count
                             changes
  order-to-file-six          the ORDER the queue runs in, and why forwards
  back-into-good-standing    which AUTHORITY holds which record
  when-records-are-lost      WHERE the six figures come from

None of the four asks which ROUTE does the work, and the one live page that
does ask that -- the pilot, "The Channels, and What Each One Needs" -- asks
it about transmitting a single current return. A backlog is a different
question, because a route that files this year does not automatically reach
a year eight years back. That is this page: six routes, and what has to be
true of each before it can carry the OLDEST open year rather than the newest.

WHAT THIS PAGE DOES NOT ASSERT, AND WHY.

Plan line 1167's description promises "published prices and published
features for each", and line 1214 requires a published price column and a
published feature column per entry, sourced from "competitor published price
pages, screenshot-dated monthly". Two things stop that being built here, and
neither is a judgement call:

  1. Hard rule 4 and CLAUDE.md's approvals section. Competitor pages carry
     only the published price and the date it was captured, and every
     competitor page needs Sharad Gondaliya's approval before going live.
     Nothing here may put a competitor's price on the site unreviewed.
  2. The 19 live pages of this family name no provider at all, and that is
     the pattern Sharad Gondaliya has been reviewing since the pilot.

So the page follows the pilot's own solution to exactly this problem rather
than inventing one. The pilot's table_info reads: "The first three rows
describe a channel rather than a price: what a route costs depends on who is
engaged and what the year holds, and no figure placed in those rows would
hold for everyone using them." The same holds here, per route and per year.
Our own published fee is the one price on the page, as on all 19.

The meta description is therefore NOT the plan's line 1167 string. That
string describes a page with competitor prices in it, and publishing it over
a page without them would be a meta description that misdescribes its own
page. The deviation is logged in docs/decisions.md, which overrides the plan
where the two disagree. Everything else from line 1167 -- the URL, the title,
the H1, the no-negative-claim instruction -- is used exactly as written.

NO UNSOURCEABLE CLAIM ABOUT ANY ROUTE'S REACH. The honest version of this
page would name, for each electronic route, the range of tax years it can
still transmit. That cannot be done today: canada.ca returns no response at
all and laws-lois.justice.gc.ca returns 403 behind a bot challenge, the same
as when Family 6 batch 8 was written on 2026-12-14. Family 2 batch 20 had to
be corrected for asserting figures from memory, so nothing of that kind went
on this page. What the table states instead is structural and needs no
source: certification and access are granted per tax year, so a route's
reach is a thing to settle for the oldest year before the work starts, and
the page says to settle it rather than saying what the answer is.

QUALIFICATION BLOCK. Plan line 392 reaches catch-up and unfiled pages, and
this is squarely one, so warn is PENALTY_BLOCK, published whole.
"""

from batch2 import PRICE, OVERFLOW, SITE, PENALTY_BLOCK

REVIEWED = 'December 15, 2026'
ISO = '2026-12-15'

PAGES = []

PAGES.append(dict(
 slug='ways-to-catch-up-unfiled-corporate-tax-returns',
 appendix='/best/ways-to-catch-up-unfiled-corporate-tax-returns/ (plan line 1167)',
 h1='Best Ways to Catch Up Unfiled Corporate Tax Returns',
 h1_html='Best Ways to Catch Up Unfiled <span>Corporate Tax Returns</span>',
 title='Best Ways to Catch Up Unfiled Corporate Tax Returns',
 desc=('Six routes to catch up unfiled corporate tax returns in Canada, what '
       'each one needs, and which of them can still reach the oldest open '
       'year.'),
 kw='catch up unfiled corporate tax returns',
 eyebrow='Unfiled Years &#183; The Routes &#183; Canada',
 hero_sub=('A route that files this year does not automatically reach a year '
           'eight years back. The oldest open year decides which of the six '
           'is still available, so it is the year to check first.'),
 btn2=('/tools/unfiled-years-checker/', 'Unfiled Years Checker'),
 quick_answer=(
  'There are six routes, and choosing between them is not mainly a question '
  'of price. The corporation can file the years itself through CRA-certified '
  'software, or through CRA&rsquo;s own Corporation Internet Filing where it '
  'has access for the years in question. It can file on paper in the narrow '
  'cases that still permit it. It can have the returns prepared by a '
  'bookkeeper or general preparer who is not registered to transmit them, and '
  'then deal with transmission separately. It can engage a registered EFILE '
  'electronic filer to prepare and transmit the backlog. Or it can use this '
  'service, which transmits as a registered EFILE electronic filer. The '
  'question that narrows the list is not what each route charges but which '
  'route still reaches the oldest open year, because certification and '
  'account access are granted per tax year and an old year is where routes '
  'run out rather than where they get expensive. Settle the oldest year '
  'first, then the list is usually short. A quiet year is ' + PRICE + '.'),
 lead_h2='The Oldest Year Decides, Not the Newest',
 lead_paras=[
  'An owner with a backlog usually starts by asking what it will cost to get '
  'current, and that is the second question rather than the first. The first '
  'is which routes can still carry the oldest year that is open, because the '
  'answer is not the same for a year that closed last spring and a year that '
  'closed eight years ago, and a route that cannot reach the old year is not '
  'a cheaper option but a shorter list.',
  'The reason is structural rather than a matter of anyone&rsquo;s policy. A '
  'corporate return is filed on the rules and the form for its own tax year, '
  'not on this year&rsquo;s, so the software and the access that carry a '
  'return are approved for particular tax years rather than in general. That '
  'is why the practical question for a backlog is asked per year and asked of '
  'the oldest one, and why it is worth establishing before any work is '
  'commissioned rather than discovered partway through.',
  'What this page does not do is tell you the range of years each electronic '
  'route currently reaches. That range changes, and it is published by the '
  'authorities and the software vendors rather than inferable from here. The '
  'table says what to settle for the oldest year. It does not pretend to know '
  'today&rsquo;s answer for a route it does not operate.'],
 table_h2='Six Routes, and What Each Needs for the Oldest Year',
 table_id='routes',
 heads=['Route', 'Who prepares and who transmits',
        'What has to be true for the oldest open year',
        'What each filed year costs'],
 rows=[
  (('The corporation files, through CRA-certified software',
    'The corporation prepares and transmits for itself',
    'The software has to be approved for that tax year, and the corporation '
    'needs its own access for the year',
    'The software licence, plus the owner&rsquo;s own time per year. What '
    'that comes to depends on the product and the number of years'), False),
  (('CRA Corporation Internet Filing, directly',
    'The corporation, through CRA&rsquo;s own service',
    'The corporation needs CRA access, or a web access code, for that '
    'particular year rather than for the current one',
    'No fee for the service itself. The cost is the preparation, whoever '
    'does it'), False),
  (('Paper, in the narrow cases still permitted',
    'Whoever prepares it; Canada Post carries it',
    'The year has to be one of the cases paper is still accepted for, and '
    'the correct form for that tax year has to be used',
    'Postage and preparation. The waiting is the real cost: nothing comes '
    'back until CRA works through the return'), False),
  (('A bookkeeper or general preparer, not registered to transmit',
    'They prepare; transmission is arranged separately',
    'The preparation can be done for any year, but a route to transmit each '
    'year still has to exist and is a separate question',
    'Their fee, usually by the hour or by the year, plus whatever the '
    'transmission route costs'), False),
  (('A registered EFILE electronic filer, engaged for the backlog',
    'They prepare and transmit, on a Form T183CORP signed per year',
    'They need to be able to transmit that tax year, and an officer has to '
    'sign a T183CORP for each year filed',
    'Their fee per year, which varies with how the year is billed and what '
    'the year contains'), False),
  (('This service, transmitting as a registered EFILE electronic filer',
    'Gondaliya CPA Professional Corporation prepares and transmits',
    'The years are identified first, and a Form T183CORP is signed on a '
    'secure screen for each year filed',
    PRICE + ', the same figure for a year eight years back as for last '
    'year&rsquo;s'), True)],
 table_after=[
  'The third column is the one to read first and the one owners read last. '
  'Every row in it is a question about a particular tax year, and none of the '
  'six routes answers it in general. Two corporations with the same number of '
  'open years can have different lists available to them, because the years '
  'themselves are different years.',
  'The fourth column is deliberately uneven, and the unevenness is the honest '
  'answer rather than a gap. Our own figure is a published fee and is stated. '
  'The other five rows describe what the cost is made of, because what a '
  'route costs depends on who is engaged, how they bill and what each year '
  'holds, and a single figure placed in those rows would not hold for '
  'everyone using them. No provider is named and no row is marked as '
  'preferable to another.'],
 table_info=(
  'A quiet year is ' + PRICE + ' at our '
  '<a href="' + SITE + '/pricing/nil-t2-filing-cost/">published fee</a>, '
  'however old the year is. A year that was not quiet is different work and '
  'is handled at gondaliyacpa.ca at ' + OVERFLOW + '.'),
 q_h2='Six Things to Settle Before Choosing a Route',
 q_intro=('The first one changes which rows of the table are available at '
          'all, so it is worth answering before the others:'),
 questions=[
  'Which is the oldest tax year that is open? That year, not the most recent '
  'one, is what decides which routes can still carry the backlog.',
  'How many years are open in total? The count does not change the route, but '
  'it changes how long the work takes and how many Forms T183CORP get signed.',
  'Was every one of those years genuinely quiet? A year with activity in it '
  'is different work, and it is identified before anything is charged for it.',
  'Does the corporation still have its own CRA access for the older years? '
  'That is what rows one and two depend on and it is often the thing that '
  'has lapsed.',
  'Has CRA written about any of the years? A demand to file carries its own '
  'date, and that date usually becomes the real deadline for the whole '
  'backlog.',
  'Is a dissolution planned? If so every open year has to be filed before a '
  'clearance certificate can be requested, which fixes the order of work.'],
 warn=PENALTY_BLOCK,
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/unfiled-years-checker/">unfiled years '
  'checker</a> answers the first two questions, the '
  '<a href="' + SITE + '/tools/catch-up-filing-schedule-generator/">catch-up '
  'filing schedule generator</a> turns the answer into dates, and the '
  '<a href="' + SITE + '/tools/unfiled-years-cost-calculator/">unfiled years '
  'cost calculator</a> prices the last column for this route. '
  '<a href="' + SITE + '/guides/catch-up-unfiled-corporate-tax-returns/">The '
  'guide to catching up unfiled corporate tax returns</a> covers a backlog '
  'end to end, '
  '<a href="' + SITE + '/best/order-to-file-six-unfiled-t2-years/">the order '
  'six unfiled years go in</a> covers the sequence once a route is chosen, '
  'and <a href="' + SITE + '/catch-up-nil-t2-filing/">catch-up nil T2 '
  'filing</a> is the service itself.'),
 q_info=(
  'Every return is prepared and transmitted by Gondaliya CPA Professional '
  'Corporation, a registered EFILE electronic filer, and reviewed by a CPA '
  'Ontario member before it is sent. An old year is filed the same way as a '
  'current one and the CRA confirmation is emailed within 3 business days.'),
 dark_h2='One Price a Year, However Far Back It Goes',
 dark_sub=PRICE + '. The figure does not move with the age of the year.',
 cards=[
  ('The oldest year costs what the newest does',
   'There is no catch-up rate and no hourly billing. Six open years are six '
   'returns at the same figure each.'),
  ('One T183CORP per tax year',
   'A Form T183CORP covers one tax year, so each year in a backlog is signed '
   'for separately, on a secure screen.'),
  ('Years are identified before anything is charged',
   'The open years are established first. A year that was not quiet is '
   'handled at gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('Which route is best for a backlog?',
   'That depends on the oldest open year rather than on the number of years. '
   'Settle which routes can still carry that year, and the list of available '
   'routes is usually short enough to choose from on other grounds.'),
  ('Can we file eight years ourselves through software?',
   'It depends whether software approved for each of those tax years is '
   'available to the corporation, and whether it still has CRA access for '
   'them. Both are questions about the individual year rather than about '
   'software in general.'),
  ('Does a route have to be the same for every year in the backlog?',
   'No. The years are separate returns and can be filed by different routes, '
   'although in practice one route that reaches the oldest year is simpler '
   'than two.'),
  ('Is filing the newest year first a way to make a start?',
   'It does not help the older years. Each year is assessed on its own and a '
   'current filing leaves every earlier year outstanding. The order six '
   'unfiled years go in is covered on its own page.'),
  ('Does a year CRA has already assessed need a different route?',
   'No, and it is not out of the backlog either. The third column asks the '
   'same question of that year as of any other, because an assessment does '
   'not close a year or file it. What an assessment changes is what the '
   'filing does when it lands, not which route can carry it.'),
  ('Do we need the original records for the old years?',
   'A quiet year needs a small set of figures rather than a complete file, '
   'and where they have to come from when the records are gone is covered on '
   'its own page.'),
  ('Does using this service cost more for an old year?',
   'No. A quiet year is ' + PRICE + ' whether it closed last spring or eight '
   'years ago, and the fee does not move with the age of the year.'),
  ('What ends the backlog?',
   'Transmitting a return for every open year. Until the last one is in, the '
   'corporation has outstanding years whatever has been filed for the rest.')],
))

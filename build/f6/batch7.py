"""Family 6 batch 7: one listicle, and the first F6 page Appendix A does not list.

WHY THIS SUBJECT, WITH THE `cheapest-way-to-` HALF STILL UNANSWERED.

Appendix A gives the family 38 slugs: 19 `best-way-to-` and 19
`cheapest-way-to-`. After batch 6 the first half is fully resolved -- 14 built,
4 struck as duplicates, British Columbia held with a positive reason -- and the
second half is one question for Sharad Gondaliya that batches 1, 2 and 6 all
declined to pre-empt. Nothing here pre-empts it either.

It does not have to. Plan line 1144 gives the family's URL shape and names
three example URLs, and only ONE of the three is in Appendix A:

  /best/nil-t2-filing-services-in-canada/              the pilot, live
  /best/ways-to-catch-up-unfiled-corporate-tax-returns/ not built
  /best/order-to-file-six-unfiled-t2-years/             THIS PAGE

Line 1240's F6 keyword list carries it too, as "best order to file six unfiled
t2 years". So this is a plan-named F6 URL rather than an off-plan invention,
and it is the only one of the three that is neither live nor a near-duplicate
of a live page: `ways-to-catch-up-unfiled-corporate-tax-returns` would land on
top of `/best/way-to-file-a-nil-t2-for-multiple-back-years/`, which is live.

Recorded as a deviation of a kind the family already carries: the URL is from
the plan's section 6 rather than from Appendix A, and `appendix` below says so
instead of naming a slug that does not exist.

THE AXIS, AND WHY IT IS NOT THE BACK-YEARS PAGE AGAIN. The live back-years
page's table rows are HOW MANY tax years are open. This page's rows are
POSITIONS IN THE QUEUE: what each position carries forward, what is decided
there, and whether the fee here reaches it. Six years is the plan's own number
and it is the shape of the problem -- a six-year run has an earliest year that
starts from nothing, four middle years that each open from the year before, and
a latest year that is the one CRA's letter usually names. The order is the
subject, so the table is ordinal rather than cardinal.

THE QUALIFICATION BLOCK IS CARRIED. Plan line 392 reaches catch-up, unfiled and
deadline pages, and this page is squarely a catch-up page, so PENALTY_BLOCK is
the warn block verbatim -- the reading batch 2's back-years page and batch 3's
demand-letter page both took. Nothing on the page states or implies that a late
nil year is free of consequence.
"""

from batch2 import PRICE, OVERFLOW, SITE, DISCLAIMER, PENALTY_BLOCK

# Checked against the site clock (America/Toronto) immediately before
# publishing, per the batch 3 lesson: Wednesday, December 9, 2026, 13:40 EST.
REVIEWED = 'December 9, 2026'
ISO = '2026-12-09'

PAGES = [dict(
 slug='order-to-file-six-unfiled-t2-years',
 appendix=('not in Appendix A; plan line 1144 names '
           '/best/order-to-file-six-unfiled-t2-years/ as an F6 example URL, '
           'and line 1240 carries the keyword'),
 h1='The Order Six Unfiled T2 Years Go In',
 h1_html='The Order <span>Six Unfiled T2 Years</span> Go In',
 title='The Order Six Unfiled T2 Years Go In',
 desc=('Six unfiled corporate years go in earliest first, because each year '
       'opens from the one before it. What each position settles, and what '
       'the fee covers.'),
 kw='order to file six unfiled t2 years',
 eyebrow='Six Unfiled Years &#183; Filing Order &#183; Canada',
 hero_sub=('Each tax year opens from the closing figures of the year before '
           'it, so the queue runs earliest first. Starting at the newest year '
           'is the one order that makes more work.'),
 btn2=('/tools/catch-up-filing-schedule-generator/',
       'Catch-Up Schedule Generator'),
 quick_answer=(
  'Earliest year first, then each year in turn, and the newest year last. The '
  'reason is mechanical rather than a preference: a corporate return opens '
  'with the closing balance sheet of the year before it, so the second year '
  'cannot be prepared until the first one is settled, and a six-year run has '
  'five of those joins in it. Filing the newest year first does not close the '
  'five behind it, and it usually has to be redone once the earlier years '
  'establish the figures it was supposed to start from. The returns go in as '
  'six separate filings, each with its own Form T183CORP, and each quiet year '
  'is ' + PRICE + '. A year somewhere in the middle that turns out not to be '
  'quiet does not stop the run; it is priced differently and the queue carries '
  'on around it.'),
 lead_h2='Why the Queue Runs Forwards',
 lead_paras=[
  'A corporation that has not filed for six years does not owe one large '
  'return. It owes six, one for each tax year it existed through, and they are '
  'not independent of each other. Every T2 starts from where the last one '
  'finished: the closing balance sheet of one year is the opening balance '
  'sheet of the next, the capital cost allowance classes carry their '
  'undepreciated balances forward, and any loss that was not used sits waiting '
  'for a year that can use it. That chain is why the order is not a matter of '
  'taste.',
  'Work backwards and the chain fights you. Preparing the newest year first '
  'means inventing opening figures that the five earlier returns have not '
  'established yet, and when those returns are filed and the figures turn out '
  'to be something else, the newest return is wrong and has to be amended. '
  'Work forwards and each return hands the next one its opening position, '
  'which is the way the returns were designed to be read.',
  'The six go to the Canada Revenue Agency as six transmissions rather than '
  'one package. Each carries its own <a href="' + SITE + '/guides/'
  't183corp-signing-and-transmission/">Form T183CORP</a> signed by an officer, '
  'each gets its own confirmation, and each is assessed on its own. The '
  '<a href="' + SITE + '/tools/catch-up-filing-schedule-generator/">catch-up '
  'filing schedule generator</a> puts dates against the queue, and '
  '<a href="' + SITE + '/catch-up-nil-t2-filing/">catch-up nil T2 filing</a> '
  'is the service page for the run itself.'],
 table_h2='What Each Position in the Queue Decides',
 table_id='queue',
 heads=['Position', 'What it opens from', 'What is settled here',
        'Inside the fee here'],
 rows=[
  (('Year 1, the earliest open year',
    'Nothing carried in. Where it is the corporation&rsquo;s first return '
    'ever, the opening position is the incorporation itself',
    'Form Schedule 24 belongs on this return rather than a later one, and the '
    'share capital, any shareholder loan and the opening asset classes are '
    'established here for all five years above it',
    'Yes, where the year was quiet'), True),
  (('Years 2 to 5, the middle of the run',
    'The closing balance sheet of the year immediately below it',
    'Each one carries the asset classes and any unused loss forward one step. '
    'A middle year that had revenue in it breaks the quiet run at that point '
    'and nowhere else',
    'Yes, for each year that was quiet'), False),
  (('Year 6, the latest completed year',
    'Year 5&rsquo;s closing figures, which is why it is prepared last',
    'This is usually the year a CRA letter names, and filing it alone leaves '
    'the five below it open',
    'Yes, where the year was quiet'), False),
  (('The year now running',
    'Year 6&rsquo;s closing figures, once that year end has passed',
    'Nothing yet: its tax year has not ended, so no return is due and none '
    'can be filed',
    'Not yet; it becomes an ordinary filing when its year end arrives'),
   False),
  (('A final return, where the corporation is being wound up',
    'The last completed year, and it runs to the dissolution date rather than '
    'to a year end',
    'It is due six months after the dissolution date and comes after every '
    'earlier year in the queue',
    'Priced as a quiet year where it is one, through the final return '
    'service'), False),
  (('The clearance certificate',
    'Every one of the returns above it, transmitted',
    'Not a return at all. It is requested after the run is complete, and an '
    'outstanding year is what holds it up',
    'No: a request to CRA rather than a filing'), False)],
 table_after=[
  'The first and last rows are the two that get out of order in practice. '
  'Schedule 24 belongs with the earliest return in the run because it is the '
  'first-return schedule, and a corporation that starts at the newest year '
  'often files it in the wrong place. The clearance certificate is the mirror '
  'image: it is not a return, it cannot be requested early, and an unfiled '
  'year anywhere in the six is enough to hold it.',
  'The fourth row is there because it is the question most often asked about '
  'the wrong year. The year currently running is not part of the backlog. Its '
  'tax year has not ended, so nothing about it is late and nothing about it '
  'can be filed yet.'],
 table_info=(
  'Each quiet year in the queue is ' + PRICE + ' at our '
  '<a href="' + SITE + '/pricing/nil-t2-filing-cost/">published fee</a>, '
  'whether the run is two years or six. A year that was not quiet is '
  'different work and is handled at gondaliyacpa.ca at ' + OVERFLOW + '.'),
 q_h2='Six Things to Settle Before the First Return Goes In',
 q_intro=('The first two set the length of the queue, and getting them wrong '
          'is what makes a run have to be done twice:'),
 questions=[
  'Which years are actually open? The corporation&rsquo;s own filing history '
  'is the record, not memory, and a year that was assessed arbitrarily is '
  'filed rather than skipped.',
  'What is the tax year end on CRA&rsquo;s record? The queue is built from it, '
  'and a year end that was changed at some point splits the run differently '
  'from what the owner remembers.',
  'Was each year genuinely quiet, year by year? The test is applied to each '
  'year separately, so a six-year run can be five quiet years and one that is '
  'not.',
  'Where is the earliest return in the run relative to incorporation? If it is '
  'the first return the corporation has ever filed, Schedule 24 goes on it.',
  'Is there a loss anywhere in the run? It carries forward through the queue, '
  'which is one more reason the earlier returns have to be settled first.',
  'Is the corporation being dissolved at the end of this? If so the final '
  'return is a seventh filing with its own due date, and the clearance '
  'certificate comes after it rather than with it.'],
 warn=PENALTY_BLOCK,
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/outstanding-returns-count-checker/">'
  'outstanding returns count checker</a> takes the first question, the '
  '<a href="' + SITE + '/guides/catch-up-unfiled-corporate-tax-returns/">guide '
  'to catching up unfiled corporate tax returns</a> covers the run end to end, '
  'and <a href="' + SITE + '/guides/final-t2-and-dissolution/">the final T2 '
  'and dissolution</a> takes the last two rows of the table.'),
 q_info=(
  'Every return in the queue is prepared and transmitted by Gondaliya CPA '
  'Professional Corporation, a registered EFILE electronic filer, and reviewed '
  'by a CPA Ontario member before it is sent. The years are prepared in the '
  'order above and each confirmation is emailed within 3 business days of that '
  'year being transmitted.'),
 dark_h2='Six Quiet Years, Six Returns',
 dark_sub=PRICE + '. One price per year, in whatever order the queue needs.',
 cards=[
  ('The length of the run does not change the price',
   'Six quiet years is six returns at the same figure each. There is no '
   'package rate and no hourly billing, so the fee for a run is arithmetic '
   'rather than a quote.'),
  ('One signature per year',
   'A Form T183CORP covers one tax year, so a six-year run is six forms. All '
   'of them can be signed on screen in one sitting.'),
  ('A year that was not quiet',
   'It is identified before anything is charged for it and handled at '
   'gondaliyacpa.ca at ' + OVERFLOW + '. The quiet years around it stay at the '
   'fee above.')],
 faq=[
  ('Why not file the most recent year first and catch up later?',
   'Because that return opens from the previous year&rsquo;s closing figures, '
   'and until the earlier returns are filed those figures are not established. '
   'Filing it first also leaves every earlier year open, so it does not '
   'shorten the queue by anything.'),
  ('Can the six years go in on the same day?',
   'They can be prepared together and transmitted one after another in a '
   'single sitting. They are still six separate returns with six '
   'confirmations, and they are still prepared earliest first because of the '
   'figures each one hands the next.'),
  ('How many T183CORP forms is that?',
   'One for each tax year, so six. The form authorises the transmission of one '
   'return, and there is no version of it that covers a range of years.'),
  ('Does Schedule 24 go on all six?',
   'No. It is the first-return schedule, so it belongs on the earliest return '
   'in the corporation&rsquo;s history. In a six-year run that is the first '
   'year of the queue only where the corporation has never filed before.'),
  ('One of the six years had a little revenue. Does that stop the run?',
   'No. The test is applied year by year. That year is not a quiet year and is '
   'different work, and the years on either side of it are unaffected.'),
  ('What if CRA already assessed one of the years itself?',
   'The return for that year is still prepared and filed. An assessment made '
   'without a return is CRA&rsquo;s own estimate, and the filed return is what '
   'replaces it with the corporation&rsquo;s figures.'),
  ('Is the current year part of the six?',
   'Not until its tax year ends. A year that is still running is not late and '
   'cannot be filed, so it sits outside the backlog by definition.'),
  ('We want to dissolve once the six are in. What is the order?',
   'The six first, earliest to latest, then the final return covering the '
   'period to the dissolution date, then the clearance certificate request. '
   'That last step is not a filing and it is held up by any year still open.')],
)]

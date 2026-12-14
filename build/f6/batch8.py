# -*- coding: utf-8 -*-
"""Family 6 batch 8: the first three pages from Appendix A's `cheapest-way-to-`
half, chosen by subject rather than by token.

WHAT THIS BATCH SETTLES, AND WHAT IT DELIBERATELY DOES NOT.

After batch 7 the `best-way-to-` half is closed: 14 built, 4 struck as
duplicates, British Columbia held with a positive reason. That leaves
Appendix A's other 19 slugs, every one of them opening `cheapest-way-to-`,
which batches 1, 2, 6 and 7 all declined to pre-empt because hard rule 4 says
never claim cheapest.

This batch does not answer that question either. It goes around it, by
screening the 19 on subject and building only the ones that are worth a page
whatever Sharad Gondaliya rules about the word. The screen, run against the
16 live F6 pages and against live-slugs.json:

  BUILD (3)   avoid-late-filing-penalties-on-a-t2     no prose page exists;
                                                      only two calculators do
              bring-an-old-corporation-back-into-     nothing on the site
                good-standing                         covers revival at all
              file-a-nil-t2-for-a-second-corporation  nothing covers owning
                                                      more than one

  HOLD (3)    maintain-a-shelf-corporation-in-canada  /guides/shelf-corporation-
                                                      compliance/ AND the F1
                                                      vertical are both live
              keep-a-dormant-corporation-compliant    the dormant cluster is
                                                      already split across 8
                                                      URLs and a PDF
              file-corporate-taxes-with-no-           the live lost-records
                bookkeeping                           page's own axis is "a
                                                      quiet year needs six
                                                      figures, not a filing
                                                      cabinet", which is this
                                                      subject

  STRIKE (13) file-a-nil-t2-return-in-canada          = online-in-canada
              file-five-years-of-nil-t2-returns       = multiple-back-years
              catch-up-on-unfiled-corporate-tax-      = multiple-back-years
                returns                                 (struck once already)
              file-back-taxes-for-an-inactive-corp    = multiple-back-years
              dissolve-a-canadian-corporation         = before-dissolving
              close-a-corporation-with-no-activity    = before-dissolving
              file-a-final-t2-before-dissolution      = before-dissolving
              handle-a-cra-demand-to-file-letter      = after-a-cra-demand-letter
              file-corporate-taxes-for-a-holding-co   = for-a-holding-company
              file-a-nil-t2-for-a-startup-with-no-    = for-a-startup-with-no-
                income                                  revenue
              file-a-nil-t2-without-a-monthly-        = with-a-fixed-fee
                accounting-plan
              get-a-nil-t2-filed-by-a-cpa             = the pilot
              file-a-t2-for-a-numbered-company        struck in the best half

So 13 of the 19 are the same subjects the family has already published, asked
with a price framing. That is the substantive finding of this batch and it is
worth more than the three pages: the `cheapest-way-to-` half is not 19 missing
pages, it is six subjects and thirteen restatements.

THE SLUG. Identical treatment to the `best-way-to-` half, which batch 2
logged: the Appendix A slug minus its leading superlative, with the CPT's
`best` rewrite base supplying the only word in the URL. `cheapest` appears
nowhere -- not in a slug, not in a title, not in an H1, not in an H2, not in
body copy. No page ranks anything, no table is sorted by price, and no
provider is named. That is the pattern batch 1 set and Sharad Gondaliya's to
accept or reject; nothing here widens it.

NO NEW STATUTORY CLAIMS, AND ONE REASON THAT MATTERS TODAY. Fifteen of the 16
live F6 pages cite no provision at all; the family's convention is operational
prose. These three keep it. The penalties page in particular asserts no rate,
no percentage and no dollar figure of its own: every number on it comes out of
PENALTY_BLOCK, which is the plan's own approved wording, published whole.

That is not only convention. laws-lois.justice.gc.ca answered on 2026-12-11,
when Family 2 batch 21 was sourced against it, and today it returns 403 behind
a bot challenge. Asserting a late-filing rate from memory is exactly what
batch 20 of Family 2 had to be corrected for. No figure went on these pages
that could not be sourced, so nothing had to be.
"""

from batch2 import PRICE, OVERFLOW, SITE, PENALTY_BLOCK

REVIEWED = 'December 14, 2026'
ISO = '2026-12-14'

PAGES = []

# ------------------------------------------------- 1, what being late costs
PAGES.append(dict(
 slug='way-to-avoid-late-filing-penalties-on-a-t2',
 appendix='/cheapest-way-to-avoid-late-filing-penalties-on-a-t2/',
 h1='What Being Late With a T2 Actually Costs',
 h1_html='What Being Late With a <span>T2</span> Actually Costs',
 title='What Being Late With a T2 Actually Costs',
 desc=('The consequences of a late T2 are not all percentages, and the ones '
       'that reach a corporation owing nothing are the ones nobody warns '
       'about.'),
 kw='t2 late filing penalty',
 eyebrow='Late Filing &#183; What It Costs &#183; Canada',
 hero_sub=('The headline penalty is a percentage of tax owing, so a '
           'corporation that owes nothing is not where it lands. Five other '
           'consequences are, and they do not expire.'),
 btn2=('/tools/t2-late-filing-penalty-calculator/',
       'Late Filing Penalty Calculator'),
 quick_answer=(
  'Filing late and owing nothing are two different problems, and most advice '
  'only addresses the first. The percentage late-filing penalty is computed '
  'on tax owing, so on a year where the corporation owes $0.00 the percentage '
  'is applied to nothing. That is the whole of the good news and it is why '
  'the question needs asking a second way: what does a late return cost when '
  'that percentage comes out at zero? The answer is a list of things that '
  'are not money and do not expire. The tax year stays open indefinitely. '
  'CRA can demand the return in writing and, if it is not produced, assess '
  'the corporation on figures it works out itself. A clearance certificate '
  'will not be issued while any year is outstanding, which stops a '
  'dissolution. And a non-resident-owned corporation is on a different rule '
  'with a daily amount attached. Filing the year is what ends all five, and a '
  'quiet year is ' + PRICE + '.'),
 lead_h2='Why the Percentage Misses a Quiet Year',
 lead_paras=[
  'A late-filing penalty on a corporate return is computed as a percentage of '
  'the tax that was owing and unpaid when the return was due. That design is '
  'deliberate: the penalty is meant to scale with what was withheld from the '
  'public purse. It also means the formula has a floor built into it. Where '
  'the corporation had no income, claimed no deductions against income it did '
  'not have and owes $0.00 for the year, the percentage is applied to zero '
  'and produces zero, however many months late the return is.',
  'Owners hear that and conclude the year can wait, which is the error this '
  'page exists to correct. The percentage is one consequence of being late '
  'and it is the only one that works this way. The others do not look at '
  'whether tax was owing. They look at whether a return was filed, and a '
  'return that was never filed fails that test in year one and goes on '
  'failing it in year nine.',
  'The qualification below is the full statement of both halves, and it is '
  'published whole rather than quoted in part, because the half that is good '
  'news is useless without the half that is not.'],
 table_h2='Five Consequences, and Which Ones Reach a Quiet Year',
 table_id='consequences',
 heads=['What follows a late return', 'What it is measured against',
        'Does it reach a year owing $0.00', 'What ends it'],
 rows=[
  (('The percentage late-filing penalty',
    'The tax owing and unpaid at the filing due date',
    'No. A percentage of $0.00 is $0.00, and the number of months late does '
    'not change that',
    'Nothing to end. It never arose'), True),
  (('The tax year staying open',
    'Whether a return for that year has been transmitted and assessed',
    'Yes, in full. The year does not close on its own and there is no point '
    'at which it stops being outstanding',
    'Filing the return for that year, and nothing else'), False),
  (('A demand to file, in writing',
    'Whether CRA has a return it expected and did not receive',
    'Yes. The demand asks for the return, not for money, so a nil year is '
    'squarely within what it can ask for',
    'Producing the return by the date the demand names'), False),
  (('An assessment made without the return',
    'CRA&rsquo;s own estimate of the corporation&rsquo;s position, built '
    'without its figures',
    'Yes, and it is the consequence that bites hardest here: an estimate made '
    'for a quiet year can show tax owing where none was',
    'Filing the real return, which replaces the estimate with the '
    'corporation&rsquo;s own figures'), False),
  (('A clearance certificate withheld',
    'Whether every year the corporation existed through has been filed',
    'Yes. One outstanding quiet year is enough, and it does not matter which '
    'year it is',
    'Filing every outstanding year, then requesting the certificate'), False),
  (('The daily amount on a non-resident-owned corporation',
    'Days, not tax. It is a different rule from the percentage one',
    'Yes. This is the one money consequence that can reach a corporation '
    'owing no tax, and the figures are in the qualification below',
    'Filing the return, which stops the days accruing'), False)],
 table_after=[
  'Rows two to five are the reason a quiet year is worth filing on a date '
  'rather than eventually. None of them is a bill, none of them resolves '
  'itself, and all four are cleared by the same act: transmitting the return. '
  'An owner who has been told the percentage comes to nothing has been told '
  'something true about row one and nothing at all about the rest of the '
  'table.',
  'The fourth row is the one that surprises people, because it inverts the '
  'assumption. An assessment raised without the return is an estimate, and an '
  'estimate of a corporation nobody filed for is not obliged to arrive at '
  'nil. Replacing it means filing the year it was raised for, which is the '
  'same work as filing the year on time, done later and under more pressure.'],
 table_info=(
  'A quiet year is ' + PRICE + ' at our '
  '<a href="' + SITE + '/pricing/nil-t2-filing-cost/">published fee</a>, '
  'whether it is filed on its due date or eight years after it. A year that '
  'was not quiet is different work and is handled at gondaliyacpa.ca at '
  + OVERFLOW + '.'),
 q_h2='Five Questions That Decide What a Late Year Costs You',
 q_intro=('The first two separate the corporations this page is about from '
          'the ones it is not:'),
 questions=[
  'Did the corporation owe tax for the year? If it did, row one of the table '
  'is live and this is not a nil filing question at all.',
  'Is the corporation non-resident-owned? That moves it onto the daily rule '
  'in the qualification below, which is measured in days rather than in tax.',
  'Has CRA written? A demand to file carries its own date, and that date is '
  'the one that matters rather than the original due date.',
  'Has an assessment already been raised for the year? If so the return is '
  'still filed; it replaces the estimate rather than being added to it.',
  'Is a dissolution planned? Then every outstanding year has to be filed '
  'before the clearance certificate can be requested, which usually sets the '
  'real deadline.'],
 warn=PENALTY_BLOCK,
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/t2-late-filing-penalty-calculator/">late '
  'filing penalty calculator</a> takes the first question, the '
  '<a href="' + SITE + '/tools/cra-demand-to-file-deadline-calculator/">demand '
  'to file deadline calculator</a> the third, and the '
  '<a href="' + SITE + '/tools/arbitrary-assessment-response-checker/">'
  'arbitrary assessment response checker</a> the fourth. '
  '<a href="' + SITE + '/guides/catch-up-unfiled-corporate-tax-returns/">The '
  'guide to catching up unfiled corporate tax returns</a> covers a backlog '
  'end to end, and '
  '<a href="' + SITE + '/catch-up-nil-t2-filing/">catch-up nil T2 filing</a> '
  'is the service for a year already late.'),
 q_info=(
  'Every return is prepared and transmitted by Gondaliya CPA Professional '
  'Corporation, a registered EFILE electronic filer, and reviewed by a CPA '
  'Ontario member before it is sent. A late year is filed the same way as a '
  'current one and the CRA confirmation is emailed within 3 business days.'),
 dark_h2='A Late Quiet Year Costs the Same as an Early One',
 dark_sub=PRICE + '. The fee does not move with how late the year is.',
 cards=[
  ('No surcharge for lateness',
   'A year filed eight years after its due date is the same figure as a year '
   'filed on it. There is no hourly billing and no catch-up rate.'),
  ('One form per year, however old',
   'A Form T183CORP covers one tax year. An old year needs its own, signed on '
   'screen like any other.'),
  ('A year that was not quiet',
   'It is identified before anything is charged for it and handled at '
   'gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('If the corporation owes nothing, does the percentage come to zero?',
   'The percentage late-filing penalty is computed on tax owing, so on a year '
   'owing $0.00 it produces $0.00. The qualification above states that '
   'together with everything it does not cover, and the four other rows of '
   'the table are the part that still applies.'),
  ('How long does an unfiled year stay open?',
   'Indefinitely. There is no point at which an unfiled tax year closes '
   'itself, and no number of later years filed on time closes an earlier one.'),
  ('CRA assessed a year we never filed. Do we still file it?',
   'Yes. An assessment raised without a return is CRA&rsquo;s estimate of the '
   'position. Filing the return is what replaces that estimate with the '
   'corporation&rsquo;s own figures.'),
  ('Does filing the newest year protect us while the old ones wait?',
   'No. Each year is assessed on its own, so a current filing says nothing '
   'about the years behind it and leaves every one of them outstanding.'),
  ('We are non-resident-owned. What changes?',
   'A different rule applies, measured in days rather than in tax owing, and '
   'the amounts are stated in the qualification above. It is the one money '
   'consequence on this page that can reach a corporation owing no tax.'),
  ('Does being late stop us dissolving?',
   'In effect, yes. The clearance certificate is not issued while a year is '
   'outstanding, and the dissolution waits on the certificate.'),
  ('Is interest charged on a nil year?',
   'Arrears interest is charged on amounts owing. Where the corporation owes '
   'nothing for the year there is no balance for interest to run on, which is '
   'the same arithmetic as row one of the table.'),
  ('What actually ends all of this?',
   'Transmitting the return for the year. That single act closes the year, '
   'answers a demand, displaces an estimate and unblocks a clearance '
   'certificate request.')],
))

# ------------------------------------------------------- 2, good standing
PAGES.append(dict(
 slug='way-to-bring-an-old-corporation-back-into-good-standing',
 appendix='/cheapest-way-to-bring-an-old-corporation-back-into-good-standing/',
 h1='Bringing an Old Corporation Back Into Good Standing',
 h1_html='Bringing an Old Corporation Back Into <span>Good Standing</span>',
 title='Bringing an Old Corporation Back Into Good Standing',
 desc=('Good standing is not one status. CRA and the incorporating registry '
       'keep separate records, and satisfying one does nothing for the '
       'other.'),
 kw='bring a corporation back into good standing',
 eyebrow='Good Standing &#183; Corporate Records &#183; Canada',
 hero_sub=('Two authorities, two records, two definitions. A corporation can '
           'be current with CRA and struck by its registry on the same day.'),
 btn2=('/tools/corporate-revival-requirement-checker/',
       'Revival Requirement Checker'),
 quick_answer=(
  'There is no single register that says a corporation is in good standing. '
  'There are at least two, kept by bodies that do not talk to each other for '
  'this purpose. The incorporating registry, federal or provincial, cares '
  'whether the annual return was filed, whether a registered office and '
  'director information are current, and whether the corporation was struck '
  'or dissolved for failing at those. The Canada Revenue Agency cares whether '
  'a T2 was filed for every tax year the corporation existed through. Fixing '
  'one does nothing for the other, and the order between them matters: a '
  'corporation that has been dissolved by its registry generally has to be '
  'revived before its filings mean anything, while a corporation that is '
  'merely in default can usually file in either order. Each quiet tax year in '
  'the backlog is ' + PRICE + '. Registry fees are the registry&rsquo;s and '
  'are not part of that.'),
 lead_h2='Two Records, and Why Owners Only Find One',
 lead_paras=[
  'A corporation exists because a registry says so, and it is taxed because '
  'the Income Tax Act says so. Those are separate facts kept in separate '
  'places. Corporations Canada or the provincial registry holds the first: '
  'the articles, the registered office, the directors, and the annual return '
  'that confirms them. CRA holds the second: the business number, the tax '
  'year ends, and the return filed or not filed for each one.',
  'Owners usually discover one of the two and assume it is the whole picture. '
  'A letter from CRA sends them to catch up the tax years, after which the '
  'registry still shows the corporation in default or struck. A registry '
  'notice sends them to file the annual return, after which the tax years are '
  'still outstanding. Neither is wrong about its own record and neither '
  'record is the corporation&rsquo;s standing on its own.',
  'The practical consequence is an order of operations. If the registry has '
  'dissolved the corporation, it is not a live corporation to file for, so '
  'revival normally comes first. If the corporation is in default but still '
  'on the register, the two tracks can run together. The '
  '<a href="' + SITE + '/tools/corporate-revival-requirement-checker/">'
  'revival requirement checker</a> settles which of those two situations a '
  'corporation is in.'],
 table_h2='What Each Authority Looks At',
 table_id='standing',
 heads=['Who holds the record', 'What it considers out of standing',
        'What restores it', 'Inside the fee here'],
 rows=[
  (('The Canada Revenue Agency',
    'A tax year the corporation existed through with no T2 filed against it, '
    'for any reason including that the year was quiet',
    'The return for each outstanding year, transmitted and assessed. Each '
    'year is separate and the oldest is prepared first',
    'Yes, for each year that was quiet'), True),
  (('Corporations Canada, for a federal corporation',
    'An annual return not filed, or a registered office or director record '
    'that no longer reflects reality',
    'The annual return for each year it was missed, filed with the registry '
    'rather than with CRA, and the corporate records brought up to date',
    'No. It is a registry filing, not a tax return'), False),
  (('The provincial registry, for a provincial corporation',
    'The same, under that province&rsquo;s own rules, which differ on how '
    'long default runs before the corporation is struck',
    'That province&rsquo;s annual filing and its own fee, through its own '
    'portal',
    'No'), False),
  (('The registry again, where the corporation was dissolved',
    'The corporation is not in default. It has stopped existing, which is a '
    'different problem and not one filings alone solve',
    'Articles of revival, with whatever the registry attaches as a condition. '
    'Some registries require tax filings to be current as part of it',
    'No, but the tax years it may require are'), False),
  (('CRA&rsquo;s other accounts',
    'A GST/HST or payroll account still open and unfiled against, which can '
    'be outstanding even where the corporation never traded',
    'Filing or closing each account on its own terms. An open account is not '
    'closed by filing the T2',
    'No. These are separate returns from the T2'), False),
  (('Whoever asked the question',
    'A bank, a buyer&rsquo;s lawyer or an insurer that wants a certificate of '
    'status or compliance before it acts',
    'The certificate, which the registry issues once its own record is clean. '
    'It says nothing about the tax years',
    'No, and worth knowing: a clean certificate does not mean the T2s are '
    'filed'), False)],
 table_after=[
  'The last row is the one that costs people money. A certificate of status '
  'answers the registry&rsquo;s question and only that one. A corporation can '
  'hold a clean certificate on Monday and receive a demand to file for six '
  'tax years on Tuesday, and nothing about those two facts is contradictory.',
  'The fourth row is where the order of operations is forced. A dissolved '
  'corporation is not a corporation, so there is a real question about what '
  'filing for it even means. Revival is the step that makes the rest '
  'coherent, and some registries will not grant it until the tax side is '
  'dealt with, which is why the two tracks have to be looked at together '
  'rather than one after the other by habit.'],
 table_info=(
  'Each quiet tax year in the backlog is ' + PRICE + ' at our '
  '<a href="' + SITE + '/pricing/nil-t2-filing-cost/">published fee</a>. '
  'Registry fees, revival fees and annual return fees are set by the registry '
  'and are not part of it. A tax year that was not quiet is handled at '
  'gondaliyacpa.ca at ' + OVERFLOW + '.'),
 q_h2='Six Things to Establish Before Starting',
 q_intro=('The first question decides whether anything else on this page '
          'applies in the order it is written:'),
 questions=[
  'Is the corporation still on the register, or has it been dissolved? Those '
  'are different problems and the second one normally has to be solved first.',
  'Which registry is it? Federal and each province run their own rules, their '
  'own fees and their own definitions of how long default lasts.',
  'How many tax years are outstanding with CRA? The corporation&rsquo;s own '
  'filing history is the record, not memory.',
  'Was each of those years genuinely quiet? The test applies year by year, so '
  'a long backlog can be mostly quiet with one year that is not.',
  'Are there other CRA accounts open? A GST/HST or payroll account can be '
  'outstanding on its own and is not touched by filing the T2.',
  'Who is actually asking? A bank wanting a certificate of status needs the '
  'registry side; a buyer&rsquo;s lawyer in due diligence will want both.'],
 warn=PENALTY_BLOCK,
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/corporate-revival-requirement-checker/">'
  'revival requirement checker</a> takes the first question, the '
  '<a href="' + SITE + '/tools/outstanding-returns-count-checker/">'
  'outstanding returns count checker</a> the third, and '
  '<a href="' + SITE + '/guides/provincial-and-federal-annual-returns/">the '
  'guide to provincial and federal annual returns</a> covers the registry '
  'side that this fee does not.'),
 q_info=(
  'The tax years are prepared and transmitted by Gondaliya CPA Professional '
  'Corporation, a registered EFILE electronic filer, and reviewed by a CPA '
  'Ontario member before they are sent. Registry filings and revival are '
  'dealt with by the registry itself and are not part of this service.'),
 dark_h2='The Tax Years, at One Price Each',
 dark_sub=PRICE + '. The registry side is the registry&rsquo;s own fee.',
 cards=[
  ('Only the tax years are priced here',
   'Each quiet year is the same figure. Annual return fees, revival fees and '
   'certificate fees are set by the registry and paid to it.'),
  ('Oldest year first',
   'The backlog is prepared earliest to latest, because each return opens '
   'from the closing figures of the year before it.'),
  ('A year that was not quiet',
   'It is identified before anything is charged for it and handled at '
   'gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('What does good standing actually mean?',
   'It depends entirely on who is asking. To a registry it means the annual '
   'return and corporate records are current. To CRA it means a return exists '
   'for every tax year. The two are kept separately and neither is the whole '
   'answer.'),
  ('Our corporation was struck off. Can we still file the tax years?',
   'The usual order is revival first, because a dissolved corporation is not '
   'a live corporation to file for. Some registries also require the tax side '
   'to be dealt with as a condition of revival, so the two are looked at '
   'together.'),
  ('We filed the annual return. Are we in good standing now?',
   'With the registry, probably. With CRA, only if every tax year has a '
   'return against it. The annual return is a registry filing and is not a '
   'tax return.'),
  ('We filed all the T2s. Does the registry update?',
   'No. The registry is not told, and it is not looking. Its record is '
   'changed by filing with the registry.'),
  ('The bank gave us a certificate of status. Is that enough?',
   'It answers the registry&rsquo;s question only. A certificate of status '
   'says nothing about whether any tax year has been filed.'),
  ('How far back do the tax years go?',
   'To the first tax year the corporation existed through that has no return '
   'against it. There is no cut-off after which an unfiled year stops being '
   'outstanding.'),
  ('Is there a GST/HST account to deal with as well?',
   'Possibly, and it is easy to miss. An account that was opened and never '
   'used can still be outstanding, and filing the T2 does not close it.'),
  ('Can this be done without reviving, if we just want to dissolve properly?',
   'A corporation already dissolved by the registry is not dissolved cleanly '
   'in the sense a buyer or a bank means. What is appropriate depends on the '
   'registry and on why the question is being asked.')],
))

# --------------------------------------------------- 3, second corporation
PAGES.append(dict(
 slug='way-to-file-a-nil-t2-for-a-second-corporation',
 appendix='/cheapest-way-to-file-a-nil-t2-for-a-second-corporation/',
 h1='Filing for a Second Corporation You Own',
 h1_html='Filing for a <span>Second Corporation</span> You Own',
 title='Filing for a Second Corporation You Own',
 desc=('Owning two corporations does not produce one return. What the second '
       'one shares with the first, what it does not, and what a quiet year in '
       'it costs.'),
 kw='nil t2 for a second corporation',
 eyebrow='Two Corporations &#183; Separate Returns &#183; Canada',
 hero_sub=('A second corporation is a second taxpayer with its own year end, '
           'its own business number and its own return. Very little of it '
           'rides on the first.'),
 btn2=('/tools/multiple-corporation-filing-cost-calculator/',
       'Multiple Corporation Cost Calculator'),
 quick_answer=(
  'Each corporation files its own T2 for each of its own tax years. Owning '
  'both of them changes almost nothing about that. The second corporation has '
  'its own business number, its own tax year end which need not match the '
  'first, its own Form T183CORP for each year, and its own assessment. There '
  'is no joint return, no combined filing and no version of the T2 that '
  'covers two corporations. Where the two are associated, some amounts that '
  'matter to a profitable corporation have to be shared between them, but a '
  'quiet corporation has no income to apply any of that to, so for a nil year '
  'association changes the paperwork rather than the result. A quiet year in '
  'the second corporation is ' + PRICE + ', the same figure as a quiet year '
  'in the first.'),
 lead_h2='Two Corporations Is Two Taxpayers',
 lead_paras=[
  'The common assumption is that a holding company and an operating company, '
  'or two operating companies with the same owner, are in some sense one '
  'filing. They are not. A corporation is its own taxpayer from the day it is '
  'incorporated, and that is true whether it has a hundred shareholders or '
  'one who also owns something else. The second corporation is as much a '
  'separate filer as a company owned by a stranger.',
  'Most of the consequences follow from that and are mechanical. Two year '
  'ends, which are frequently different dates and produce two different due '
  'dates. Two business numbers. Two returns, each assessed on its own, so one '
  'can be accepted while the other is queried. Two Form T183CORP signatures '
  'for each filing round, because the form authorises the transmission of one '
  'return for one corporation for one year.',
  'The place owners expect complication is association, and it is the place '
  'where a quiet year is simplest. Association rules exist to stop one '
  'business splitting itself across several corporations to claim a benefit '
  'more than once; they allocate amounts between corporations that have '
  'income to apply them to. A corporation with no income has nothing to '
  'allocate. The rules still describe the relationship, but for the year in '
  'question they change nothing about the result.'],
 table_h2='What the Second Corporation Shares With the First',
 table_id='shared',
 heads=['What people assume is shared', 'Actually shared',
        'What that means in practice', 'Inside the fee here'],
 rows=[
  (('The return itself',
    'No. One T2 per corporation per tax year, with no joint or combined form',
    'Two corporations with four open years between them is four returns, not '
    'two and not one',
    'Yes, per corporation and per quiet year'), True),
  (('The tax year end',
    'No. Each corporation sets its own, and they are often different dates',
    'Two different due dates to track. A year end inherited from whoever '
    'incorporated the second company is frequently not the one the owner '
    'assumes',
    'Yes. The year end is confirmed against CRA&rsquo;s record before '
    'anything is prepared'), False),
  (('The business number',
    'No. Each corporation has its own, and the returns are filed against '
    'them separately',
    'A return transmitted against the wrong number is a return filed for the '
    'wrong corporation',
    'Yes, and it is checked rather than assumed'), False),
  (('The Form T183CORP',
    'No. One form authorises one return for one corporation for one year',
    'Two corporations with two open years each means four forms, all signable '
    'on screen in one sitting',
    'Yes, one per return'), False),
  (('The small business limit, where the two are associated',
    'Yes, this one genuinely is, and it is the thing association exists to '
    'do',
    'It is allocated between the associated corporations. A corporation with '
    'no income has nothing to apply its share to, so a quiet year is '
    'unaffected either way',
    'Yes, where the year was quiet. A year with income to allocate is not a '
    'quiet year'), False),
  (('A loss in one of them',
    'No. A loss stays inside the corporation that incurred it',
    'The second corporation&rsquo;s loss does not reduce the first '
    'one&rsquo;s tax, and no nil filing here moves anything between them',
    'Yes: a loss year is still reported, and a loss year with no revenue is '
    'still a quiet year'), False)],
 table_after=[
  'The fifth row is the only genuine yes in the table, and it is also the row '
  'that matters least to the page. Association is about sharing a benefit '
  'between corporations that can use it. A corporation reporting no income '
  'cannot use it, so for the year being filed the allocation is a formality '
  'rather than a figure that changes anything.',
  'The last row is worth reading carefully, because it is where a second '
  'corporation is most often misunderstood. A quiet year and a loss year are '
  'not the same thing, but they are not opposites either: a corporation can '
  'have no revenue at all and still have costs, which produces a loss and '
  'leaves the year quiet on the revenue side. That loss belongs to that '
  'corporation and stays there.'],
 table_info=(
  'A quiet year is ' + PRICE + ' at our '
  '<a href="' + SITE + '/pricing/nil-t2-filing-cost/">published fee</a>, per '
  'corporation and per year. There is no second-company rate and no package '
  'price, so the cost of two corporations is arithmetic. A year that was not '
  'quiet is handled at gondaliyacpa.ca at ' + OVERFLOW + '.'),
 q_h2='Five Questions Before Filing the Second One',
 q_intro=('The first two are the ones that most often turn out differently '
          'from what the owner expects:'),
 questions=[
  'What is the second corporation&rsquo;s tax year end on CRA&rsquo;s record? '
  'It is frequently not the first one&rsquo;s, and it is not always the date '
  'the owner remembers choosing.',
  'How many of its years are open? A second corporation set up and then left '
  'alone is the classic case of a backlog nobody noticed starting.',
  'Was each of its years genuinely quiet? The test applies to that '
  'corporation on its own, whatever the other one was doing.',
  'Did anything move between the two? A loan, a transfer of an asset or a '
  'management fee is activity in both corporations and changes what each one '
  'reports.',
  'Does the second corporation hold anything? Shares, property or a bank '
  'balance all appear on its own balance sheet even in a year when nothing '
  'happened.'],
 warn=('Two corporations that transact with each other are not both quiet. A '
       'management fee, rent or interest charged by one to the other is '
       'revenue in whichever one charged it, and that corporation&rsquo;s year '
       'is a full return rather than a nil one. The other side of the same '
       'transaction is a cost and does not by itself end a quiet year.'),
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/multiple-corporation-filing-cost-'
  'calculator/">multiple corporation filing cost calculator</a> takes the '
  'arithmetic for two or more, and '
  '<a href="' + SITE + '/guides/inactive-holding-company-filing/">the guide '
  'to inactive holding company filing</a> covers the case where the second '
  'company is the one holding the shares, and '
  '<a href="' + SITE + '/best/way-to-file-a-nil-t2-for-a-holding-company/">'
  'filing a T2 for a holding corporation</a> is the route page for it.'),
 q_info=(
  'Each corporation&rsquo;s return is prepared and transmitted separately by '
  'Gondaliya CPA Professional Corporation, a registered EFILE electronic '
  'filer, and reviewed by a CPA Ontario member before it is sent. Each gets '
  'its own CRA confirmation, emailed within 3 business days of that return '
  'being transmitted.'),
 dark_h2='Two Corporations, Two Returns, One Price Each',
 dark_sub=PRICE + '. Per corporation, per quiet year.',
 cards=[
  ('No second-company rate',
   'The fee is the same for the second corporation as for the first. There is '
   'no bundle and no discount to ask about.'),
  ('Separate confirmations',
   'Each return is transmitted on its own and gets its own CRA confirmation, '
   'so one can be accepted while the other is still in flight.'),
  ('A year that was not quiet',
   'Identified per corporation before anything is charged, and handled at '
   'gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('Can both corporations go on one return?',
   'No. There is no joint or combined T2. Each corporation files its own '
   'return for each of its own tax years.'),
  ('Do the two have to share a tax year end?',
   'No, and they often do not. Each corporation has its own year end on '
   'CRA&rsquo;s record, which produces its own filing due date.'),
  ('Does association stop the second one being nil?',
   'No. Association allocates amounts between corporations that have income '
   'to apply them to. A corporation with no income has nothing to allocate, '
   'so the year is unaffected.'),
  ('How many T183CORP forms for two corporations and three years each?',
   'Six. One form covers one return for one corporation for one tax year, and '
   'there is no version that spans either corporations or years.'),
  ('Is the second corporation cheaper to file?',
   'It is the same figure. The fee is per corporation and per quiet year, '
   'with no bundle rate, so two corporations is the first price twice.'),
  ('We moved money between them. Is that still a quiet year?',
   'It depends what the movement was. A loan recorded as a loan is a balance '
   'sheet item in both; a management fee charged by one to the other is '
   'revenue in one of them and makes that year a full return.'),
  ('The second corporation only holds shares in the first. Does it file?',
   'Yes. Holding shares is not trading, but the corporation exists, so it '
   'reaches a year end and owes a return for it.'),
  ('One is current and one has four unfiled years. Where do we start?',
   'With the four, earliest first, because each of them opens from the year '
   'before it. The current corporation is unaffected by that backlog.')],
))

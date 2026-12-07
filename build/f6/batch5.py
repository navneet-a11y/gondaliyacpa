"""Family 6 batch 5: one listicle, Appendix A subject 12.

WHY ONTARIO AND NOT THE OTHER TWO PROVINCES. The 2026-12-06 batch 4 entry held
the three province subjects as duplicative of Family 4's twelve Ontario service
pages. Ontario is built here because it has an axis the others do not, and the
axis is not the province: it is the 2021 change that moved the Ontario annual
return off Schedule 546 and the T2 and onto the Ontario Business Registry.

That single change is the reason dormant Ontario corporations have unfiled
annual returns they believe are filed, and it is a then-and-now table rather
than a place table. British Columbia and Alberta have no equivalent change, so
they stay held: an AT1 page would be the Alberta column of this one, which is
one page twice.

Thirteen pages, thirteen axes. This one is the only before-and-after in the
family.
"""

from batch2 import PRICE, OVERFLOW, SITE, DISCLAIMER, PENALTY_BLOCK

REVIEWED = 'December 6, 2026'
ISO = '2026-12-06'

PAGES = [dict(
 slug='way-to-file-a-nil-t2-for-an-ontario-corporation',
 appendix='/best-way-to-file-a-nil-t2-for-an-ontario-corporation/',
 h1='What an Ontario Corporation Files Beyond the Federal T2',
 h1_html='What an <span>Ontario Corporation</span> Files Beyond the Federal T2',
 title='What an Ontario Corporation Files Beyond the Federal T2',
 desc=('Ontario moved its annual return off the T2 and onto its own registry '
       'in 2021. What an Ontario corporation files now, and which filings did '
       'not change.'),
 kw='nil t2 filing for an ontario corporation',
 eyebrow='Ontario &#183; Nil T2 Return &#183; Canada',
 hero_sub=('Ontario used to collect its annual return with the federal T2. It '
           'does not any more, and that one change is behind most Ontario '
           'filing gaps.'),
 btn2=('/tools/schedule-546-ontario-annual-return-checker/',
       'Schedule 546 Checker'),
 quick_answer=(
  'An Ontario corporation files one tax return and keeps one registry profile, '
  'and the two have not travelled together since 2021. The federal T2 carries '
  'Ontario corporate income tax with it, as it has since 2009, so there is no '
  'separate Ontario tax return to file and a quiet year is a nil return at '
  + PRICE + ' here. The Ontario annual return under the Corporations '
  'Information Act used to reach the province on Schedule 546 with that T2. It '
  'now goes through the Ontario Business Registry on its own, which means a '
  'corporation whose only filing is a nil T2 is building up unfiled annual '
  'returns without anything saying so.'),
 lead_h2='One Change in 2021 Explains Most Ontario Filing Gaps',
 lead_paras=[
  'Ontario is unusual in having two things true at once. Its corporate income '
  'tax is collected federally, through the T2, and has been since 2009, so '
  'there is genuinely no second tax return. Its corporate registry filings are '
  'entirely its own, and since 2021 they arrive by a route the T2 does not '
  'touch.',
  'That is the change worth understanding. The Ontario annual return used to '
  'be filed on Schedule 546 as part of the T2, which meant it happened '
  'automatically whenever the tax return was filed and nobody had to think '
  'about it. The province stopped collecting it that way and moved it to the '
  'Ontario Business Registry, where it has to be filed deliberately, with its '
  'own credential, by somebody who knows it is owed.',
  'The obligation did not move with anybody&rsquo;s attention, which is why '
  'dormant corporations are the ones most often behind: a quiet Ontario '
  'corporation whose only annual event is a nil T2 has been filing half of '
  'what it owes. The '
  '<a href="' + SITE + '/guides/provincial-and-federal-annual-returns/">guide '
  'to provincial and federal annual returns</a> covers both halves, and the '
  '<a href="' + SITE + '/tools/ontario-business-registry-filing-checker/">'
  'Ontario Business Registry filing checker</a> says what the registry is '
  'waiting for.'],
 table_h2='Five Ontario Filings, Then and Now',
 table_id='then-and-now',
 heads=['The filing', 'How it used to reach its authority',
        'How it reaches it now', 'Inside the fee here'],
 rows=[
  (('The federal T2 corporate income tax return',
    'To CRA, six months after the tax year-end',
    'Unchanged: to CRA, six months after the tax year-end',
    'Yes, for a quiet year'), True),
  (('Ontario corporate income tax',
    'Collected through the federal T2 since 2009',
    'Unchanged: still collected through the federal T2',
    'Yes, as part of that return'), True),
  (('The Ontario annual return, under the Corporations Information Act',
    'On Schedule 546, filed with the T2',
    'Through the Ontario Business Registry, separately from the T2',
    'No'), False),
  (('A change of registered office or of directors',
    'On a Corporations Information Act notice',
    'Through the Ontario Business Registry, within the time it allows',
    'No'), False),
  (('Employer health tax, where the corporation has payroll',
    'To the province, on its own cycle',
    'Unchanged, and only for as long as there is payroll',
    'No'), False)],
 table_after=[
  'Rows one and two have not changed and are one filing between them, which is '
  'the part of Ontario that is simpler than people expect. Row three is the '
  'one that changed, and it is the whole reason this page exists.',
  'The effect lands on quiet corporations first, because a nil T2 is often the '
  'only thing anyone files for them. An Ontario corporation that has filed its '
  'nil returns faithfully and nothing else since 2021 is behind on its annual '
  'returns, and far enough behind the province can dissolve it for that alone '
  'while its CRA account stays clean.'],
 table_info=(
  'Rows one and two are the return this site files, at our '
  '<a href="' + SITE + '/pricing/nil-t2-filing-cost/">published fee</a> for '
  'each quiet tax year, and the Ontario service pages start at '
  '<a href="' + SITE + '/nil-t2-filing-ontario/">nil T2 filing in Ontario</a>. '
  'Rows three to five are the corporation&rsquo;s own filings with the Ontario '
  'Business Registry or the province and are not priced here.'),
 q_h2='Five Things an Ontario Corporation Should Check',
 q_intro=('The first two are the ones that catch corporations which believe '
          'they are fully filed:'),
 questions=[
  'When was the Ontario annual return last filed, and how? A Schedule 546 '
  'attached to a T2 for a recent year did not reach the province, because that '
  'route no longer carries it.',
  'Is the corporation&rsquo;s profile current on the Ontario Business '
  'Registry? That register is where the province looks, and it is also where '
  'a bank, a buyer or a counterparty looks.',
  'Does the corporation have its Ontario Business Registry company key? '
  'Filing needs one, it is requested separately, and it arrives at the '
  'registered address rather than instantly, so it is worth having before a '
  'deadline rather than on one.',
  'Is the registered office address on the register somewhere mail is still '
  'read? Notices about dissolution go there, and a notice nobody opened runs '
  'its clock anyway.',
  'Is there payroll now, or was there in a past year? Employer health tax and '
  'the payroll account each run on their own cycle and neither is touched by '
  'filing the T2.'],
 warn=PENALTY_BLOCK,
 warn2=('A Schedule 546 attached to a recent T2 does not file the Ontario '
        'annual return. The schedule no longer carries it, so a corporation '
        'relying on that route has an unfiled annual return it believes is '
        'filed.'),
 q_after=(
  'The <a href="' + SITE + '/tools/'
  'schedule-546-ontario-annual-return-checker/">Schedule 546 checker</a> takes '
  'the first question, the <a href="' + SITE + '/tools/'
  'ontario-missed-annual-returns-calculator/">Ontario missed annual returns '
  'calculator</a> counts what is outstanding, and the '
  '<a href="' + SITE + '/tools/extra-provincial-registration-checker/">'
  'extra-provincial registration checker</a> covers carrying on business '
  'outside Ontario.'),
 q_info=(
  'The T2 in rows one and two is prepared and transmitted here by Gondaliya '
  'CPA Professional Corporation, a registered EFILE electronic filer, with '
  'Ontario corporate income tax inside it. The registry filings in rows three '
  'and four are the corporation&rsquo;s own and are not made on its behalf '
  'from this site.'),
 dark_h2='The Return in Rows One and Two',
 dark_sub=PRICE + ', for each quiet tax year an Ontario corporation owes CRA.',
 cards=[
  ('Ontario tax rides with the federal return',
   'Collected through the T2 since 2009. There is no separate Ontario '
   'corporate income tax return to file, and nothing on this site charges for '
   'one.'),
  ('The annual return does not ride with it',
   'Since 2021 it goes through the Ontario Business Registry on its own, and a '
   'quiet corporation has to file it deliberately or not at all.'),
  ('Where a year was not quiet',
   'Income, a dividend, rent or a disposition make it a different return, '
   'handled at gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('Is there a separate Ontario corporate tax return?',
   'No. Ontario corporate income tax has been collected through the federal T2 '
   'since 2009, which is why the first two rows of the table are one filing '
   'rather than two.'),
  ('What happened to Schedule 546?',
   'It was how the Ontario annual return reached the province alongside the '
   'T2. That route no longer carries it, and the annual return goes through '
   'the Ontario Business Registry instead.'),
  ('So a nil T2 does not file my Ontario annual return?',
   'Correct, and it is the most common Ontario gap by a wide margin. The T2 '
   'settles the tax return and leaves the annual return outstanding at the '
   'registry.'),
  ('What is a company key?',
   'The credential the Ontario Business Registry needs before a corporation '
   'can file through it. It is requested from the registry and sent to the '
   'registered address, so it is not something to start looking for on the '
   'deadline.'),
  ('What happens if the Ontario annual returns were missed?',
   'The province can dissolve the corporation for it, independently of '
   'anything CRA does or does not do. Any unfiled tax years would outlive that '
   'dissolution.'),
  ('Is the Ontario annual return the same as the federal one?',
   'No. A federally incorporated corporation also has a Corporations Canada '
   'annual return at $12.00, due on the anniversary of incorporation. An '
   'Ontario corporation has the Ontario one at the Ontario registry.'),
  ('Does an Ontario corporation need extra-provincial registration?',
   'Only to carry on business outside Ontario. Within Ontario its own '
   'incorporation is what gives it standing.'),
  ('What if one of the years was not quiet?',
   'Then it is a different return and the fee here does not reach it. '
   'Gondaliya CPA Professional Corporation handles it at gondaliyacpa.ca at '
   + OVERFLOW + '.')],
)]

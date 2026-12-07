"""Family 6 batch 6: one listicle, Appendix A subject 14.

WHY ALBERTA IS BUILDABLE AND BRITISH COLUMBIA IS NOT. Batch 4 held all three
province subjects as duplicative of Family 4. Batch 5 built Ontario because its
real subject was the 2021 registry change, not the province. Alberta is built
here for a reason of the same kind: Alberta administers its own corporate income
tax, so an Alberta corporation can owe TWO corporate income tax returns for one
twelve-month period, and that is an axis no other page in the family has.

It is also the one province page the hard rules already require content for.
CLAUDE.md rule 8: "Quebec pages state CO-17 is a separate return; Alberta pages
say the same for AT1." The table makes that structural rather than a footnote --
the third column is the AT1, and every cell in it is something Alberta decides
without reference to what CRA received.

That leaves British Columbia, and it stays held for the first time with a
positive reason rather than a cautious one: BC has neither a separate corporate
income tax return (unlike Alberta) nor a registry change worth a page (unlike
Ontario). Its corporate tax rides with the federal T2 exactly as Ontario's does,
so a BC page would be the Ontario page with the interesting row removed.

NO QUALIFICATION BLOCK. Plan line 392 reaches catch-up, unfiled and deadline
pages. This page has a deadline row but is about which return, not about being
late, and it makes no penalty claim -- the same reading applied to the
short-first-year and fixed-fee pages.
"""

from batch2 import PRICE, OVERFLOW, SITE, DISCLAIMER, PENALTY_BLOCK

# Checked against the site clock (America/Toronto) immediately before
# publishing, per the batch 3 lesson. It had rolled past midnight into
# December 7 while this page was being built, so the stamp is the 7th.
REVIEWED = 'December 7, 2026'
ISO = '2026-12-07'

PAGES = [dict(
 slug='way-to-file-a-nil-t2-for-an-alberta-corporation',
 appendix='/best-way-to-file-a-nil-t2-for-an-alberta-corporation/',
 h1='Two Corporate Returns: the T2 and the Alberta AT1',
 h1_html='Two Corporate Returns: the T2 and the <span>Alberta AT1</span>',
 title='Two Corporate Returns: the T2 and the Alberta AT1',
 desc=('Alberta administers its own corporate income tax, so one twelve-month '
       'period can owe two returns. What goes on each, and what the fee here '
       'covers.'),
 kw='nil t2 filing for an alberta corporation',
 eyebrow='Alberta &#183; Nil T2 Return &#183; Canada',
 hero_sub=('Alberta collects its own corporate income tax. The AT1 is a '
           'separate return from the federal T2, and filing one does nothing '
           'for the other.'),
 btn2=('/tools/provincial-return-requirement-checker/',
       'Provincial Return Checker'),
 quick_answer=(
  'Most provinces let CRA collect their corporate income tax inside the '
  'federal T2. Alberta does not: it administers its own under the Alberta '
  'Corporate Tax Act, and the return it wants is the AT1, filed with Alberta '
  'Tax and Revenue Administration. So one twelve-month period can carry two '
  'corporate income tax returns, computed separately and sent to different '
  'authorities on different channels. The fee on this site is ' + PRICE + ' '
  'and it buys the federal T2 for a quiet tax year. The AT1 is a separate '
  'provincial return, it is not included in that fee, and a CRA confirmation '
  'number is not evidence about it.'),
 lead_h2='Alberta Did Not Hand Its Corporate Tax to Ottawa',
 lead_paras=[
  'Ontario, British Columbia and most of the rest let the federal T2 carry '
  'their corporate income tax, which is why a corporation in those provinces '
  'files one corporate return and is done. Alberta kept its own. It assesses '
  'corporate income tax itself, through Alberta Tax and Revenue '
  'Administration, and the AT1 is the return that reaches it. Alberta and '
  'Quebec are the two provinces where that is true.',
  'The two returns look at the same twelve months and are not copies of each '
  'other. Each has its own computation, its own form, its own channel and its '
  'own filing history. Filing one does not file the other, and the '
  'confirmation that comes back from one authority says nothing at all about '
  'the other.',
  'For a quiet year the consequence is narrow and worth stating plainly rather '
  'than leaving to be discovered. The nil return on this site is the federal '
  'T2 and nothing else. Whether Alberta wants an AT1 for a particular quiet '
  'year is Alberta&rsquo;s test to apply rather than something to read off the '
  'federal return, and the <a href="' + SITE + '/guides/'
  'quebec-co17-and-alberta-at1/">guide to the Quebec CO-17 and the Alberta '
  'AT1</a> and the <a href="' + SITE + '/tools/'
  'provincial-return-requirement-checker/">provincial return requirement '
  'checker</a> are where that question belongs.'],
 table_h2='The Same Year, Split Across Two Returns',
 table_id='two-returns',
 heads=['The item', 'On the federal T2', 'On the Alberta AT1',
        'Inside the fee here'],
 rows=[
  (('A quiet tax year with nothing in it',
    'Reported as a nil return: the balance sheet, the shareholder schedule and '
    'a zero income statement',
    'A separate return with its own filing test, applied by Alberta rather '
    'than by CRA',
    'The T2 only'), True),
  (('Taxable income, where the year had any',
    'Computed under the federal Act',
    'Computed again under the Alberta Corporate Tax Act',
    'Neither: a year with income is not a quiet year'), False),
  (('The filing deadline',
    'Six months after the tax year-end',
    'Measured from that same year-end, on Alberta&rsquo;s own terms',
    'The T2 only'), False),
  (('Who receives it',
    'CRA',
    'Alberta Tax and Revenue Administration',
    'The T2 only'), False),
  (('How it is transmitted',
    'By a registered EFILE electronic filer, or by the corporation through '
    'Corporation Internet Filing',
    'On Alberta&rsquo;s own channel, which a federal transmission does not '
    'touch',
    'The T2 only'), False),
  (('Form T183CORP',
    'Signed by an officer for each T2 transmitted',
    'Not used: Alberta has its own arrangements',
    'Yes, for the T2'), False),
  (('The Alberta corporate registry annual return',
    'Not on it',
    'Not on it either',
    'No: a registry filing, made through a registry agent'), False)],
 table_after=[
  'The third column is the page. Every cell in it is something Alberta decides '
  'for itself, and none of it follows from what CRA received or when. A '
  'corporation holding a CRA confirmation number for a quiet year has evidence '
  'about one of its two returns.',
  'The last row is a third thing again and is neither tax return. The Alberta '
  'corporate registry keeps the corporation in existence and its directors '
  'current, it is filed through a registry agent, and it is as capable of '
  'ending a corporation as any tax filing is.'],
 table_info=(
  'The second column is what this site files, at our '
  '<a href="' + SITE + '/pricing/nil-t2-filing-cost/">published fee</a> for '
  'each quiet tax year, and the Alberta service pages start at '
  '<a href="' + SITE + '/nil-t2-filing-alberta/">nil T2 filing in Alberta</a>. '
  'The AT1 in the third column is a separate provincial return and is not '
  'included in that fee.'),
 q_h2='Five Things an Alberta Corporation Should Settle',
 q_intro=('The first two decide whether there is a second return at all, and '
          'both are Alberta questions rather than CRA ones:'),
 questions=[
  'Does the corporation have a permanent establishment in Alberta? That is '
  'where the Alberta return question starts, and it does not follow the '
  'certificate of incorporation: a corporation incorporated elsewhere can have '
  'one, and an Alberta-incorporated corporation can lack one.',
  'Has an AT1 been filed for the years the federal returns cover? The two '
  'filing histories sit with different authorities, so being current with one '
  'establishes nothing about the other.',
  'Is the corporation current with the Alberta corporate registry? Those '
  'annual returns keep it in existence, they go through a registry agent, and '
  'neither tax authority passes them along.',
  'Which year-end is Alberta working from? It measures from the same tax '
  'year-end the federal return uses, so a changed year-end moves both returns '
  'rather than one.',
  'Was the year genuinely quiet? If anything came in, neither return is a nil '
  'return and both are different work from what is priced here.'],
 warn=('The Alberta AT1 is a separate provincial corporate income tax return. '
       'It is not included in the fee on this site, filing the federal T2 does '
       'not file it, and a CRA confirmation number is not evidence about it.'),
 warn2=None,
 q_after=(
  'The <a href="' + SITE + '/tools/permanent-establishment-checker/">permanent '
  'establishment checker</a> takes the first question, the '
  '<a href="' + SITE + '/guides/provincial-and-federal-annual-returns/">guide '
  'to provincial and federal annual returns</a> takes the registry row, and '
  'the <a href="' + SITE + '/alberta/">Alberta corporations page</a> collects '
  'the province&rsquo;s service pages in one place.'),
 q_info=(
  'The federal T2 in the second column is prepared and transmitted here by '
  'Gondaliya CPA Professional Corporation, a registered EFILE electronic '
  'filer. The AT1 and the Alberta registry filings are not made from this site '
  'and are not inside the fee; the same firm is reachable at gondaliyacpa.ca '
  'for the work the fee does not cover.'),
 dark_h2='The Federal Return in the Second Column',
 dark_sub=PRICE + ', for each quiet tax year. The federal return only.',
 cards=[
  ('One of the two returns',
   'The fee buys the federal T2 for a quiet tax year. The Alberta AT1 is a '
   'separate provincial return and is not included in it, on any year.'),
  ('A confirmation covers what it covers',
   'A CRA confirmation number is evidence that the federal return for that '
   'year was accepted. It is not evidence about Alberta, and Alberta does not '
   'see it.'),
  ('Where the year was not quiet',
   'Income, a dividend, rent or a disposition make it a different return, '
   'handled at gondaliyacpa.ca at ' + OVERFLOW + '.')],
 faq=[
  ('Does Alberta have its own corporate tax return?',
   'Yes. Alberta assesses corporate income tax itself and the return is the '
   'AT1, filed with Alberta Tax and Revenue Administration rather than with '
   'CRA. Alberta and Quebec are the two provinces that work this way.'),
  ('Does the nil T2 here include the AT1?',
   'No. The fee covers the federal T2 for a quiet tax year. The AT1 is a '
   'separate provincial return and is outside it.'),
  ('Does filing the T2 file the AT1?',
   'No. Two returns, two authorities, two channels. The confirmation from one '
   'is not evidence about the other, and neither authority forwards anything '
   'to the other on the corporation&rsquo;s behalf.'),
  ('Does a quiet year still need an AT1?',
   'That is Alberta&rsquo;s test rather than an inference from the federal '
   'return, and it turns on matters such as permanent establishment. The '
   'provincial return requirement checker on this site is where to start '
   'rather than finish.'),
  ('When is the AT1 due?',
   'Alberta measures from the same tax year-end the federal return uses, so '
   'the two run in parallel rather than one after the other.'),
  ('Is Form T183CORP used for the AT1?',
   'No. That form permits a registered EFILE electronic filer to transmit a '
   'T2. Alberta has its own arrangements for its own return.'),
  ('What about the Alberta registry annual return?',
   'Different again, and not a tax filing at all. It keeps the corporation in '
   'existence and its directors current, and it is filed through a registry '
   'agent.'),
  ('I am behind on both.',
   'Each federal year is its own return at one price here, prepared oldest '
   'first. The Alberta side is separate work outside the fee, so it is worth '
   'establishing what Alberta is owed before the federal run starts.')],
)]

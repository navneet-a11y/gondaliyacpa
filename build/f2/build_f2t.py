# -*- coding: utf-8 -*-
"""Family 2 batch 20: five more Appendix A tools.

Navneet, 2026-12-07: "now work on next calculators 5 of them". Same three
tests batches 16 to 19 used: the term is one people search, no live tool
answers it, and the answer routes back to a nil T2.

  122  /tools/cra-letter-response-deadline-calculator/   Appendix A 3018
  123  /tools/schedule-33-taxable-capital-checker/       Appendix A 2896
  124  /tools/paid-up-capital-calculator/                Appendix A 2980
  125  /tools/ontario-corporate-key-checker/             Appendix A 2942
  126  /tools/t1134-filing-requirement-checker/          Appendix A 2812

One per tools-hub group, as batch 18 established: deadlines, the schedules,
shareholders, the registry, and non-resident exposure. The penalties group is
deliberately skipped: it holds nine tools already and batch 17's mistake was
putting two of them in one batch.

WHAT EACH ONE ADDS THAT A LIVE TOOL DOES NOT
--------------------------------------------
Checked by grepping all 121 built pages rather than from memory. Five terms
came back with zero hits: "company key", "T1134", "foreign affiliate",
"paid-up capital" and "Schedule 33".

- 122: live /tools/cra-demand-to-file-deadline-calculator/ takes a demand and
  the days it names. It is one of four letters, and the other three run on
  different clocks from different provisions: an assessment gives ninety days
  to object under subsection 165(1), a request for information names its own
  date, and a collections letter has no window of its own at all because the
  amount is already assessed. A visitor holding a notice of assessment and
  using the demand calculator gets the wrong answer confidently.
- 123: the site carries checkers for Schedules 1, 3, 7, 8, 9, 11, 23, 24, 50,
  88, 125, 141 and 546. Schedule 33 is the gap. It also has the answer a nil
  filer wants, which is no: taxable capital employed in Canada has to pass ten
  million dollars before the schedule is filed, and a dormant corporation
  holding its share capital is three or four orders of magnitude away.
- 124: live /tools/share-capital-reporting-checker/ is about what the return
  reports, and /tools/stated-capital-account-checker/ is not built. Paid-up
  capital is neither: it is a tax figure for a class of shares, it is not what
  any shareholder paid, and it is the number subsection 84(3) subtracts on a
  redemption. Nothing on the site carries it.
- 125: four live tools cover the Ontario annual return, the Business Registry,
  the missed returns and Schedule 546. None mentions the company key, which is
  the credential the filing cannot be made without and which does not arrive
  instantly. It is the step that turns a remembered deadline into a missed one.
- 126: batch 19 deferred this one only to avoid two foreign-reporting tools in
  a single hub group. T1135 is now live, so the pair is spread across batches
  as intended. T1134 is a different return on a different test: T1135 asks
  what foreign property cost, T1134 asks whether the corporation owns enough
  of a foreign corporation, and a holding corporation can easily owe one and
  not the other.

WHAT IS NOT HERE
----------------
Nothing resting on a figure that moves. /tools/cra-arrears-interest-calculator/
and /tools/instalment-interest-calculator/ both need the prescribed rate, which
is set quarterly; /tools/shareholder-loan-prescribed-interest-calculator/ needs
it too; /tools/annual-return-late-fee-calculator/ and
/tools/voluntary-dissolution-cost-calculator/ need government fee schedules;
/tools/part-xiii-withholding-calculator/ and /tools/branch-tax-calculator/ need
a treaty rate table. Same reasoning batches 18 and 19 recorded.

/tools/demand-to-file-penalty-calculator/ and
/tools/t2-short-vs-full-return-checker/ are both spent ground: nine penalty
tools and four T2 Short tools are already live.

Group 6, unfiled years and catching up, has nothing left in Appendix A that is
not a second copy of /tools/unfiled-years-cost-calculator/: back-year,
multi-year, ten-year and years-behind cost calculators are four names for one
tool. Recorded so the next batch does not re-derive it.

THE FEE WORDING
---------------
All five are national tools, so none names HST. Same 2026-11-12 decision
build_f2o.py through build_f2s.py record.

ONE CONVENTION WORTH REPEATING
------------------------------
No module writes a bare "less than" sign. Every comparison puts the larger
operand on the left, as batches 5 onward do, because a "<" followed by a
letter inside a script is what WordPress entity-encodes and what killed three
live calculators on 2026-11-20.
"""
import io, json, os, sys
import re as _re

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from build_f2 import render, meta, yn, a, SITE, TOOL_DISCLAIMER
from build_f2b import tool, num, date, T, G, COST
from build_f2c import MONEY_JS
from build_f2f import RBASE
from build_f2p import script_entity_risk

PRICE = '$300.00 plus applicable sales tax per tax year'
TODAY, ISO = 'December 7, 2026', '2026-12-07'

# Live tools these five link to; every one asserted to exist by the contract.
P_DEMAND  = T + 'cra-demand-to-file-deadline-calculator/'
P_ARB     = T + 'arbitrary-assessment-response-checker/'
P_RELIEF  = T + 'taxpayer-relief-eligibility-checker/'
P_SHIFT   = T + 'due-date-weekend-holiday-shift-calculator/'
P_OUTST   = T + 'outstanding-returns-count-checker/'
P_NILDUE  = T + 'nil-t2-deadline-calculator/'
P_REQSCH  = T + 'required-schedules-checker/'
P_GIFIREQ = T + 'gifi-schedule-requirement-checker/'
P_SHARECAP= T + 'share-capital-reporting-checker/'
P_SCH9    = T + 'schedule-9-related-corporations-checker/'
P_SCH23   = T + 'schedule-23-association-agreement-checker/'
P_NILGIFI = T + 'nil-gifi-balance-sheet-checker/'
P_SHREG   = T + 'shareholder-register-completeness-checker/'
P_SCH3    = T + 'schedule-3-dividends-paid-checker/'
P_SHBAL   = T + 'shareholder-loan-balance-checker/'
P_SCH11   = T + 'schedule-11-shareholder-transactions-checker/'
P_SCH50   = T + 'schedule-50-shareholder-threshold-checker/'
P_OBR     = T + 'ontario-business-registry-filing-checker/'
P_ONAR    = T + 'ontario-annual-return-due-date-calculator/'
P_ONMISS  = T + 'ontario-missed-annual-returns-calculator/'
P_SCH546  = T + 'schedule-546-ontario-annual-return-checker/'
P_NOTICE  = T + 'notice-of-change-requirement-checker/'
P_INVOL   = T + 'involuntary-dissolution-risk-checker/'
P_T1135   = T + 't1135-foreign-property-checker/'
P_NRFILE  = T + 'non-resident-corporation-filing-checker/'
P_PE      = T + 'permanent-establishment-checker/'
P_COB     = T + 'carrying-on-business-in-canada-checker/'
P_COMPLY  = T + 'failure-to-comply-penalty-calculator/'

# Section 6(g) guides.
G_DEMAND  = G + 'cra-demand-to-file-response/'
G_AR      = G + 'provincial-and-federal-annual-returns/'
G_NR      = G + 'non-resident-owned-corporation-nil-filing/'
G_SHARE   = G + 'schedule-50-and-shareholder-reporting/'
G_SCHED   = G + 't2-schedules-on-a-nil-return/'


def _tbl(head, rows):
    return ('<table class="ei-tbl"><thead><tr>'
            + ''.join('<th scope="col">%s</th>' % h for h in head)
            + '</tr></thead><tbody>\n'
            + '\n'.join('<tr>' + ''.join('<td>%s</td>' % c for c in r)
                        + '</tr>' for r in rows)
            + '\n</tbody></table>')


def pickn(i, label, opts):
    """One radiogroup with more than two options.

    build_f2.yn() covers two, and every batch so far needed only two. Tool
    122 turns on which of four letters arrived, and four yes-or-no questions
    would let a visitor answer yes to two of them. The markup is yn()'s, which
    is what gate_batch.py reads for its input-control check and what wire()
    reads to bind the listeners."""
    return ('<div class="ei-f"><label id="l%s">%s</label>'
            '<span class="ei-yn" role="radiogroup" aria-labelledby="l%s">'
            % (i, label, i)
            + ''.join('<label><input type="radio" name="%s" value="%s">'
                      '<span>%s</span></label>' % (i, v, txt)
                      for v, txt in opts)
            + '</span></div>')


CLOSE = {
 'cra-letter-response-deadline-calculator':
   'The clock a letter starts depends on which letter it is, and three of the '
   'four run from a date printed on the page rather than from the day it was '
   'opened.',
 'schedule-33-taxable-capital-checker':
   'A dormant corporation holds its share capital and very little else, which '
   'makes this one of the few schedules a quiet year can be confident it does '
   'not file.',
 'paid-up-capital-calculator':
   'Paid-up capital is a figure about the class rather than about any '
   'shareholder, which is why buying shares from somebody else leaves it '
   'exactly where it was.',
 'ontario-corporate-key-checker':
   'The key is the step nobody plans for, because it is not a filing and not '
   'a fee: it is a credential that has to arrive before the filing can be '
   'made at all.',
 't1134-filing-requirement-checker':
   'T1134 asks what share of a foreign corporation is owned and T1135 asks '
   'what foreign property cost, so a corporation can owe one of them and not '
   'the other.',
}


# ===================== 122. CRA letter response deadline =====================
T122_JS = RBASE + MONEY_JS + r"""
var OBJDAYS=90;
var out=document.getElementById('out');
function kindTable(mark){
  var ROWS=[
   ['d','A demand to file','Subsection 150(2)','The date the letter names',
    'Filing every tax year the letter names'],
   ['a','A notice of assessment or reassessment','Subsection 165(1)',
    'Ninety days from the date of the notice',
    'An objection, or the real return where the year was never filed'],
   ['r','A request for information','Section 231.1',
    'The date the letter names','Sending what was asked for'],
   ['c','A collections letter','Section 225.1','No window of its own',
    'The real return, filed, then the reassessment']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">What arrived</th><th scope="col">Provision</th>'
   +'<th scope="col">The clock it runs</th>'
   +'<th scope="col">What closes it</th>'
   +'<th scope="col">Yours</th></tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]+'</td><td>'+ROWS[i][3]
     +'</td><td>'+ROWS[i][4]+'</td><td>'
     +(ROWS[i][0]===mark?'Yes':'')+'</td></tr>';
  }
  return h+'</tbody></table>';
}
function show(){
  var ld=parse('ltrdate'),kind=pick('kind'),
      rawD=document.getElementById('days').value.trim(),wait=0;
  if(ld===null){wait++;}
  if(kind===null){wait++;}
  if(rawD===''){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the three answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  if(ld===undefined){
    out.innerHTML='<p>Enter the date printed on the letter as a date.</p>';
    return;
  }
  var days=parseInt(rawD,10);
  if(isNaN(days)||0 > days){
    out.innerHTML='<p>Enter the days the letter allows as a figure that is '
     +'not negative, and enter 0 where it names none.</p>';return;
  }
  var h,n=today(),dl=null,src='';
  if(kind==='a'){
    dl=nextBusiness(new Date(ld.getTime()+OBJDAYS*86400000));
    src='ninety days from the date of the notice, under subsection 165(1)';
  }else if(kind!=='c'){
    if(days===0){
      out.innerHTML='<p>This letter carries its own date rather than a '
       +'statutory one. Read the days it allows off the letter and enter them '
       +'above; a demand to file commonly allows about thirty.</p>'
       +kindTable(kind)+'<p>'+DISC_JS+'</p>';return;
    }
    dl=nextBusiness(new Date(ld.getTime()+days*86400000));
    src=plural(days,'day')+' from the date on the letter';
  }
  if(dl===null){
    h='<h3>No window of its own</h3>';
    h+='<p>A collections letter does not start a clock. The amount it names '
     +'has already been assessed, and the clock that mattered ran from the '
     +'notice of assessment rather than from this letter. What ends it is the '
     +'real return for the year, filed, and then the reassessment that '
     +'replaces the assessed figure.</p>';
    h+='<p>Collection does not pause because a return is in progress, so the '
     +'practical answer here is to act at once rather than to a date. Where '
     +'the assessed year was quiet, the real return is an ordinary nil return '
     +'and the assessed figure usually falls away with it.</p>';
  }else{
    h='<h3>'+fmt(dl)+'</h3>';
    h+='<p>Counting '+src+', the date to act by is '+fmt(dl)+', a '
     +DAY[dl.getUTCDay()]+'. Where the count landed on a weekend or a public '
     +'holiday it has been moved to the next business day.</p>';
    var left=Math.round((dl.getTime()-n.getTime())/86400000);
    if(left > 0){
      h+='<p>From today that is '+plural(left,'calendar day')+', or '
       +plural(businessBetween(n,dl),'business day')+'.</p>';
    }else if(left===0){
      h+='<p>That date is today.</p>';
    }else{
      h+='<p>That date has passed, '+plural(-left,'day')+' ago. The '
       +'obligation behind it does not expire with the window: what was owed '
       +'is still owed, and filing late is a better position than not filing '
       +'at all.</p>';
    }
  }
  if(kind==='d'){
    h+='<p>A demand to file is an instruction with a date attached, and not '
     +'meeting that date is an offence separate from the unfiled year itself. '
     +'Filing every tax year the letter names, by the date on it, is what '
     +'ends it.</p>';
  }else if(kind==='a'){
    h+='<p>Ninety days is the objection window, and it runs whether or not '
     +'the year was ever filed. Where the assessment was made in the absence '
     +'of a return, the useful step is usually the real return rather than an '
     +'objection: the return displaces the assessed figures, and an objection '
     +'argues about them.</p>';
  }else if(kind==='r'){
    h+='<p>A request for information is answered with what it asks for. It '
     +'is not an assessment and not a demand, so it starts no offence and no '
     +'objection window, but ignoring it is what produces the letters that '
     +'do.</p>';
  }else{
    h+='<p>The order matters at this stage. The return goes in first, '
     +'because the reassessment is what reduces the balance, and asking for '
     +'the reassessment before the return exists leaves nothing to reassess '
     +'against.</p>';
  }
  h+=kindTable(kind);
  h+='<p>Where the letter names tax years that were quiet, each one is an '
   +'ordinary nil return at '+PRICE_JS+' and each unfiled year is its own '
   +'return at that fee. '+NOTNILJS+'</p>';
  h+='<p>'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T122 = dict(
 slug='cra-letter-response-deadline-calculator',
 title='CRA Letter Response Deadline Calculator | Four Clocks',
 h1_pre='CRA Letter Response ', h1_span='Deadline Calculator',
 h1='CRA Letter Response Deadline Calculator',
 eyebrow='Deadlines',
 keyword='cra letter response deadline',
 seo_title='CRA Letter Response Deadline Calculator',
 seo_desc=('Four kinds of CRA letter run on four different clocks. Enter the '
           'date on yours and the days it allows to get the date to act by.'),
 meta=('Which clock a CRA letter started, and the date it runs to, for the '
       'four letters a quiet corporation actually receives.'),
 tags=['Ninety days to object', 'A demand names its own date',
       'Subsection 165(1)', 'Collections has no window'],
 form=tool('The letter',
           [date('ltrdate', 'Date printed on the letter'),
            pickn('kind', 'Which letter arrived?',
                  [('d', 'A demand to file'),
                   ('a', 'A notice of assessment or reassessment'),
                   ('r', 'A request for information'),
                   ('c', 'A collections letter')]),
            num('days', 'Days the letter allows, where it names a number',
                'Enter 0 where it names none', 0, 365, '30')],
           'Enter the date, pick the letter and give the days it allows.'),
 js=None,
 sections=[
  ('which-letter', 'Which Letter Started the Clock',
   '<p>Correspondence from the Canada Revenue Agency about an unfiled '
   'corporate year arrives in four shapes, and they are easy to run together '
   'because each one mentions the others. They do not share a clock. One '
   'names its own date, one runs ninety days from the date on it, one names '
   'its own date for a different reason, and one runs no window at all.</p>\n'
   + _tbl(['What arrived', 'Provision', 'The clock it runs',
           'What closes it'],
          [['A demand to file', 'Subsection 150(2)',
            'The date the letter names',
            'Filing every tax year the letter names'],
           ['A notice of assessment or reassessment', 'Subsection 165(1)',
            'Ninety days from the date of the notice',
            'An objection, or the real return where the year was never filed'],
           ['A request for information', 'Section 231.1',
            'The date the letter names', 'Sending what was asked for'],
           ['A collections letter', 'Section 225.1', 'No window of its own',
            'The real return, filed, then the reassessment']])
   + '\n<p>The row that is most often misread is the second. A notice of '
   'assessment issued for a year nobody filed is not the year being settled: '
   'it is an assessment made in the absence of a return, and the figure on it '
   'stands until the real return displaces it. The ninety days are for '
   'objecting to the figure, which is rarely the useful move when the '
   'alternative is simply filing. The '
   + a(P_ARB, 'arbitrary assessment response checker')
   + ' sorts that case from the others.</p>'),
  ('the-date-that-counts', 'The Date on the Letter, Not the Day It Was Opened',
   '<p>Every one of the four clocks runs from a date printed on the page. '
   'None of them runs from the day the envelope was opened, and none of them '
   'pauses because the registered address on the record is somewhere nobody '
   'collects post. A letter nobody read still runs its clock, which is why a '
   'dormant corporation with a stale address on file is in the worst position '
   'of anybody: it is on the same timetable as everyone else and finds out '
   'about it last.</p>\n'
   '<p>Where the count lands on a Saturday, a Sunday or a public holiday, the '
   'date moves to the next business day. This tool makes that shift and names '
   'the weekday it lands on; the '
   + a(P_SHIFT, 'weekend and holiday shift calculator')
   + ' does the same arithmetic on any other date.</p>\n'
   '<p>The days field exists because two of the four letters do not have a '
   'statutory number. A demand to file and a request for information each '
   'name their own date, and the number of days differs between letters; a '
   'demand commonly allows about thirty. The objection window is ninety days '
   'by statute, so for an assessment the field is read and then left out of '
   'the arithmetic.</p>'),
  ('when-it-has-passed', 'When the Window Has Already Closed',
   '<p>A passed date is worth less panic than it attracts. Missing the date '
   'on a demand to file is a separate matter from the unfiled year, and it '
   'does not make the year unfileable; missing the ninety days removes the '
   'right to object to a figure, and filing the real return is a different '
   'route to the same place. In both cases the return is still owed, still '
   'accepted, and still the thing that resolves the file.</p>\n'
   '<p>What a passed window does change is which remedies are left. Relief '
   'from an assessed charge is discretionary and is requested on statutory '
   'grounds rather than claimed; the '
   + a(P_RELIEF, 'taxpayer relief eligibility checker')
   + ' sets out the grounds. Which years are outstanding in the first place '
   'is the '
   + a(P_OUTST, 'outstanding returns count checker')
   + ', and the response window on a demand specifically is the '
   + a(P_DEMAND, 'CRA demand to file deadline calculator')
   + '. The '
   + a(G_DEMAND, 'guide to responding to a CRA demand to file')
   + ' covers the sequence.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal corporate income tax return for one tax year, and '
   'a letter naming four quiet years names four returns at that fee, prepared '
   'oldest first. The next one falling due is the '
   + a(P_NILDUE, 'nil T2 deadline calculator')
   + '.</p>\n'
   '<p>' + CLOSE['cra-letter-response-deadline-calculator'] + '</p>'),
 ],
 faq=[
  ('How long do I have to respond to a CRA letter?',
   'It depends which letter it is. A demand to file and a request for '
   'information each name their own date. A notice of assessment carries '
   'ninety days to object. A collections letter carries no window of its own.'),
  ('How long do I have to object to an assessment?',
   'Ninety days from the date of the notice, under subsection 165(1). The '
   'date on the notice is what the count runs from rather than the day it '
   'arrived.'),
  ('How many days does a demand to file give?',
   'The letter names the date. About thirty days is common, but the letter '
   'governs rather than any general figure, which is why the first step is to '
   'read the date off it.'),
  ('The letter went to an old address. Does the clock still run?',
   'Yes. Correspondence goes to the address on the record and the window runs '
   'from the date on the letter, so an address nobody checks is a timetable '
   'nobody sees.'),
  ('What if the deadline falls on a weekend?',
   'It moves to the next business day. This tool makes that shift and names '
   'the weekday the date lands on.'),
  ('I have a notice of assessment for a year I never filed.',
   'That is an assessment made without a return. Filing the real return '
   'displaces the assessed figures and gets the year reassessed on what was '
   'actually there, which is usually more useful than objecting to the '
   'estimate.'),
  ('What happens if I miss the window?',
   'The obligation behind it does not expire. A missed objection window '
   'removes the right to object to that figure; the return is still owed, '
   'still accepted, and still the thing that resolves the year.'),
  ('Does a collections letter give me time?',
   'Not of its own. The amount it names is already assessed, so the useful '
   'order is the real return first and the reassessment after it, and '
   'collection does not pause while that is in progress.'),
  ('Is a request for information the same as a demand?',
   'No. A request asks for records and starts no offence and no objection '
   'window. A demand to file is an instruction to file, and not meeting its '
   'date is an offence separate from the unfiled year.'),
  ('Does the nil T2 fee cover answering the letter?',
   'The fee covers preparing and transmitting the federal corporate income '
   'tax return for a tax year, which is what most of these letters are '
   'asking for. Correspondence that needs more than the return is outside '
   'it.'),
 ],
 related=[
  (P_DEMAND, 'CRA demand to file deadline calculator'),
  (P_ARB, 'Arbitrary assessment response checker'),
  (P_RELIEF, 'Taxpayer relief eligibility checker'),
  (P_SHIFT, 'Due date weekend and holiday shift calculator'),
  (P_OUTST, 'Outstanding returns count checker'),
  (P_NILDUE, 'Nil T2 deadline calculator'),
 ],
)


# ===================== 123. Schedule 33 taxable capital =====================
T123_JS = RBASE + MONEY_JS + r"""
var LINE=1000000000;
var out=document.getElementById('out');
function bands(mark){
  var ROWS=[['Under $10,000,000.00','Not filed','low'],
            ['$10,000,000.00 or more','Filed with the return','high']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">Taxable capital employed in Canada</th>'
   +'<th scope="col">Schedule 33</th>'
   +'<th scope="col">Your answer</th></tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][0]+'</td><td>'+ROWS[i][1]+'</td><td>'
     +(ROWS[i][2]===mark?'Yes':'')+'</td></tr>';
  }
  return h+'</tbody></table>';
}
function show(){
  var rawC=document.getElementById('capital').value.trim(),
      rawD=document.getElementById('debt').value.trim(),
      rel=pick('related'),wait=0;
  if(rawC===''){wait++;}
  if(rawD===''){wait++;}
  if(rel===null){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the three answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  var cap=parseFloat(rawC),dbt=parseFloat(rawD);
  if(isNaN(cap)||0 > cap||isNaN(dbt)||0 > dbt){
    out.innerHTML='<p>Enter both figures as amounts that are not '
     +'negative.</p>';return;
  }
  var base=Math.round(cap*100)+Math.round(dbt*100),h,band;
  band=(base > LINE-1)?'high':'low';
  if(band==='low'){
    h='<h3>No Schedule 33 at '+money(base)+'</h3>';
    h+='<p>The schedule is filed where taxable capital employed in Canada '
     +'reaches $10,000,000.00. The two figures entered come to '+money(base)
     +', which is the core of the base rather than the whole of it, and the '
     +'line is a long way above it. On these numbers the return does not '
     +'carry Schedule 33.</p>';
    if(base*20 > LINE){
      h+='<p>That said, '+money(base)+' is close enough to the line that the '
       +'items this tool does not ask for start to matter. Contributed '
       +'surplus, reserves, deferred taxes and dividends declared but unpaid '
       +'all go into the base, and the investment allowance comes out of it. '
       +'A corporation anywhere near $10,000,000.00 works the computation '
       +'properly rather than estimating it.</p>';
    }else{
      h+='<p>Nothing the other components could add would bridge a gap of '
       +'this size, which is the useful part of the answer: a corporation '
       +'with a balance sheet this small can stop asking the question.</p>';
    }
  }else{
    h='<h3>Schedule 33 is in play at '+money(base)+'</h3>';
    h+='<p>The two figures come to '+money(base)+', which reaches or passes '
     +'$10,000,000.00. The schedule is filed with the return, and because the '
     +'figure is this size the full computation matters: the base adds '
     +'contributed surplus, reserves, deferred taxes and dividends declared '
     +'but unpaid, and subtracts the investment allowance for shares and debt '
     +'of other corporations.</p>';
    h+='<p>A corporation at this size is also not a nil filer. Taxable '
     +'capital of this order sits on a balance sheet with activity behind it, '
     +'and the return that reports it is not the one priced on this '
     +'site.</p>';
  }
  h+=bands(band);
  if(rel==='y'){
    h+='<p>The corporation is related to others, so the ten million dollar '
     +'test is applied to the group rather than to this corporation alone. '
     +'The figure above is this corporation only. Add the taxable capital of '
     +'every related corporation before comparing it with the line, because a '
     +'group can cross it while no single member does.</p>';
  }else{
    h+='<p>With no related corporations the test is this corporation on its '
     +'own, which is the simple case. The moment a related corporation exists '
     +'the figures are aggregated, so the answer changes when a second '
     +'corporation is incorporated rather than when this one grows.</p>';
  }
  h+='<p>Nil T2 filing itself is '+PRICE_JS+' and each unfiled year is its '
   +'own return at that fee. '+NOTNILJS+'</p>';
  h+='<p>'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T123 = dict(
 slug='schedule-33-taxable-capital-checker',
 title='Schedule 33 Taxable Capital Checker | Ten Million',
 h1_pre='Schedule 33 ', h1_span='Taxable Capital Checker',
 h1='Schedule 33 Taxable Capital Checker',
 eyebrow='Schedules',
 keyword='schedule 33 taxable capital',
 seo_title='Schedule 33 Taxable Capital Checker',
 seo_desc=('Schedule 33 is filed where taxable capital employed in Canada '
           'passes ten million dollars. Enter the balance sheet figures to '
           'see whether yours reaches it.'),
 meta=('Whether a corporation reaches the ten million dollar line that puts '
       'Schedule 33 on the return, and what goes into the figure.'),
 tags=['Ten million dollars', 'The related group aggregates',
       'Large Corporations schedule', 'A quiet year rarely reaches it'],
 form=tool('The balance sheet',
           [num('capital',
                'Share capital, surplus and retained earnings, in dollars',
                'The equity side of the balance sheet', 0, 100000000000, '100'),
            num('debt',
                'Loans, advances and long-term debt owing, in dollars',
                'What the corporation owes to others', 0, 100000000000, '0'),
            yn('related',
               'Is the corporation related to any other corporation?')],
           'Enter the two figures and answer the question above.'),
 js=None,
 sections=[
  ('what-it-asks', 'A Ten Million Dollar Line, and What Sits Under It',
   '<p>Schedule 33 reports taxable capital employed in Canada. It is the '
   'schedule the Income Tax Act attaches to large corporations, and the line '
   'it draws is $10,000,000.00: under that figure the schedule is not filed, '
   'and at or above it the schedule accompanies the return. For most '
   'corporations the answer is therefore no, and for a dormant one it is no '
   'by several orders of magnitude.</p>\n'
   '<p>Taxable capital is not total assets and it is not share capital. It is '
   'a computed figure that adds up most of the ways a corporation has been '
   'funded and then subtracts what it has invested in other corporations.</p>\n'
   + _tbl(['Component', 'In or out of the base'],
          [['Capital stock as issued', 'In'],
           ['Retained earnings', 'In'],
           ['Contributed surplus and other surpluses', 'In'],
           ['Reserves not deducted for tax', 'In'],
           ['Loans and advances owing by the corporation', 'In'],
           ['Bonds, debentures and notes it has issued', 'In'],
           ['Dividends declared but not yet paid', 'In'],
           ['Shares and debt of other corporations it holds',
            'Out, through the investment allowance']])
   + '\n<p>This tool asks for two of those, the equity side and the debt '
   'side, because together they are the bulk of the base for a small '
   'corporation and because they are the two figures a balance sheet shows '
   'plainly. It is an estimate deliberately: a corporation close to the line '
   'has to work the computation rather than approximate it.</p>'),
  ('the-related-group', 'The Test Is on the Group, Not the Corporation',
   '<p>The ten million dollars is measured across the related group. One '
   'corporation on its own compares its own figure with the line; a '
   'corporation related to others adds theirs in first. That is why the '
   'answer can change on the day a second corporation is incorporated rather '
   'than on the day this one grows, and why a holding structure reaches the '
   'line sooner than its individual members suggest.</p>\n'
   '<p>Which corporations are related, and which are associated, are two '
   'different tests with two different schedules. The '
   + a(P_SCH9, 'Schedule 9 related corporations checker')
   + ' covers the first and the '
   + a(P_SCH23, 'Schedule 23 association agreement checker')
   + ' the second. Relatedness also carries into the small business '
   'deduction, where taxable capital above ten million dollars begins to '
   'reduce the amount available: that is the same figure doing a second job, '
   'which is a large part of why it is computed at all.</p>'),
  ('on-a-nil-return', 'Why a Quiet Year Can Stop Asking',
   '<p>A dormant corporation typically has share capital issued on '
   'incorporation, a shareholder loan, and retained earnings that have not '
   'moved in years. Totalled, that is a figure in the hundreds or the '
   'thousands. The schedule asks about ten million, so the gap is not close '
   'and nothing among the components this tool leaves out could close it.</p>\n'
   '<p>That is worth stating plainly because the question arrives in a '
   'different form. A nil filer looking at the list of T2 schedules wants to '
   'know which of them the return carries, and the honest answer for most of '
   'the list is a short one. Which schedules a quiet year actually needs is '
   'the '
   + a(P_REQSCH, 'required schedules checker')
   + ', the GIFI side of it is the '
   + a(P_GIFIREQ, 'GIFI schedule requirement checker')
   + ', and what the balance sheet has to show when nothing happened is the '
   + a(P_NILGIFI, 'nil GIFI balance sheet checker')
   + '. The '
   + a(G_SCHED, 'guide to the T2 schedules on a nil return')
   + ' sets out the whole set.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' includes the schedules the return requires, and a schedule it does not '
   'require is not a line on the invoice either. Share capital as reported is '
   'the '
   + a(P_SHARECAP, 'share capital reporting checker')
   + '.</p>\n'
   '<p>' + CLOSE['schedule-33-taxable-capital-checker'] + '</p>'),
 ],
 faq=[
  ('When is Schedule 33 required?',
   'Where taxable capital employed in Canada reaches $10,000,000.00. Under '
   'that figure the schedule is not filed with the return.'),
  ('Is taxable capital the same as total assets?',
   'No. It adds capital stock, retained earnings, surpluses, reserves, loans '
   'and advances owing and dividends declared but unpaid, and subtracts an '
   'investment allowance for shares and debt of other corporations.'),
  ('Does a dormant corporation file Schedule 33?',
   'Almost never. A quiet corporation holding its share capital and a '
   'shareholder loan is several orders of magnitude below $10,000,000.00.'),
  ('Is the test applied to one corporation or to a group?',
   'To the related group. A corporation related to others adds their taxable '
   'capital before comparing the total with the line, so a group can cross it '
   'while no single member does.'),
  ('What is the investment allowance?',
   'The subtraction for shares and debt of other corporations the corporation '
   'holds. It stops the same capital being counted twice across a group.'),
  ('Does taxable capital affect anything else?',
   'Yes. Taxable capital above ten million dollars begins to reduce the small '
   'business deduction available, which is the same computed figure doing a '
   'second job.'),
  ('My figure is close to ten million. Is the estimate enough?',
   'No. Near the line the components this tool does not ask for decide the '
   'answer, so the computation is worked properly rather than approximated.'),
  ('Is Schedule 33 the same as the large corporations tax?',
   'The schedule reports the figure that definition rests on. The federal tax '
   'on large corporations itself no longer applies, and the schedule outlived '
   'it because the figure is still used elsewhere.'),
  ('Does the nil T2 fee include the schedules?',
   'It includes the schedules the return requires for that tax year. A '
   'schedule the return does not require is not charged for either.'),
  ('Which schedules does a nil return actually carry?',
   'The GIFI balance sheet and income statement, the shareholder schedule, '
   'and on a first return the one reporting the corporation at the start. The '
   'required schedules checker runs the full list.'),
 ],
 related=[
  (P_REQSCH, 'Required schedules checker'),
  (P_GIFIREQ, 'GIFI schedule requirement checker'),
  (P_NILGIFI, 'Nil GIFI balance sheet checker'),
  (P_SHARECAP, 'Share capital reporting checker'),
  (P_SCH9, 'Schedule 9 related corporations checker'),
  (P_SCH23, 'Schedule 23 association agreement checker'),
 ],
)


# ========================= 124. Paid-up capital =============================
T124_JS = RBASE + MONEY_JS + r"""
var out=document.getElementById('out');
function pucTable(puc,per,shares){
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">Figure</th><th scope="col">Amount</th>'
   +'<th scope="col">What it is</th></tr></thead><tbody>';
  h+='<tr><td>Paid-up capital of the class</td><td>'+money(puc)
   +'</td><td>What the corporation received for the class, less capital '
   +'already returned</td></tr>';
  h+='<tr><td>Paid-up capital for each share</td><td>'+money(per)
   +'</td><td>The class figure spread across the '+shares
   +' shares outstanding</td></tr>';
  h+='</tbody></table>';
  return h;
}
function show(){
  var rawI=document.getElementById('issued').value.trim(),
      rawS=document.getElementById('shares').value.trim(),
      rawR=document.getElementById('returned').value.trim(),
      rawX=document.getElementById('redeem').value.trim(),wait=0;
  if(rawI===''){wait++;}
  if(rawS===''){wait++;}
  if(rawR===''){wait++;}
  if(rawX===''){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the four figures '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  var iss=parseFloat(rawI),sh=parseInt(rawS,10),
      ret=parseFloat(rawR),red=parseFloat(rawX);
  if(isNaN(iss)||0 > iss||isNaN(ret)||0 > ret||isNaN(red)||0 > red){
    out.innerHTML='<p>Enter the three amounts as figures that are not '
     +'negative.</p>';return;
  }
  if(isNaN(sh)||1 > sh){
    out.innerHTML='<p>Enter the number of shares of the class as a whole '
     +'number of one or more.</p>';return;
  }
  var issC=Math.round(iss*100),retC=Math.round(ret*100),
      redC=Math.round(red*100),h;
  if(retC > issC){
    out.innerHTML='<p>More capital has been returned than the corporation '
     +'received for the class. Paid-up capital cannot go below zero, so one '
     +'of the two figures needs checking before the rest of this means '
     +'anything.</p>';return;
  }
  var puc=issC-retC,per=Math.round(puc/sh);
  h='<h3>'+money(puc)+' for the class, '+money(per)+' a share</h3>';
  h+='<p>The corporation received '+money(issC)+' for the shares of this '
   +'class'+(retC > 0?' and has returned '+money(retC)+' of it as capital'
   :'')+', so the paid-up capital of the class is '+money(puc)+'. Spread '
   +'across the '+sh+' shares outstanding that is '+money(per)
   +' a share.</p>';
  h+='<p>That figure belongs to the class rather than to any shareholder. It '
   +'does not move when shares change hands, it is not what a buyer paid for '
   +'them, and it is not the adjusted cost base the seller works from. A '
   +'share bought privately for a great deal more than '+money(per)
   +' still carries '+money(per)+' of paid-up capital.</p>';
  h+=pucTable(puc,per,sh);
  if(redC > 0){
    if(redC > puc){
      var div=redC-puc;
      h+='<h3>A deemed dividend of '+money(div)+' on the redemption</h3>';
      h+='<p>Paying '+money(redC)+' to redeem the whole class against '
       +money(puc)+' of paid-up capital produces a deemed dividend of '
       +money(div)+' under subsection 84(3). The paid-up capital comes back '
       +'free of that treatment and the excess over it is the dividend. The '
       +'shareholder also has a disposition, and the deemed dividend is taken '
       +'out of the proceeds before the capital gain is worked out, so the '
       +'two do not tax the same amount twice.</p>';
    }else if(redC===puc){
      h+='<h3>No deemed dividend on the redemption</h3>';
      h+='<p>Paying '+money(redC)+' against '+money(puc)+' of paid-up '
       +'capital returns exactly what was put in, so subsection 84(3) '
       +'produces nothing. This is the clean case and it is the reason the '
       +'figure is worth knowing before a redemption rather than after '
       +'it.</p>';
    }else{
      h+='<h3>Redeeming below paid-up capital</h3>';
      h+='<p>Paying '+money(redC)+' against '+money(puc)+' of paid-up '
       +'capital pays out less than was put in, so subsection 84(3) produces '
       +'no dividend. The shortfall falls on the shareholder side instead, as '
       +'a loss on the disposition rather than as anything for the '
       +'corporation to report.</p>';
    }
    h+='<p>A redemption is a transaction, so the year it happens in is not a '
     +'quiet year. The return for it reports the redemption and any dividend '
     +'it produced.</p>';
  }else{
    h+='<p>No redemption is being priced here, which is the usual position '
     +'for a dormant corporation: the paid-up capital simply sits on the '
     +'balance sheet year after year and the nil return reports it unchanged. '
     +'It becomes a live figure the moment capital is returned or shares are '
     +'redeemed.</p>';
  }
  h+='<p>Nil T2 filing itself is '+PRICE_JS+' and each unfiled year is its '
   +'own return at that fee. '+NOTNILJS+'</p>';
  h+='<p>'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T124 = dict(
 slug='paid-up-capital-calculator',
 title='Paid-Up Capital Calculator | Per Class, Not Per Holder',
 h1_pre='Paid-Up ', h1_span='Capital Calculator',
 h1='Paid-Up Capital Calculator',
 eyebrow='Share Capital',
 keyword='paid up capital calculator',
 seo_title='Paid-Up Capital Calculator',
 seo_desc=('Paid-up capital is what the corporation received for a class of '
           'shares, not what a shareholder paid. Enter the class figures and '
           'any redemption amount.'),
 meta=('The paid-up capital of a class of shares, what it is for each share, '
       'and the deemed dividend a redemption above it produces.'),
 tags=['Per class, not per shareholder', 'Subsection 84(3)',
       'Stated capital is corporate law', 'A return of capital reduces it'],
 form=tool('The class of shares',
           [num('issued',
                'Total the corporation received for the class, in dollars',
                'What was paid in on issuance, not what shares later sold for',
                0, 1000000000, '100'),
            num('shares', 'Shares of the class issued and outstanding',
                'A whole number', 1, 100000000, '100'),
            num('returned',
                'Capital already returned on the class, in dollars',
                'Enter 0 where none has been', 0, 1000000000, '0'),
            num('redeem',
                'Amount to be paid to redeem the whole class, in dollars',
                'Enter 0 where no redemption is in question', 0, 1000000000,
                '0')],
           'Enter the four figures above.'),
 js=None,
 sections=[
  ('three-figures', 'Three Figures That Get Confused for Each Other',
   '<p>A share carries three different numbers and they are owned by '
   'different parties for different purposes. Paid-up capital is a tax figure '
   'belonging to the class. Stated capital is a corporate law figure in the '
   'corporation&rsquo;s own records. Adjusted cost base is a tax figure '
   'belonging to the individual shareholder. They can all be the same amount '
   'on the day a corporation is incorporated and they drift apart from '
   'there.</p>\n'
   + _tbl(['Figure', 'Whose it is', 'What moves it'],
          [['Paid-up capital',
            'The class of shares, as a whole',
            'Issuing shares for new money, and returning capital'],
           ['Stated capital',
            'The corporation, in its share capital account',
            'Issuance and a reduction properly made under corporate law'],
           ['Adjusted cost base',
            'The individual shareholder',
            'What that shareholder paid, plus or minus later adjustments']])
   + '\n<p>The practical consequence is the one the table makes plain. A '
   'shareholder who buys shares privately for a hundred thousand dollars has '
   'an adjusted cost base of a hundred thousand dollars and has changed the '
   'paid-up capital of the class by nothing at all. The corporation received '
   'nothing in that transaction, and paid-up capital tracks what the '
   'corporation received.</p>'),
  ('why-it-matters', 'The Figure Subsection 84(3) Subtracts',
   '<p>Paid-up capital spends most of its life as a number nobody looks at. '
   'It matters at the moment capital comes back out. Redeem the shares of a '
   'class for more than its paid-up capital and subsection 84(3) treats the '
   'excess as a dividend, whatever the parties called it. Pay out exactly the '
   'paid-up capital and nothing is deemed: what was put in has come back.</p>\n'
   '<p>That is why the figure is worth establishing before a transaction '
   'rather than after one. A dormant corporation being wound up pays out what '
   'is left to its shareholder, and whether that payment is a return of '
   'capital or a dividend is decided by a number computed years earlier on '
   'incorporation. Dividends paid are reported on Schedule 3, which the '
   + a(P_SCH3, 'Schedule 3 dividends checker')
   + ' covers, and transactions with shareholders on Schedule 11, which the '
   + a(P_SCH11, 'Schedule 11 shareholder transactions checker')
   + ' covers.</p>'),
  ('on-a-quiet-year', 'What a Nil Return Does With It',
   '<p>On a quiet year paid-up capital does nothing except appear. The '
   'balance sheet reports the share capital as issued, the figure has not '
   'moved, and the return reports it unchanged for as many years as the '
   'corporation stays quiet. That is the whole of its role in a nil '
   'return.</p>\n'
   '<p>What ends that is a payment out. A return of capital reduces the '
   'figure and is a transaction; a redemption can produce a deemed dividend '
   'and is a transaction; either one makes the year something other than nil. '
   'A corporation that paid or received a dividend is not nil, and that year '
   'goes to Gondaliya CPA Professional Corporation at gondaliyacpa.ca rather '
   'than being filed at the fee on this site.</p>\n'
   '<p>What the return reports about the class is the '
   + a(P_SHARECAP, 'share capital reporting checker')
   + ', who the holders are is the '
   + a(P_SCH50, 'Schedule 50 shareholder threshold checker')
   + ', and whether the register behind it is complete is the '
   + a(P_SHREG, 'shareholder register completeness checker')
   + '. The '
   + a(G_SHARE, 'guide to Schedule 50 and shareholder reporting')
   + ' sets out what the schedules want. '
   + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal return for one quiet tax year.</p>\n'
   '<p>' + CLOSE['paid-up-capital-calculator'] + '</p>'),
 ],
 faq=[
  ('What is paid-up capital?',
   'The amount the corporation received for the shares of a class, less any '
   'capital it has since returned on that class. It is a tax figure and it '
   'belongs to the class rather than to any shareholder.'),
  ('Is paid-up capital what I paid for my shares?',
   'Only if you bought them from the corporation on issuance. Shares bought '
   'from another shareholder leave the paid-up capital of the class exactly '
   'where it was, because the corporation received nothing.'),
  ('Is it the same as stated capital?',
   'Not necessarily. Stated capital is a corporate law figure in the '
   'corporation&rsquo;s share capital account and paid-up capital is a tax '
   'figure. They often start equal and can diverge.'),
  ('How is paid-up capital per share worked out?',
   'The paid-up capital of the class divided by the number of shares of that '
   'class outstanding. It is averaged across the class rather than tracked '
   'share by share.'),
  ('What happens if shares are redeemed for more than paid-up capital?',
   'Subsection 84(3) treats the excess as a dividend. The paid-up capital '
   'itself comes back without that treatment and only the amount above it is '
   'deemed to be a dividend.'),
  ('Does a return of capital reduce it?',
   'Yes. Capital properly returned on a class reduces that class&rsquo;s '
   'paid-up capital by the amount returned, which is why the figure is worth '
   'tracking rather than recomputing from memory.'),
  ('Does issuing more shares change it?',
   'It changes the total where the corporation receives new money for them, '
   'and it changes the per-share figure because the same amount is spread '
   'across more shares.'),
  ('Is a redemption year still a nil year?',
   'No. A redemption is a transaction and often produces a deemed dividend, '
   'so the year it falls in is reported as an active year rather than a quiet '
   'one.'),
  ('Does a nil return report paid-up capital?',
   'The balance sheet reports the share capital as issued, and on a quiet '
   'year that figure is unchanged from the year before. That is the extent '
   'of it.'),
  ('Where does the figure come from if the records are gone?',
   'The articles of incorporation and the share register held at the registry '
   'show what was issued and for what, which is usually enough to rebuild the '
   'class figure.'),
 ],
 related=[
  (P_SHARECAP, 'Share capital reporting checker'),
  (P_SHREG, 'Shareholder register completeness checker'),
  (P_SCH3, 'Schedule 3 dividends paid checker'),
  (P_SCH11, 'Schedule 11 shareholder transactions checker'),
  (P_SCH50, 'Schedule 50 shareholder threshold checker'),
  (P_SHBAL, 'Shareholder loan balance checker'),
 ],
)


# ===================== 125. Ontario company key =============================
T125_JS = RBASE + MONEY_JS + r"""
var out=document.getElementById('out');
function keyTable(mark){
  var ROWS=[
   ['a','Filing directly, key in hand','Nothing to obtain','Ready to file'],
   ['b','Filing directly, no key, record address current',
    'Request the key','It is sent to the address on the record'],
   ['c','Filing directly, no key, record address stale',
    'Fix the address first','The key follows the record, not the filer'],
   ['d','An intermediary is filing','Nothing to obtain for that filing',
    'The key is still worth holding for direct access later']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">Position</th><th scope="col">Next step</th>'
   +'<th scope="col">Why</th><th scope="col">Yours</th>'
   +'</tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]+'</td><td>'+ROWS[i][3]
     +'</td><td>'+(ROWS[i][0]===mark?'Yes':'')+'</td></tr>';
  }
  return h+'</tbody></table>';
}
function show(){
  var dir=pick('direct'),haskey=pick('haskey'),addr=pick('addr'),
      due=parse('due'),wait=0;
  if(dir===null){wait++;}
  if(haskey===null){wait++;}
  if(addr===null){wait++;}
  if(due===null){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the four answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  if(due===undefined){
    out.innerHTML='<p>Enter the date the next Ontario annual return is due '
     +'as a date.</p>';return;
  }
  var n=today(),left=Math.round((due.getTime()-n.getTime())/86400000),
      band,h;
  if(dir==='n'){band='d';}
  else if(haskey==='y'){band='a';}
  else if(addr==='y'){band='b';}
  else{band='c';}
  if(band==='a'){
    h='<h3>Nothing stands between you and the filing</h3>';
    h+='<p>The corporation is filing through the Ontario Business Registry '
     +'itself and somebody still has the company key, which is the only '
     +'credential the registry asks for. The filing can be made now.</p>';
  }else if(band==='b'){
    h='<h3>Request the company key, and allow time for it</h3>';
    h+='<p>The registry will not accept a direct filing without the key, and '
     +'the key is not issued on the spot. It is requested through the '
     +'registry and sent to the contact details the registry holds for the '
     +'corporation, so the gap between asking and filing is measured in days '
     +'rather than minutes.</p>';
  }else if(band==='c'){
    h='<h3>The address on the record comes first</h3>';
    h+='<p>This is the order that catches corporations out. The key is sent '
     +'to the contact details the registry holds, so requesting it while '
     +'those details are stale sends the credential somewhere nobody is '
     +'reading. The registered office address and the official email on the '
     +'record are updated first, and the key is requested after that.</p>';
    h+='<p>Updating those details is itself a registry filing with its own '
     +'window, which is the second half of the trap: the fix is not '
     +'instantaneous either.</p>';
  }else{
    h='<h3>No key is needed for a filing somebody else makes</h3>';
    h+='<p>An intermediary filing on the corporation&rsquo;s behalf does not '
     +'need the corporation&rsquo;s company key. That is the route most '
     +'corporations take without thinking about it, and it is why the key '
     +'only becomes a problem the first time somebody tries to file '
     +'directly.</p>';
    h+='<p>It is still worth obtaining and keeping. Without it the '
     +'corporation cannot see or change its own registry record, which makes '
     +'every future correction somebody else&rsquo;s errand.</p>';
  }
  if(left > 0){
    h+='<p>The return is due '+fmt(due)+', which is '
     +plural(left,'calendar day')+' from today, or '
     +plural(businessBetween(n,due),'business day')+'. '
     +(band==='b'||band==='c'
       ?(left > 29
         ?'That is room enough to obtain the key and still file on time.'
         :'That is tight for a credential that arrives by post or by email '
          +'to the record address, so it is worth starting today.')
       :'Nothing further is needed to make the filing.')+'</p>';
  }else if(left===0){
    h+='<p>The return is due today. '
     +(band==='a'?'The filing can still be made.'
       :'A credential that has not been requested will not arrive today, so '
        +'an intermediary filing is the only route that meets the date.')
     +'</p>';
  }else{
    h+='<p>That date passed '+plural(-left,'day')+' ago, so the return is '
     +'already outstanding. An outstanding Ontario annual return does not '
     +'expire: it is filed late, and the corporation stays on the '
     +'registry&rsquo;s list until it is. Enough of them in a row is what '
     +'puts a corporation on the path to being dissolved by the province.</p>';
  }
  h+=keyTable(band);
  h+='<p>None of this touches the federal corporate income tax return. The '
   +'Ontario annual return is a registry filing and the T2 is a tax return to '
   +'the Canada Revenue Agency, and filing either one leaves the other '
   +'exactly where it was.</p>';
  h+='<p>Nil T2 filing itself is '+PRICE_JS+' and each unfiled year is its '
   +'own return at that fee. '+NOTNILJS+'</p>';
  h+='<p>'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T125 = dict(
 slug='ontario-corporate-key-checker',
 title='Ontario Corporate Key Checker | Before You Can File',
 h1_pre='Ontario ', h1_span='Corporate Key Checker',
 h1='Ontario Corporate Key Checker',
 eyebrow='Ontario Registry',
 keyword='ontario company key',
 seo_desc=('The Ontario Business Registry will not take a direct filing '
           'without a company key, and the key is not instant. Four positions '
           'and the next step in each.'),
 seo_title='Ontario Corporate Key Checker',
 meta=('Whether the corporation needs an Ontario company key, whether it can '
       'get one in time, and the order the two steps go in.'),
 tags=['Needed to file directly', 'It is not instant',
       'It follows the record address', 'An intermediary can file instead'],
 form=tool('The next Ontario filing',
           [yn('direct',
               'Will the corporation file through the Ontario Business '
               'Registry itself?',
               'Yes, directly', 'No, through an intermediary'),
            yn('haskey',
               'Does anyone at the corporation still have the company key?'),
            yn('addr',
               'Are the registered office address and official email on the '
               'registry record current?'),
            date('due',
                 'Date the next Ontario annual return is due')],
           'Answer the three questions and give the due date.'),
 js=None,
 sections=[
  ('what-the-key-is', 'A Credential, Not a Filing and Not a Fee',
   '<p>The Ontario Business Registry is where an Ontario corporation keeps '
   'its own record: its annual return, its registered office address, its '
   'directors and its officers. To act on that record directly a corporation '
   'needs a company key, which is the credential the registry issues to it '
   'and to nobody else. Without the key the corporation cannot file its own '
   'annual return and cannot see or correct its own profile.</p>\n'
   '<p>The key is not a filing and it is not a fee, which is exactly why it '
   'goes unplanned for. It is a step that has to complete before the step '
   'everybody has diarised.</p>\n'
   + _tbl(['Position', 'Next step', 'Why'],
          [['Filing directly, key in hand', 'Nothing to obtain',
            'Ready to file'],
           ['Filing directly, no key, record address current',
            'Request the key',
            'It is sent to the address on the record'],
           ['Filing directly, no key, record address stale',
            'Fix the address first',
            'The key follows the record, not the filer'],
           ['An intermediary is filing',
            'Nothing to obtain for that filing',
            'The key is still worth holding for direct access later']])
   + '\n<p>The third row is the one worth reading twice. The credential is '
   'sent to the contact details the registry holds, so a corporation whose '
   'registered office address is three moves out of date cannot obtain the '
   'key by asking harder. The address is corrected first, and correcting it '
   'is its own registry filing.</p>'),
  ('the-order-of-the-steps', 'Why the Order Catches Dormant Corporations',
   '<p>A corporation that trades notices a stale registry record because '
   'something arrives at the wrong place and somebody complains. A dormant '
   'one has no such prompt: nothing is sent, nothing bounces, and the record '
   'quietly ages for years. The first time it matters is the first time '
   'somebody tries to file directly, and by then the chain is three steps '
   'long rather than one: correct the address, obtain the key, make the '
   'filing.</p>\n'
   '<p>Each of the three takes its own time and none of them is immediate. '
   'That is the whole of the practical advice on this page: a corporation '
   'with a deadline a fortnight away and no key is better served by an '
   'intermediary filing for this round, and by obtaining the key afterwards '
   'for the next one.</p>\n'
   '<p>Which Ontario filings are owed at all is the '
   + a(P_OBR, 'Ontario Business Registry filing checker')
   + ', when the next annual return falls due is the '
   + a(P_ONAR, 'Ontario annual return due date calculator')
   + ', and how many have been missed is the '
   + a(P_ONMISS, 'Ontario missed annual returns calculator')
   + '. Changes of address and of directors run on their own window, which '
   'the '
   + a(P_NOTICE, 'notice of change requirement checker')
   + ' covers.</p>'),
  ('and-the-t2', 'None of This Is the Corporate Tax Return',
   '<p>The Ontario annual return and the federal T2 are different filings to '
   'different authorities, and the company key belongs to the registry side '
   'alone. No credential from the registry is used to file a tax return, and '
   'no confirmation from the Canada Revenue Agency says anything about the '
   'registry record. A corporation can be perfectly current with one and '
   'years behind with the other, and dormant corporations very often '
   'are.</p>\n'
   '<p>The direction that does damage is the registry one. Missed annual '
   'returns are what get a corporation dissolved by the province, and a '
   'dissolution does not clear the unfiled tax years behind it: those '
   'outlive the corporation. The '
   + a(P_INVOL, 'involuntary dissolution risk checker')
   + ' puts a position on that, and the '
   + a(P_SCH546, 'Schedule 546 checker')
   + ' settles the historical question of whether a return filed with an '
   'older T2 ever reached the province. The '
   + a(G_AR, 'guide to provincial and federal annual returns')
   + ' covers both sides.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal corporate income tax return for one quiet tax '
   'year, and each unfiled year is its own return at that fee. Registry '
   'filings are the corporation&rsquo;s own and are not part of it.</p>\n'
   '<p>' + CLOSE['ontario-corporate-key-checker'] + '</p>'),
 ],
 faq=[
  ('What is an Ontario company key?',
   'The credential the Ontario Business Registry issues to a corporation so '
   'that it can file and amend its own registry record. Without it a '
   'corporation cannot act on its own profile directly.'),
  ('Do I need a company key to file the annual return?',
   'To file it yourself through the registry, yes. An intermediary filing on '
   'the corporation&rsquo;s behalf does not need the corporation&rsquo;s own '
   'key.'),
  ('How long does it take to get one?',
   'It is not issued on the spot. It is requested through the registry and '
   'sent to the contact details the registry holds, so the gap is measured in '
   'days rather than minutes.'),
  ('Where is the key sent?',
   'To the contact details on the registry record. That is why a stale '
   'registered office address or official email has to be corrected before '
   'the key is requested rather than after.'),
  ('We have lost the key. Can it be reissued?',
   'A fresh one is requested the same way, and it goes to the same place: the '
   'details on the record. Losing it is a delay rather than a dead end.'),
  ('Does the key cost anything?',
   'The key itself is a credential rather than a filing, so the thing to plan '
   'for is the time it takes rather than a fee. Registry filings have their '
   'own charges set by the province.'),
  ('Can our accountant file without the key?',
   'An intermediary can file for the corporation without the '
   'corporation&rsquo;s key. That is the route most corporations use, and it '
   'is why the key is often first missed years into a corporation&rsquo;s '
   'life.'),
  ('Does the company key have anything to do with CRA?',
   'No. It is a registry credential. Nothing about the federal corporate tax '
   'return uses it, and no CRA confirmation says anything about the registry '
   'record.'),
  ('What happens if the annual returns stay unfiled?',
   'The province can dissolve the corporation for it. That does not clear any '
   'unfiled tax years, which outlive the dissolution and are still owed '
   'afterwards.'),
  ('Does the nil T2 fee cover the Ontario annual return?',
   'No. The fee covers preparing and transmitting the federal corporate '
   'income tax return for a tax year. The annual return is a registry filing '
   'and sits outside it.'),
 ],
 related=[
  (P_OBR, 'Ontario Business Registry filing checker'),
  (P_ONAR, 'Ontario annual return due date calculator'),
  (P_ONMISS, 'Ontario missed annual returns calculator'),
  (P_SCH546, 'Schedule 546 Ontario annual return checker'),
  (P_NOTICE, 'Notice of change requirement checker'),
  (P_INVOL, 'Involuntary dissolution risk checker'),
 ],
)


# ===================== 126. T1134 filing requirement ========================
T126_JS = RBASE + MONEY_JS + r"""
var EQ=1,GRP=10,MONTHS=10;
var out=document.getElementById('out');
function faTable(mark){
  var ROWS=[
   ['no1','Under 1 per cent held by the corporation','Not a foreign affiliate',
    'No T1134'],
   ['no2','1 per cent or more, but the related group holds under 10 per cent',
    'Not a foreign affiliate','No T1134'],
   ['fa','1 per cent or more, and the group holds 10 per cent or more',
    'A foreign affiliate','T1134 for the year']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">The holding</th><th scope="col">Status</th>'
   +'<th scope="col">The return</th><th scope="col">Yours</th>'
   +'</tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]+'</td><td>'+ROWS[i][3]
     +'</td><td>'+(ROWS[i][0]===mark?'Yes':'')+'</td></tr>';
  }
  return h+'</tbody></table>';
}
function show(){
  var rawE=document.getElementById('equity').value.trim(),
      rawG=document.getElementById('grp').value.trim(),
      ye=parse('ye'),dq=pick('dormantq'),wait=0;
  if(rawE===''){wait++;}
  if(rawG===''){wait++;}
  if(ye===null){wait++;}
  if(dq===null){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the four answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  if(ye===undefined){
    out.innerHTML='<p>Enter the tax year end as a date.</p>';return;
  }
  var eq=parseFloat(rawE),grp=parseFloat(rawG);
  if(isNaN(eq)||0 > eq||eq > 100||isNaN(grp)||0 > grp||grp > 100){
    out.innerHTML='<p>Enter both percentages as figures between 0 and '
     +'100.</p>';return;
  }
  if(eq > grp){
    out.innerHTML='<p>The group figure includes the corporation&rsquo;s own '
     +'holding, so it cannot be smaller than it. Check the two '
     +'percentages.</p>';return;
  }
  var band,h;
  if(EQ > eq){band='no1';}
  else if(GRP > grp){band='no2';}
  else{band='fa';}
  if(band==='no1'){
    h='<h3>Not a foreign affiliate at '+eq+' per cent</h3>';
    h+='<p>The first condition is an equity percentage of at least one per '
     +'cent held by the corporation itself. At '+eq+' per cent that is not '
     +'met, so the non-resident corporation is not a foreign affiliate and no '
     +'T1134 is filed for it however much the related group holds.</p>';
  }else if(band==='no2'){
    h='<h3>Not a foreign affiliate at '+grp+' per cent across the group</h3>';
    h+='<p>The corporation&rsquo;s own '+eq+' per cent meets the first '
     +'condition, which is one per cent. The second condition is ten per cent '
     +'held by the corporation together with related persons, and at '+grp
     +' per cent across the group that is not met. Both conditions have to '
     +'hold, so there is no foreign affiliate and no T1134.</p>';
  }else{
    var due=nextBusiness(addMonths(ye,MONTHS));
    h='<h3>A T1134 is due '+fmt(due)+'</h3>';
    h+='<p>The corporation holds '+eq+' per cent, which meets the one per '
     +'cent condition, and the related group holds '+grp+' per cent, which '
     +'meets the ten per cent condition. The non-resident corporation is a '
     +'foreign affiliate and the information return is filed for the tax '
     +'year.</p>';
    h+='<p>For a tax year beginning after 2020 the return is due ten months '
     +'after the tax year end. From '+fmt(ye)+' that is '+fmt(due)
     +', moved to the next business day where the count landed on a weekend '
     +'or a public holiday. That is a different date from the corporate '
     +'income tax return, which is six months after the same year end.</p>';
    if(dq==='y'){
      h+='<p>On the figures given the affiliate is dormant or inactive for '
       +'the year, which reduces what has to be completed for it rather than '
       +'removing the return. The summary is still filed; the detail the '
       +'form asks for about a dormant affiliate is shorter.</p>';
    }else{
      h+='<p>The affiliate was not dormant or inactive, so the full detail '
       +'the form asks for about it is completed. Where the corporation '
       +'controls the affiliate rather than merely holding a stake in it, the '
       +'form asks for more again.</p>';
    }
    h+='<p>The charge for not filing it is the flat and daily one rather '
     +'than a percentage of tax: $25.00 a day, a minimum of $100.00 and a '
     +'maximum of $2,500.00 for a return that is simply late. That is the '
     +'reason this reaches a corporation whose tax for the year came to '
     +'$0.00.</p>';
  }
  h+=faTable(band);
  if(band!=='fa'&&dq==='y'){
    h+='<p>The dormant or inactive question does not arise, because the '
     +'reduced reporting it unlocks applies to a foreign affiliate and there '
     +'is not one here.</p>';
  }
  h+='<p>This is a different test from the one for foreign property. T1135 '
   +'asks what specified foreign property cost, and a corporation can hold '
   +'foreign property worth reporting without holding enough of any foreign '
   +'corporation to have an affiliate, or the reverse.</p>';
  h+='<p>Nil T2 filing itself is '+PRICE_JS+' and each unfiled year is its '
   +'own return at that fee. '+NOTNILJS+'</p>';
  h+='<p>'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T126 = dict(
 slug='t1134-filing-requirement-checker',
 title='T1134 Filing Requirement Checker | One and Ten Per Cent',
 h1_pre='T1134 Filing ', h1_span='Requirement Checker',
 h1='T1134 Filing Requirement Checker',
 eyebrow='Non-Resident',
 keyword='t1134 filing requirement',
 seo_title='T1134 Filing Requirement Checker',
 seo_desc=('A foreign affiliate needs one per cent held by the corporation '
           'and ten across the related group. Enter the percentages and the '
           'year end for the due date.'),
 meta=('Whether a non-resident corporation is a foreign affiliate, and when '
       'the T1134 for it falls due.'),
 tags=['One per cent and ten per cent', 'Ten months after year end',
       'Dormant reduces, not removes', 'Not the same test as T1135'],
 form=tool('The holding',
           [num('equity',
                'Equity percentage the corporation itself holds',
                'A percentage between 0 and 100', 0, 100, '10'),
            num('grp',
                'Equity percentage held by the corporation and related '
                'persons together',
                'Includes the corporation&rsquo;s own holding', 0, 100, '10'),
            date('ye', 'Tax year end of the corporation'),
            yn('dormantq',
               'Were the affiliate&rsquo;s gross receipts under $25,000.00 '
               'and its fair market value under $1,000,000.00 for the year?')],
           'Enter the two percentages, the year end and the answer above.'),
 js=None,
 sections=[
  ('two-conditions', 'Two Conditions, and Both Have to Hold',
   '<p>A T1134 information return is filed about a foreign affiliate, and '
   'whether a non-resident corporation is one turns on two percentages read '
   'together. The corporation itself has to hold an equity percentage of at '
   'least one per cent. The corporation together with persons related to it '
   'has to hold at least ten per cent. Either condition failing means there '
   'is no foreign affiliate and no return.</p>\n'
   + _tbl(['The holding', 'Status', 'The return'],
          [['Under 1 per cent held by the corporation',
            'Not a foreign affiliate', 'No T1134'],
           ['1 per cent or more, but the related group holds under 10 per cent',
            'Not a foreign affiliate', 'No T1134'],
           ['1 per cent or more, and the group holds 10 per cent or more',
            'A foreign affiliate', 'T1134 for the year']])
   + '\n<p>The second row is the interesting one. A corporation holding two '
   'per cent of a foreign company on its own files nothing; the same two per '
   'cent held alongside a related corporation with nine per cent crosses the '
   'group test and brings the return with it. The obligation can therefore '
   'appear without the corporation&rsquo;s own holding changing at all, which '
   'is the same aggregation logic '
   + a(P_SCH9, 'Schedule 9 related corporations')
   + ' turns on.</p>'),
  ('when-and-what', 'Ten Months, and What Dormant Actually Changes',
   '<p>The return is due ten months after the tax year end for a tax year '
   'beginning after 2020, which is a different date from the corporate income '
   'tax return at six months. Two filings about one year on two clocks is how '
   'a corporation that files its T2 punctually still ends up late on this '
   'one.</p>\n'
   '<p>A dormant or inactive affiliate reduces the work rather than removing '
   'the return. Where gross receipts stayed under $25,000.00 and the fair '
   'market value of the property under $1,000,000.00, the detail the form '
   'asks for about that affiliate is shorter, and the summary is still filed. '
   'That distinction matters to exactly the population this site serves: a '
   'quiet Canadian corporation holding a quiet foreign one still files.</p>\n'
   '<p>The charge for being late is the flat and daily kind: $25.00 a day, a '
   'minimum of $100.00 and a maximum of $2,500.00 for a return that is '
   'simply late. Nothing in that formula multiplies tax, which is why it '
   'reaches a corporation whose tax for the year came to $0.00. The '
   + a(P_COMPLY, 'failure to comply penalty calculator')
   + ' prices the same shape of charge on the domestic side.</p>'),
  ('not-t1135', 'The Form Next to It, Which Asks Something Else',
   '<p>T1134 and T1135 get run together and they test different things. '
   'T1135 asks what specified foreign property cost: it is a threshold on '
   'cost amount, it is crossed by a portfolio of foreign shares held through '
   'a broker, and it does not care who controls anything. T1134 asks how much '
   'of a foreign corporation is owned, and a one per cent stake in a company '
   'can trigger it where ten million dollars of foreign bonds would not.</p>\n'
   '<p>So a corporation can owe one, the other, both or neither. The '
   + a(P_T1135, 'T1135 foreign property checker')
   + ' runs the cost test, and whether the corporation is filing in Canada at '
   'all is the '
   + a(P_NRFILE, 'non-resident corporation filing checker')
   + '. Whether it has a Canadian presence that brings it into the system is '
   'the '
   + a(P_PE, 'permanent establishment checker')
   + ' and the '
   + a(P_COB, 'carrying on business in Canada checker')
   + '. The '
   + a(G_NR, 'guide to non-resident-owned corporation nil filing')
   + ' sets out the surrounding obligations.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal corporate income tax return for one quiet tax '
   'year. An information return about a foreign affiliate is a separate '
   'filing on its own date and sits outside that fee.</p>\n'
   '<p>' + CLOSE['t1134-filing-requirement-checker'] + '</p>'),
 ],
 faq=[
  ('When is a T1134 required?',
   'Where a non-resident corporation is a foreign affiliate: the corporation '
   'holds an equity percentage of at least one per cent, and it together with '
   'related persons holds at least ten per cent.'),
  ('Does a one per cent holding on its own trigger it?',
   'No. One per cent satisfies the first condition only. The related group '
   'has to reach ten per cent as well, and both conditions have to hold.'),
  ('When is the T1134 due?',
   'Ten months after the tax year end for a tax year beginning after 2020. '
   'That is four months later than the corporate income tax return for the '
   'same year.'),
  ('Does a dormant foreign affiliate still need one?',
   'Yes. Being dormant or inactive reduces the detail the form asks for about '
   'that affiliate rather than removing the return.'),
  ('What counts as dormant or inactive?',
   'Gross receipts under $25,000.00 for the year and property with a fair '
   'market value under $1,000,000.00. Both tests apply to the affiliate '
   'rather than to the Canadian corporation.'),
  ('What is the charge for not filing it?',
   '$25.00 a day with a minimum of $100.00 and a maximum of $2,500.00 for a '
   'return that is simply late. The amount does not multiply tax, so it '
   'reaches a corporation that owed nothing.'),
  ('Is T1134 the same as T1135?',
   'No. T1135 is a cost threshold on specified foreign property. T1134 is an '
   'ownership test on a foreign corporation. A corporation can owe one and '
   'not the other.'),
  ('Does a quiet Canadian year remove the obligation?',
   'No. The test is about what is owned rather than what was earned, so a '
   'corporation with a nil year still files for a foreign affiliate it held '
   'through that year.'),
  ('Does the group test include corporations abroad?',
   'It includes persons related to the corporation, wherever they are. The '
   'aggregation is about relatedness rather than about residence.'),
  ('Does the nil T2 fee cover the T1134?',
   'No. The fee covers preparing and transmitting the federal corporate '
   'income tax return for a tax year. Information returns about foreign '
   'affiliates are separate filings outside it.'),
 ],
 related=[
  (P_T1135, 'T1135 foreign property checker'),
  (P_NRFILE, 'Non-resident corporation filing checker'),
  (P_PE, 'Permanent establishment checker'),
  (P_COB, 'Carrying on business in Canada checker'),
  (P_SCH9, 'Schedule 9 related corporations checker'),
  (P_COMPLY, 'Failure to comply penalty calculator'),
 ],
)


TOOLS20 = [T122, T123, T124, T125, T126]
_JS20 = [T122_JS, T123_JS, T124_JS, T125_JS, T126_JS]

STRUCTURE = dict(sections=3, faq=10, related=6, tags=4,
                 body_tables=1, result_tables=1)


def wire(form):
    sel = []
    for tag in _re.findall(r'<input\b[^>]*>', form):
        if 'type="radio"' in tag:
            m = _re.search(r'name="([\w-]+)"', tag)
            if m and 'input[name="%s"]' % m.group(1) not in sel:
                sel.append('input[name="%s"]' % m.group(1))
        else:
            m = _re.search(r'id="([\w-]+)"', tag)
            if m and '#' + m.group(1) not in sel:
                sel.append('#' + m.group(1))
    assert sel, 'a tool form has no input controls'
    return ("\nArray.prototype.forEach.call(\n"
            "  document.querySelectorAll('" + ','.join(sel) + "'),\n"
            "  function(el){el.addEventListener('change',show);"
            "el.addEventListener('input',show);});\nshow();\n")


OVERFLOW_WAS = '$350.00 plus HST per year'
OVERFLOW_NOW = '$350.00 plus applicable sales tax per year'

for _t, _js in zip(TOOLS20, _JS20):
    assert OVERFLOW_WAS in _js, (
        '%s: the overflow price moved; re-check the shadow' % _t['slug'])
    _t['js'] = (_js + wire(_t['form'])).replace(OVERFLOW_WAS, OVERFLOW_NOW)

# ---- the contract ------------------------------------------------------
_LIVE = {f[:-5] for f in os.listdir(HERE) if f.endswith('.html')}
_THIS = {t['slug'] for t in TOOLS20}
_EARLIER = _LIVE - _THIS
assert len(_EARLIER) >= 121, (
    'expected at least the 121 tools of batches 1 to 19, found %d'
    % len(_EARLIER))
PUBLISHED = _THIS <= _LIVE

_PLAN = io.open(os.path.join(HERE, '..', '..', 'docs',
                             'corpnilfilingfor300-seo-website-plan.md'),
                encoding='utf-8').read()
for t in TOOLS20:
    assert '\n/%s/\n' % t['slug'] in _PLAN, (
        '%s is not an Appendix A URL' % t['slug'])

for t in TOOLS20:
    s = t['slug']
    if not PUBLISHED:
        assert s not in _LIVE, '%s already exists; pick another slug' % s
    assert len(t['sections']) == STRUCTURE['sections'], s
    assert len(t['faq']) == STRUCTURE['faq'], s
    assert len(t['related']) == STRUCTURE['related'], s
    assert len(t['tags']) == STRUCTURE['tags'], s
    assert sum('<table class="ei-tbl"' in h for _i, _h2, h in t['sections']) \
        >= STRUCTURE['body_tables'], '%s: no static table in the body' % s
    assert t['js'].count('<table class="ei-tbl"') \
        >= STRUCTURE['result_tables'], '%s: the result draws no table' % s
    assert len(t['seo_title']) <= 60, (s, len(t['seo_title']))
    assert 70 <= len(t['seo_desc']) <= 160, (s, len(t['seo_desc']))

    _vars = _re.findall(r'^var ([A-Za-z_]\w*)=', t['js'], _re.M)
    _dupe = sorted({v for v in _vars if _vars.count(v) > 1})
    assert not _dupe, '%s: %s declared twice, PRELUDE applied twice' % (s, _dupe)

    _body = ''.join(h for _i, _h2, h in t['sections'])
    assert CLOSE[s] in _body, '%s: its closing sentence is missing' % s

    for _form in ('CO-17', 'AT1'):
        if _form in _body:
            assert 'separate' in _body, '%s: %s not called separate' % (s, _form)

    radios, fields = set(), set()
    for tag in _re.findall(r'<input\b[^>]*>', t['form']):
        if 'type="radio"' in tag:
            m = _re.search(r'name="([\w-]+)"', tag)
            if m:
                radios.add(m.group(1))
        else:
            m = _re.search(r'id="([\w-]+)"', tag)
            if m:
                fields.add(m.group(1))
    for nm in radios:
        assert "'%s'" % nm in t['js'], '%s: radio %s is never read' % (s, nm)
    for fid in fields:
        assert "'%s'" % fid in t['js'], '%s: field %s is never read' % (s, fid)
    for nm in set(_re.findall(r"pick\('([\w-]+)'\)", t['js'])):
        assert nm in radios, '%s: js reads radio %s the form lacks' % (s, nm)
    for fid in set(_re.findall(r"parse\('([\w-]+)'\)", t['js'])
                   + _re.findall(r"getElementById\('([\w-]+)'\)", t['js'])):
        if fid != 'out':
            assert fid in fields, '%s: js reads field %s the form lacks' % (s, fid)

    _all = (t['form'] + _body + ''.join(q + aa for q, aa in t['faq'])
            + ''.join(u2 for u2, _x in t['related']) + t['js'])
    for u in _re.findall(r'href="' + SITE + r'/tools/([a-z0-9-]+)/"', _all):
        assert u in _LIVE or u in _THIS, '%s: links to missing tool %s' % (s, u)
    _F9 = {f[:-5] for f in os.listdir(os.path.join(HERE, '..', 'f9'))
           if f.endswith('.html')}
    for u in _re.findall(r'href="' + SITE + r'/guides/([a-z0-9-]+)/"', _all):
        assert u in _F9, '%s: links to missing guide %s' % (s, u)

    assert 'plus HST' not in _all and 'including HST' not in _all, \
        '%s: names HST on a national tool' % s
    assert not _re.search(r'\bT183\b(?!CORP)', _all), '%s: bare T183' % s
    assert 'FAQPage' not in _all and 'aggregateRating' not in _all, s
    assert 'HowTo' not in _all, s
    _low = (_all + t['seo_title'] + t['seo_desc'] + t['meta']).lower()
    for _w in ('cheapest', 'best price', 'fastest', 'guaranteed', 'risk-free',
               'book a call', 'calendly', 'cra approved', 'cra agent',
               'cra authorized', 'cra authorised', 'cra partner'):
        assert _w not in _low, '%s: banned phrase "%s"' % (s, _w)
    assert not _re.search(r'\bauthorized\b',
                          _low.replace('authorized signing officer', '')), \
        '%s: rule 1 stray "authorized"' % s
    _R3_OK = {'no percentage late-filing penalty', 'no percentage penalty',
              'no prior penalty'}
    for _m in _re.finditer(r'\bno (?:[a-z-]+ ){0,3}penalt\w*', _low):
        _p = _re.sub(r'(penalty|penalties)\w*$', r'\1', _m.group(0))
        if not any(_p.startswith(_ok) for _ok in _R3_OK):
            raise AssertionError('%s: rule 3, unqualified %r'
                                 % (s, _m.group(0)))
    for _m in _re.finditer(r'penalty[- ]free|zero penalt', _low):
        raise AssertionError('%s: rule 3, %r' % (s, _m.group(0)))

assert len({t['seo_title'] for t in TOOLS20}) == len(TOOLS20), 'title clash'
assert len({t['seo_desc'] for t in TOOLS20}) == len(TOOLS20), 'desc clash'
assert len({t['keyword'] for t in TOOLS20}) == len(TOOLS20), 'keyword clash'
assert len({t['h1'] for t in TOOLS20}) == len(TOOLS20), 'h1 clash'


if __name__ == '__main__':
    import build_f2
    build_f2.TODAY, build_f2.ISO = TODAY, ISO
    build_f2.PRICE = PRICE
    recs = []
    for t in TOOLS20:
        html, url = render(t)
        assert 'plus HST' not in html, '%s still names HST' % t['slug']
        _risk = script_entity_risk(html)
        assert not _risk, (
            '%s: an & sits inside a tag-like span in a <script>, which '
            'WordPress entity-encodes and which breaks the module live. '
            'Offending: %r' % (t['slug'], _risk))
        io.open(os.path.join(HERE, t['slug'] + '.html'), 'w',
                encoding='utf-8').write(html)
        recs.append(dict(slug=t['slug'], title=t['title'], url=url,
                         content=html,
                         rank_math_title=t['seo_title'],
                         rank_math_description=t['seo_desc'],
                         rank_math_focus_keyword=t['keyword'],
                         **meta(t)))
    json.dump(recs, io.open(os.path.join(HERE, 'f2t-manifest.json'), 'w',
                            encoding='utf-8'), ensure_ascii=False, indent=1)
    for r in recs:
        print('%-52s %6d bytes' % (r['slug'], len(r['content'].encode())))

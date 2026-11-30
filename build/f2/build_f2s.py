# -*- coding: utf-8 -*-
"""Family 2 batch 19: five more Appendix A tools.

Navneet, 2026-11-30: "continue wih next calculaors". Same three tests batches
16, 17 and 18 used: the term is one people search, no live tool answers it,
and the answer routes back to a nil T2.

  117  /tools/gst-hst-nil-filing-penalty-calculator/     Appendix A 2964
  118  /tools/t1135-foreign-property-checker/            Appendix A 2924
  119  /tools/shareholder-benefit-checker/               Appendix A 3002
  120  /tools/notice-of-change-requirement-checker/      Appendix A 2952
  121  /tools/penalty-on-zero-balance-owing-checker/      Appendix A 2798

One per tools-hub group, as batch 18 established: GST/HST, non-resident and
director exposure, shareholders, the registry, and penalties.

WHAT EACH ONE ADDS THAT A LIVE TOOL DOES NOT
--------------------------------------------
Checked against all 116 live slugs by grep, not by memory, because batch 16
found seven Appendix A entries a live tool already answered.

- 117: nothing on the site carries section 280.1 of the Excise Tax Act. Live
  /tools/gst-hst-nil-filing-checker/ answers whether a nil return is owed,
  /tools/gst-hst-nil-return-deadline-calculator/ when, batch 18's
  /tools/gst-hst-filing-frequency-calculator/ which period. None of them says
  what a late one costs, and the answer is the useful one: every term in the
  280.1 formula is a percentage of the amount owing, so on a nil return the
  whole formula comes to $0.00 while section 283 still charges a flat $250.00
  once a demand has been served.
- 118: no live page mentions T1135 at all. A dormant corporation holding
  foreign property over the cost threshold files one for a year in which it
  earned nothing, and the charge for not filing is the flat and daily one
  rather than a percentage, so it reaches a corporation owing $0.00.
- 119 against batch 17's /tools/shareholder-loan-repayment-deadline-calculator/,
  batch 18's /tools/shareholder-loan-income-inclusion-calculator/ and live
  /tools/shareholder-loan-balance-checker/: all three are subsection 15(2),
  which is loans. Subsection 15(1) is benefits, a different rule with a
  different trigger, and the three loan tools send a visitor with a paid
  personal expense to the wrong test.
- 120: live /tools/ontario-annual-return-due-date-calculator/ and
  /tools/federal-annual-return-anniversary-calculator/ carry the annual
  return. The notice filings are a separate obligation on a separate clock
  and no page carries them. It matters here for one reason: a demand to file
  is sent to the registered office address the registry holds.
- 121 against batch 18's /tools/failure-to-comply-penalty-calculator/: 112
  computes one provision. This sweeps all of them, across both the Income Tax
  Act and the Excise Tax Act, and sorts them by what they multiply. That is
  the question a nil filer actually arrives with, and 112 answers one line of
  it.

WHY 121 IS NOT A SECOND COPY OF 112
-----------------------------------
112 was built to price subsection 162(7) for a given number of days. 121
never computes a day count. It takes the areas a quiet corporation might be
late in -- the return of income, slips, GST/HST, foreign reporting, a demand
-- and for each one states what the charge multiplies. The split it draws is
the one that matters: a percentage of tax owing comes to $0.00, a flat or
daily amount does not. 112 is one row of 121's table, and 121 links to it for
the arithmetic rather than repeating it.

WHAT IS NOT HERE
----------------
/tools/annual-return-late-fee-calculator/ was the obvious fifth for the
registry group and was dropped: the late fee is a government charge that
moves and differs by jurisdiction, and this file does not assert a fee
schedule from memory. Same ground as batch 18's two interest calculators.

/tools/small-supplier-threshold-calculator/ is spent. Live
/tools/gst-hst-registration-requirement-checker/ already carries the $30,000
test over four consecutive quarters, which is the whole of that page.

/tools/t1134-filing-requirement-checker/ and
/tools/part-xiii-withholding-calculator/ were both on the shortlist. T1134
would have put two foreign-reporting tools in one hub group, which is the
mistake batch 17 made with penalties. Part XIII was dropped because the 25%
statutory rate is reduced by treaty and a treaty rate table is a per-country
fact this file will not state from memory.

THE FEE WORDING
---------------
All five are national tools, so none names HST. Same 2026-11-12 decision the
build_f2o.py through build_f2r.py record.
"""
import io, json, os, sys
import re as _re

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from build_f2 import render, meta, yn, a, SITE, TOOL_DISCLAIMER
from build_f2b import tool, num, T, G, COST
from build_f2c import MONEY_JS
from build_f2f import RBASE
from build_f2p import script_entity_risk

PRICE = '$300.00 plus applicable sales tax per tax year'
TODAY, ISO = 'November 30, 2026', '2026-11-30'

# Live tools these five link to; every one asserted to exist below.
P_LATE    = T + 't2-late-filing-penalty-calculator/'
P_REPEAT  = T + 'repeated-failure-to-file-penalty-calculator/'
P_GROSS   = T + 'gross-negligence-penalty-checker/'
P_NILPEN  = T + 'nil-return-late-penalty-checker/'
P_NRPEN   = T + 'non-resident-t2-penalty-calculator/'
P_RELIEF  = T + 'taxpayer-relief-eligibility-checker/'
P_VDP     = T + 'voluntary-disclosure-eligibility-checker/'
P_DEMAND  = T + 'cra-demand-to-file-deadline-calculator/'
P_ARB     = T + 'arbitrary-assessment-response-checker/'
P_T4PEN   = T + 't4-late-filing-penalty-calculator/'
P_GSTREG  = T + 'gst-hst-registration-requirement-checker/'
P_GSTNIL  = T + 'gst-hst-nil-filing-checker/'
P_GSTDUE  = T + 'gst-hst-nil-return-deadline-calculator/'
P_GSTCLOSE= T + 'gst-hst-account-closure-checker/'
P_FREQ    = T + 'gst-hst-filing-frequency-calculator/'
P_COMPLY  = T + 'failure-to-comply-penalty-calculator/'
P_SHBAL   = T + 'shareholder-loan-balance-checker/'
P_SHDUE   = T + 'shareholder-loan-repayment-deadline-calculator/'
P_SHINC   = T + 'shareholder-loan-income-inclusion-calculator/'
P_SHDIR   = T + 'due-to-versus-due-from-shareholder-checker/'
P_SCH11   = T + 'schedule-11-shareholder-transactions-checker/'
P_SCH50   = T + 'schedule-50-shareholder-threshold-checker/'
P_COB     = T + 'carrying-on-business-in-canada-checker/'
P_REQSCH  = T + 'required-schedules-checker/'
P_ONAR    = T + 'ontario-annual-return-due-date-calculator/'
P_FEDAR   = T + 'federal-annual-return-anniversary-calculator/'
P_ARVSTAX = T + 'annual-return-vs-tax-return-checker/'
P_EXTRA   = T + 'extra-provincial-registration-checker/'
P_DIRLIAB = T + 'director-liability-exposure-checker/'
P_CLEAR   = T + 'clearance-certificate-requirement-checker/'
P_DORM    = T + 'dormant-corporation-test/'
P_REQD    = T + 't2-filing-requirement-checker/'
P_NILDUE  = T + 'nil-t2-deadline-calculator/'
P_STAND   = T + 'cra-account-standing-checker/'

# This batch's own, for cross-links.
S_GSTPEN  = T + 'gst-hst-nil-filing-penalty-calculator/'
S_T1135   = T + 't1135-foreign-property-checker/'
S_BENEFIT = T + 'shareholder-benefit-checker/'
S_NOTICE  = T + 'notice-of-change-requirement-checker/'
S_ZERO    = T + 'penalty-on-zero-balance-owing-checker/'

# Section 6(g) guides.
G_PEN     = G + 't2-late-filing-penalties/'
G_PAY     = G + 'cra-accounts-on-a-dormant-corporation/'
G_SHARE   = G + 'schedule-50-and-shareholder-reporting/'
G_AR      = G + 'provincial-and-federal-annual-returns/'
G_NR      = G + 'non-resident-owned-corporation-nil-filing/'
G_DEMAND  = G + 'cra-demand-to-file-response/'
G_DORMANT = G + 'dormant-and-inactive-corporations/'


def _tbl(head, rows):
    return ('<table class="ei-tbl"><thead><tr>'
            + ''.join('<th scope="col">%s</th>' % h for h in head)
            + '</tr></thead><tbody>\n'
            + '\n'.join('<tr>' + ''.join('<td>%s</td>' % c for c in r)
                        + '</tr>' for r in rows)
            + '\n</tbody></table>')


CLOSE = {
 'gst-hst-nil-filing-penalty-calculator':
   'Every term in the formula is a percentage of what was owing, so the '
   'figure a nil registrant should be watching is the flat one that arrives '
   'with a demand instead.',
 't1135-foreign-property-checker':
   'The form is triggered by what the property cost rather than by what it '
   'earned, which is why a year with no income in it can still carry one.',
 'shareholder-benefit-checker':
   'A benefit is not a loan and not a dividend, and the three travel under '
   'different rules to different lines of different returns.',
 'notice-of-change-requirement-checker':
   'The registry address is where a demand to file is sent, which is the '
   'practical reason a fifteen-day notice matters to a corporation that '
   'trades nothing.',
 'penalty-on-zero-balance-owing-checker':
   'Sort the charges by what they multiply and the answer stops being one '
   'answer: the percentage ones fall away on a nil year and the flat ones '
   'stay exactly where they were.',
}

# ============================= 117. GST/HST nil filing penalty, ETA 280.1
T117_JS = RBASE + MONEY_JS + r"""
var DEMANDPEN=25000,CMAX=12;
var out=document.getElementById('out');
function comp(cents,months){
  var A=Math.round(cents/100),B=Math.round(A/4),C=months;
  if(C > CMAX){C=CMAX;}
  return {A:A,B:B,C:C,tot:A+B*C};
}
function grid(markAmt,markMon){
  var ROWS=[[0,1],[0,12],[100000,1],[1000000,3],[1000000,12],[1000000,24]];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">Owing when the return was due</th>'
   +'<th scope="col">Complete months late</th>'
   +'<th scope="col">A, 1% of the amount</th>'
   +'<th scope="col">B times C</th>'
   +'<th scope="col">Section 280.1</th>'
   +'<th scope="col">Your answer</th></tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    var r=comp(ROWS[i][0],ROWS[i][1]),mk='';
    if(ROWS[i][0]===markAmt&&ROWS[i][1]===markMon){mk='Yes';}
    h+='<tr><td>'+money(ROWS[i][0])+'</td><td>'+ROWS[i][1]+'</td><td>'
     +money(r.A)+'</td><td>'+money(r.B*r.C)+'</td><td>'+money(r.tot)
     +'</td><td>'+mk+'</td></tr>';
  }
  h+='</tbody></table>';
  return h;
}
function show(){
  var rawA=document.getElementById('owing').value.trim(),
      rawM=document.getElementById('months').value.trim(),
      dem=pick('demand'),wait=0;
  if(rawA===''){wait++;}
  if(rawM===''){wait++;}
  if(dem===null){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the three answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  var dollars=parseFloat(rawA),months=parseInt(rawM,10);
  if(isNaN(dollars)||0 > dollars||isNaN(months)||0 > months){
    out.innerHTML='<p>Enter the amount and the month count as figures that '
     +'are not negative.</p>';return;
  }
  var cents=Math.round(dollars*100),r=comp(cents,months),h;
  var flat=(dem==='y')?DEMANDPEN:0,total=r.tot+flat;
  h='<h3>'+money(total)+' in all</h3>';
  if(cents===0){
    h+='<p>The return was a nil one, so section 280.1 comes to $0.00. The '
     +'formula is A plus B times C, A is one per cent of the amount that was '
     +'owing when the return was due, and B is a quarter of A. With nothing '
     +'owing, A is $0.00 and so is everything built on it, however many '
     +'months the return is late.</p>';
  }else{
    h+='<p>A is '+money(r.A)+', one per cent of the '+money(cents)
     +' that was owing. B is '+money(r.B)+', a quarter of A. C is '+r.C
     +(months > CMAX?' rather than '+months+', because C stops at twelve '
       +'complete months':'')+'. That makes section 280.1 '+money(r.tot)
     +'.</p>';
  }
  if(dem==='y'){
    h+='<p>A demand was served, so section 283 adds a flat '+money(DEMANDPEN)
     +'. That one is not a percentage of anything, which is why it is the '
     +'charge a registrant with nothing owing still has to count.</p>';
  }else{
    h+='<p>No demand has been served, so the flat '+money(DEMANDPEN)
     +' charge under section 283 is not in the figure. It arrives if the '
     +'Agency demands the return and it still is not filed.</p>';
  }
  h+=grid(cents===0?0:(cents===100000||cents===1000000?cents:-1),months);
  h+='<p>Interest on an unpaid amount runs separately at the prescribed '
   +'rate, which is set quarterly and is not computed here. The GST/HST '
   +'return is also its own filing: it is not part of the corporate income '
   +'tax return, and filing one does nothing for the other.</p>';
  h+='<p>Nil T2 filing itself is '+PRICE_JS+' and each unfiled year is its '
   +'own return at that fee. '+NOTNILJS+'</p>';
  h+='<p>'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T117 = dict(
 slug='gst-hst-nil-filing-penalty-calculator',
 title='GST/HST Nil Filing Penalty Calculator | Section 280.1',
 h1_pre='GST/HST Nil Filing ', h1_span='Penalty Calculator',
 h1='GST/HST Nil Filing Penalty Calculator',
 eyebrow='GST/HST',
 keyword='gst hst nil filing penalty',
 seo_title='GST/HST Nil Filing Penalty Calculator',
 seo_desc=('Section 280.1 charges A plus B times C, and every term is a '
           'percentage of the amount owing. Enter the figures to see what a '
           'nil return comes to.'),
 meta=('What a late GST/HST return costs when nothing was owing on it, and '
       'the one flat charge that does not care.'),
 tags=['A plus B times C', 'C stops at twelve months',
       'Section 283 is a flat $250.00', 'Excise Tax Act'],
 form=tool('The late return',
           [num('owing', 'Amount owing when the return was due, in dollars',
                'Enter 0 for a nil return', 0, 100000000, '0'),
            num('months', 'Complete months the return is late',
                'Counted from the due date', 0, 120, '0'),
            yn('demand', 'Has the Agency served a demand to file the '
                         'return?')],
           'Enter the two figures and answer the question above.'),
 js=None,
 sections=[
  ('the-formula', 'A Plus B Times C, and Every Term Multiplies What Was Owing',
   '<p>Section 280.1 of the Excise Tax Act sets the charge for filing a '
   'GST/HST return late. It is written as A plus B times C. A is one per '
   'cent of the amount that was owing but unpaid when the return was due. B '
   'is a quarter of A. C is the number of complete months from the due date '
   'to the day the return is filed, and C stops at twelve.</p>\n'
   '<p>Read the three together and the shape is plain. There is no flat '
   'component and no daily one. Every term in the formula is built on A, and '
   'A is a percentage. A registrant that owed nothing when the return was '
   'due has A at $0.00, B at $0.00 and a total of $0.00 whether the return '
   'is one month late or ten years late.</p>\n'
   + _tbl(['Owing when the return was due', 'Complete months late',
           'A, 1% of the amount', 'B times C', 'Section 280.1'],
          [['$0.00', '1', '$0.00', '$0.00', '$0.00'],
           ['$0.00', '12', '$0.00', '$0.00', '$0.00'],
           ['$1,000.00', '1', '$10.00', '$2.50', '$12.50'],
           ['$10,000.00', '3', '$100.00', '$75.00', '$175.00'],
           ['$10,000.00', '12', '$100.00', '$300.00', '$400.00'],
           ['$10,000.00', '24', '$100.00', '$300.00', '$400.00']])
   + '\n<p>The last two rows are the same figure on purpose. C stops at '
   'twelve complete months, so a return twenty-four months late is charged '
   'what a return twelve months late is charged.</p>'),
  ('what-still-reaches', 'The Charge That Does Not Ask What Was Owing',
   '<p>Section 283 is the one to count. Where the Agency has served a demand '
   'to file under section 282 and the return still is not filed, section 283 '
   'charges a flat $250.00. It multiplies nothing. A registrant with $0.00 '
   'owing is charged the same $250.00 as one that owes a great deal, which '
   'makes it the Excise Tax Act twin of subsection 162(7) in the Income Tax '
   'Act.</p>\n'
   '<p>Two more things sit outside the formula. Interest on an unpaid amount '
   'runs at the prescribed rate, which is set every quarter and is not a '
   'figure to state from memory. And the return remains due: a period that '
   'is never filed keeps the account open, and an open account is what the '
   'demand is issued against.</p>\n'
   '<p>Which periods a registrant has to file at all is settled by the '
   + a(P_GSTNIL, 'GST/HST nil filing checker')
   + ', the length of each one by the '
   + a(P_FREQ, 'GST/HST filing frequency calculator')
   + ', and the due date of a given period by the '
   + a(P_GSTDUE, 'GST/HST nil return deadline calculator')
   + '. Whether an account was ever needed is the '
   + a(P_GSTREG, 'GST/HST registration requirement checker')
   + ', and closing one that is not is the '
   + a(P_GSTCLOSE, 'GST/HST account closure checker')
   + '.</p>'),
  ('on-a-nil-year', 'Why a Dormant Registrant Still Files the Period',
   '<p>A corporation that stopped trading often stops filing the GST/HST '
   'returns at the same time, on the reasoning that there is nothing to '
   'report. The reasoning is right about the figures and wrong about the '
   'filing. While the account is open the return for each period is due, and '
   'the account stays open until it is closed.</p>\n'
   '<p>The cost of being wrong about that is not the section 280.1 figure, '
   'which is $0.00. It is the $250.00 under section 283, the account sitting '
   'open against the business number, and the demand that produces both. The '
   + a(P_DEMAND, 'CRA demand to file deadline calculator')
   + ' carries the response window and the '
   + a(P_STAND, 'CRA account standing checker')
   + ' shows what else is open. The '
   + a(G_PAY, 'guide to CRA accounts on a dormant corporation')
   + ' sets out the order the accounts come off in.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal corporate income tax return for one tax year, and '
   'each unfiled year is its own return at that fee. A GST/HST return is a '
   'separate filing and is not part of it. Which charges reach a corporation '
   'owing $0.00 across both Acts is swept by the '
   + a(S_ZERO, 'penalty on a zero balance owing checker')
   + '.</p>\n'
   '<p>' + CLOSE['gst-hst-nil-filing-penalty-calculator'] + '</p>'),
 ],
 faq=[
  ('How is the GST/HST late filing penalty calculated?',
   'Section 280.1 charges A plus B times C. A is one per cent of the amount '
   'owing but unpaid when the return was due, B is a quarter of A, and C is '
   'the number of complete months the return is late, stopping at twelve.'),
  ('What does section 280.1 come to on a nil return?',
   '$0.00. A is a percentage of the amount owing, and with nothing owing A '
   'is $0.00, so B and the total are too.'),
  ('Does the length of the delay change that?',
   'Not on a nil return. C multiplies B, and B is $0.00, so the figure stays '
   'at $0.00 however long the return is outstanding.'),
  ('Is there still a charge for a nil GST/HST return filed late?',
   'Section 283 charges a flat $250.00 once a demand to file has been served '
   'and the return still is not filed. That amount is not a percentage of '
   'anything, so it reaches a registrant with $0.00 owing.'),
  ('What is the maximum under section 280.1?',
   'Four per cent of the amount owing, reached at twelve complete months. A '
   'is one per cent, B is a quarter of A, and twelve times a quarter of one '
   'per cent is three per cent on top of A.'),
  ('Does interest get added as well?',
   'Interest runs on an unpaid amount at the prescribed rate, which is set '
   'quarterly. It is a separate charge from the filing one and this tool '
   'does not compute it.'),
  ('Does filing the T2 cover the GST/HST return?',
   'No. They are different returns to different programme accounts, and '
   'filing one leaves the other outstanding.'),
  ('Can the account be closed instead of filing nil returns forever?',
   'It can, and that is usually the right answer for a corporation that has '
   'stopped trading. Every period up to the closing date still has to be '
   'filed first.'),
  ('Can the $250.00 be cancelled?',
   'Relief can be requested on the statutory grounds and the request reaches '
   'back ten years. Cancelling an assessed amount is discretionary rather '
   'than automatic.'),
  ('Does the nil T2 fee cover GST/HST returns?',
   'No. The fee covers preparing and transmitting the federal corporate '
   'income tax return for a tax year. GST/HST returns sit outside it.'),
 ],
 related=[
  (P_GSTNIL, 'GST/HST nil filing checker'),
  (P_FREQ, 'GST/HST filing frequency calculator'),
  (P_GSTDUE, 'GST/HST nil return deadline calculator'),
  (P_GSTCLOSE, 'GST/HST account closure checker'),
  (P_DEMAND, 'CRA demand to file deadline calculator'),
  (S_ZERO, 'Penalty on a zero balance owing checker'),
 ],
)

# ============================= 118. T1135 foreign property
T118_JS = RBASE + MONEY_JS + r"""
var LOW=10000000,HIGH=25000000;
var out=document.getElementById('out');
function bands(mark){
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">Highest total cost amount in the year</th>'
   +'<th scope="col">T1135</th><th scope="col">Which part</th>'
   +'<th scope="col">Your answer</th></tr></thead><tbody>';
  var ROWS=[['$100,000.00 or less','Not required','Neither','low'],
            ['Over $100,000.00, under $250,000.00','Required',
             'Part A, the simplified method','mid'],
            ['$250,000.00 or more','Required',
             'Part B, the detailed method','high']];
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][0]+'</td><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]
     +'</td><td>'+(ROWS[i][3]===mark?'Yes':'')+'</td></tr>';
  }
  h+='</tbody></table>';
  return h;
}
function show(){
  var rawC=document.getElementById('cost').value.trim(),
      act=pick('active'),quiet=pick('quiet'),wait=0;
  if(rawC===''){wait++;}
  if(act===null){wait++;}
  if(quiet===null){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the three answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  var dollars=parseFloat(rawC);
  if(isNaN(dollars)||0 > dollars){
    out.innerHTML='<p>Enter the cost amount as a figure that is not '
     +'negative.</p>';return;
  }
  var cents=Math.round(dollars*100),h;
  if(act==='y'){
    h='<h3>Property used only in an active business is left out of the '
     +'count</h3>';
    h+='<p>Specified foreign property excludes property used or held '
     +'exclusively in an active business the corporation carries on. If '
     +'every holding is in that class, it does not go into the total and the '
     +'threshold is not reached by it. Anything held for investment is '
     +'counted, so the answer changes the moment part of the portfolio is '
     +'passive.</p>';
    h+=bands('');
    h+='<p>'+DISC_JS+'</p>';out.innerHTML=h;return;
  }
  var band,need;
  if(cents > HIGH-1){band='high';need=1;}
  else if(cents > LOW){band='mid';need=1;}
  else{band='low';need=0;}
  if(need===0){
    h='<h3>No T1135 at '+money(cents)+'</h3>';
    h+='<p>The form is required where the total cost amount of specified '
     +'foreign property went over $100,000.00 at any point in the year. At '
     +money(cents)+' the threshold is not crossed, so no T1135 accompanies '
     +'the return. The test is on cost rather than on market value, and it '
     +'is the highest point in the year rather than the year-end figure.</p>';
  }else{
    h='<h3>A T1135 is required, on '
     +(band==='high'?'Part B':'Part A')+'</h3>';
    h+='<p>At '+money(cents)+' the total cost amount is over $100,000.00, so '
     +'the form accompanies the return. '
     +(band==='high'
       ?'At $250,000.00 or more the simplified method is not available, so '
        +'Part B is completed, property by property.'
       :'Under $250,000.00 the simplified method in Part A is available, '
        +'which reports by category rather than property by property.')
     +'</p>';
    h+='<p>It is due the same day as the corporate income tax return, which '
     +'for a corporation is six months after the tax year end. The charge '
     +'for not filing it is the greater of $100.00 and $25.00 a day to a '
     +'hundred days, so between $100.00 and $2,500.00, and that charge is '
     +'flat and daily rather than a percentage of tax.</p>';
  }
  h+=bands(band);
  if(quiet==='y'){
    h+='<p>The year being otherwise quiet does not change any of this. The '
     +'threshold is a cost test, not an income test, so a corporation that '
     +'earned nothing all year still files the form if the cost amount went '
     +'over the line. That is also why the charge matters here: it does not '
     +'ask what tax was payable.</p>';
  }else{
    h+='<p>Where the year had income in it, the form sits alongside the '
     +'ordinary return rather than a nil one, and the foreign income itself '
     +'is reported in the return as well as on the form.</p>';
  }
  h+='<p>Nil T2 filing itself is '+PRICE_JS+' and each unfiled year is its '
   +'own return at that fee. '+NOTNILJS+'</p>';
  h+='<p>'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T118 = dict(
 slug='t1135-foreign-property-checker',
 title='T1135 Foreign Property Checker | Cost Amount Test',
 h1_pre='T1135 Foreign ', h1_span='Property Checker',
 h1='T1135 Foreign Property Checker',
 eyebrow='Foreign property',
 keyword='t1135 foreign property checker',
 seo_title='T1135 Foreign Property Checker',
 seo_desc=('Specified foreign property over $100,000.00 in cost brings a '
           'T1135, due with the return. Enter the cost to see whether a '
           'quiet year carries one.'),
 meta=('The one form a corporation with no income at all can still owe, '
       'because the test is what the property cost and not what it earned.'),
 tags=['Over $100,000.00 in cost', 'Part A under $250,000.00',
       'Due with the return', 'Cost, not market value'],
 form=tool('The foreign property',
           [num('cost', 'Highest total cost amount in the year, in dollars',
                'Cost amount, not market value', 0, 100000000, '0'),
            yn('active', 'Is every holding used only in an active business '
                         'the corporation carries on?'),
            yn('quiet', 'Was the corporation otherwise quiet, with no '
                        'income in the year?')],
           'Enter the cost amount and answer the two questions above.'),
 js=None,
 sections=[
  ('the-threshold', 'The Test Is Cost, at Its Highest Point in the Year',
   '<p>Form T1135, the foreign income verification statement, is required '
   'where the total cost amount of specified foreign property a corporation '
   'held went over $100,000.00 at any time in the tax year. Three words in '
   'that sentence do the work. Cost, not market value. Total, so the '
   'holdings are added together. And at any time, so the highest point in '
   'the year decides it rather than the balance at the year end.</p>\n'
   '<p>Above the threshold there are two ways to complete it. Under '
   '$250,000.00 the simplified method in Part A reports by category. At '
   '$250,000.00 or more Part B is completed, property by property, with the '
   'income and any gain for each.</p>\n'
   + _tbl(['Highest total cost amount in the year', 'T1135', 'Which part'],
          [['$100,000.00 or less', 'Not required', 'Neither'],
           ['Over $100,000.00, under $250,000.00', 'Required',
            'Part A, the simplified method'],
           ['$250,000.00 or more', 'Required',
            'Part B, the detailed method']])
   + '\n<p>Property used or held exclusively in an active business the '
   'corporation carries on is not specified foreign property, so it does not '
   'go into the total at all. Shares of a foreign corporation, a foreign '
   'bank balance, foreign debt and foreign real property held for investment '
   'all do.</p>'),
  ('the-charge', 'A Flat and Daily Charge, Which Is Why It Reaches a Nil Year',
   '<p>The form is due the same day as the corporate income tax return, '
   'which for a corporation is six months after the tax year end. The '
   + a(P_NILDUE, 'nil T2 deadline calculator')
   + ' gives that date from a year end.</p>\n'
   '<p>Filing it late is charged under subsection 162(7) of the Income Tax '
   'Act: the greater of $100.00 and $25.00 a day, with the day count '
   'stopping at a hundred. That puts it between $100.00 and $2,500.00, and '
   'the '
   + a(P_COMPLY, 'failure to comply penalty calculator')
   + ' runs the arithmetic. The shape of the charge is the point. It '
   'multiplies nothing, so unlike the percentage provisions it does not fall '
   'away when the corporation owes $0.00.</p>\n'
   '<p>Subsection 162(10) adds a heavier monthly charge where the failure '
   'was knowing or amounted to gross negligence, and the '
   + a(P_GROSS, 'gross negligence penalty checker')
   + ' covers that ground. The '
   + a(G_PEN, 'guide to T2 late filing penalties')
   + ' sets out how the provisions interact, and the '
   + a(S_ZERO, 'penalty on a zero balance owing checker')
   + ' sorts them by what each one multiplies.</p>'),
  ('on-a-nil-year', 'A Corporation With No Income and a Form to File',
   '<p>This is the combination people do not expect. A holding corporation '
   'that traded nothing, earned nothing and has a genuinely nil year can '
   'still owe a T1135, because the threshold asks what the property cost and '
   'not what it produced. A foreign bank account funded years ago and left '
   'alone does it on its own.</p>\n'
   '<p>Where the corporation is owned or controlled from outside Canada '
   'there is a separate daily charge for the return itself, which the '
   + a(P_NRPEN, 'non-resident T2 penalty calculator')
   + ' computes, and the '
   + a(G_NR, 'guide to non-resident-owned corporation nil filing')
   + ' sets out the rest. Whether the corporation is carrying on business in '
   'Canada at all is the '
   + a(P_COB, 'carrying on business in Canada checker')
   + ', and which schedules the return itself needs is the '
   + a(P_REQSCH, 'required schedules checker')
   + '.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal corporate income tax return for one tax year, and '
   'each unfiled year is its own return at that fee. Where a T1135 is '
   'required with it, that form is prepared as part of the same year rather '
   'than separately.</p>\n'
   '<p>' + CLOSE['t1135-foreign-property-checker'] + '</p>'),
 ],
 faq=[
  ('When does a corporation have to file a T1135?',
   'Where the total cost amount of specified foreign property it held went '
   'over $100,000.00 at any time in the tax year.'),
  ('Is the test on cost or on market value?',
   'Cost. The figure is the cost amount, which is why property that has '
   'risen a long way in value can still sit under the threshold.'),
  ('Does the year-end balance decide it?',
   'No. The test is the highest total cost amount at any time in the year, '
   'so a holding sold before the year end still counts.'),
  ('What is the difference between Part A and Part B?',
   'Under $250,000.00 the simplified method in Part A reports by category. '
   'At $250,000.00 or more Part B is completed property by property.'),
  ('When is it due?',
   'The same day as the corporate income tax return, which for a '
   'corporation is six months after the tax year end.'),
  ('What does filing it late cost?',
   'Subsection 162(7) charges the greater of $100.00 and $25.00 a day to a '
   'hundred days, so between $100.00 and $2,500.00. A heavier charge under '
   'subsection 162(10) applies where the failure was knowing or grossly '
   'negligent.'),
  ('Does a nil year excuse the form?',
   'It does not. The threshold is a cost test rather than an income test, so '
   'a corporation that earned nothing can still owe the form.'),
  ('Is property used in a foreign business counted?',
   'Property used or held exclusively in an active business the corporation '
   'carries on is not specified foreign property, so it is left out of the '
   'total.'),
  ('Does a foreign bank account count?',
   'Funds held outside Canada are specified foreign property, so the balance '
   'goes into the total cost amount.'),
  ('Is the T1135 included in the nil T2 fee?',
   'Where a T1135 is required for the same tax year it is prepared with that '
   'return rather than billed as a separate engagement.'),
 ],
 related=[
  (P_COMPLY, 'Failure to comply penalty calculator'),
  (P_NRPEN, 'Non-resident T2 penalty calculator'),
  (P_COB, 'Carrying on business in Canada checker'),
  (P_REQSCH, 'Required schedules checker'),
  (P_GROSS, 'Gross negligence penalty checker'),
  (S_ZERO, 'Penalty on a zero balance owing checker'),
 ],
)

# ============================= 119. shareholder benefit, 15(1)
T119_JS = RBASE + MONEY_JS + r"""
var out=document.getElementById('out');
function who(mark){
  var ROWS=[['A personal cost of a shareholder paid by the corporation',
             'Subsection 15(1)','The shareholder','Nothing','paid'],
            ['Corporate property used for less than it is worth',
             'Subsection 15(1)','The shareholder','Nothing','use'],
            ['An amount a shareholder owed the corporation forgiven',
             'Subsection 15(1)','The shareholder','Nothing','forgave'],
            ['A loan that misses the repayment deadline',
             'Subsection 15(2)','The shareholder','Nothing','loan'],
            ['A dividend declared and paid',
             'Neither. It is a dividend','The shareholder','Nothing','div'],
            ['Salary for work actually done',
             'Neither. It is employment income','The shareholder',
             'The salary','sal']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">What happened</th><th scope="col">Which rule</th>'
   +'<th scope="col">Whose income</th>'
   +'<th scope="col">The corporation deducts</th>'
   +'<th scope="col">Your answer</th></tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][0]+'</td><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]
     +'</td><td>'+ROWS[i][3]+'</td><td>'
     +(mark.indexOf(ROWS[i][4])===-1?'':'Yes')+'</td></tr>';
  }
  h+='</tbody></table>';
  return h;
}
function show(){
  var paid=pick('paid'),use=pick('use'),forgave=pick('forgave'),
      loan=pick('loan'),wait=0,i;
  var ans=[paid,use,forgave,loan];
  for(i=0;i!==ans.length;i++){if(ans[i]===null){wait++;}}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the four answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  var hits=[],h;
  if(paid==='y'){hits.push('paid');}
  if(use==='y'){hits.push('use');}
  if(forgave==='y'){hits.push('forgave');}
  if(loan==='y'){
    h='<h3>A loan is tested under subsection 15(2), not 15(1)</h3>';
    h+='<p>Subsection 15(1) opens by setting aside amounts that are dealt '
     +'with elsewhere, and a loan to a shareholder is one of them. The test '
     +'for a loan is whether it is repaid by the end of the tax year '
     +'following the one in which it was made, which is subsection 15(2.6). '
     +'Repay it in time and nothing is included at all.</p>';
    h+='<p>The <a href="SITESHDUE">shareholder loan repayment deadline '
     +'calculator</a> gives that date and the <a href="SITESHINC">'
     +'shareholder loan income inclusion calculator</a> gives the amount if '
     +'the date is missed. Come back here for anything that is not a loan: a '
     +'personal cost the corporation paid, property used for less than it is '
     +'worth, or a balance written off.</p>';
    h+=who(['loan']);
    h+='<p>'+DISC_JS+'</p>';out.innerHTML=h;return;
  }
  if(hits.length===0){
    h='<h3>Nothing here is a subsection 15(1) benefit</h3>';
    h+='<p>On these answers the corporation conferred nothing on a '
     +'shareholder, so there is no amount to include under subsection 15(1) '
     +'and the corporate year is unaffected. The table below is the shape of '
     +'the rule, which is worth a look because the three triggers are easy '
     +'to do by accident.</p>';
    h+=who([]);
  }else{
    h='<h3>'+(hits.length===1?'A benefit was conferred'
             :hits.length+' benefits were conferred')
     +', and the amount goes in the shareholder\'s income</h3>';
    h+='<p>Subsection 15(1) includes the value of a benefit a corporation '
     +'confers on a shareholder in that shareholder\'s income for the year '
     +'the benefit was conferred. The amount is the value of what was '
     +'conferred, which on a paid personal cost is the amount paid and on '
     +'the use of property is what the use was worth.</p>';
    h+='<p>Two consequences follow, and they pull in opposite directions. '
     +'The shareholder has an inclusion on a personal return, with no '
     +'gross-up and no dividend tax credit, because this is not a dividend. '
     +'The corporation gets no deduction for it, because the outlay was not '
     +'made to earn income. So the corporation\'s own taxable income is '
     +'unchanged, and a year that is otherwise quiet can still be reported '
     +'as nil.</p>';
    h+=who(hits);
  }
  h+='<p>Any balance still standing between the corporation and a '
   +'shareholder is a separate matter from the benefit itself. The '
   +'shareholder loan balance checker and the due to versus due from '
   +'shareholder checker, both in the list below, settle which way a '
   +'standing balance runs.</p>';
  h+='<p>Nil T2 filing itself is '+PRICE_JS+' and each unfiled year is its '
   +'own return at that fee. '+NOTNILJS+'</p>';
  h+='<p>'+DISC_JS+'</p>';
  out.innerHTML=h;
}
""".replace('SITESHDUE', P_SHDUE).replace('SITESHINC', P_SHINC) \
   .replace('SITESHBAL', P_SHBAL).replace('SITESHDIR', P_SHDIR)

T119 = dict(
 slug='shareholder-benefit-checker',
 title='Shareholder Benefit Checker | Subsection 15(1)',
 h1_pre='Shareholder ', h1_span='Benefit Checker',
 h1='Shareholder Benefit Checker',
 eyebrow='Shareholders',
 keyword='shareholder benefit checker',
 seo_title='Shareholder Benefit Checker | Subsection 15(1)',
 seo_desc=('A benefit conferred on a shareholder goes in the shareholder '
           'income, not the corporation. Answer four questions to see which '
           'rule reaches it.'),
 meta=('Subsection 15(1) is benefits and subsection 15(2) is loans. The '
       'three loan tools answer the wrong question for a paid personal '
       'cost.'),
 tags=['Subsection 15(1)', 'The shareholder reports it',
       'No deduction to the corporation', 'Not a dividend'],
 form=tool('What the corporation did',
           [yn('paid', 'Did the corporation pay a personal cost of a '
                       'shareholder?'),
            yn('use', 'Did a shareholder use corporate property for less '
                      'than it was worth?'),
            yn('forgave', 'Did the corporation forgive an amount a '
                          'shareholder owed it?'),
            yn('loan', 'Was the amount a loan with repayment terms?')],
           'Answer the four questions above.'),
 js=None,
 sections=[
  ('what-15-1-does', 'The Value Goes in the Shareholder Income, Not the Corporate Return',
   '<p>Subsection 15(1) of the Income Tax Act includes the value of a '
   'benefit a corporation confers on a shareholder in that shareholder '
   'income for the year the benefit was conferred. It is a wide provision '
   'and it is drafted to catch value moving out of a corporation to its '
   'owner by any route the rest of the Act does not already cover.</p>\n'
   '<p>Three things it catches regularly, and all three happen on '
   'corporations that are otherwise doing nothing. The corporation pays a '
   'cost that belongs to the shareholder personally. The shareholder uses '
   'something the corporation owns and pays less than it is worth, or '
   'nothing. And an amount the shareholder owed the corporation is written '
   'off rather than collected.</p>\n'
   + _tbl(['What happened', 'Which rule', 'Whose income',
           'The corporation deducts'],
          [['A personal cost of a shareholder paid by the corporation',
            'Subsection 15(1)', 'The shareholder', 'Nothing'],
           ['Corporate property used for less than it is worth',
            'Subsection 15(1)', 'The shareholder', 'Nothing'],
           ['An amount a shareholder owed the corporation forgiven',
            'Subsection 15(1)', 'The shareholder', 'Nothing'],
           ['A loan that misses the repayment deadline',
            'Subsection 15(2)', 'The shareholder', 'Nothing'],
           ['A dividend declared and paid',
            'Neither. It is a dividend', 'The shareholder', 'Nothing'],
           ['Salary for work actually done',
            'Neither. It is employment income', 'The shareholder',
            'The salary']])
   + '\n<p>The last two rows are the ordinary routes, and they are in the '
   'table because the point of the rule is what happens when neither was '
   'used. A dividend is declared and reported as a dividend. Salary is paid '
   'for work and deducted. A benefit is neither: it is included in the '
   'shareholder income with no gross-up and no dividend tax credit, and the '
   'corporation deducts nothing for it.</p>'),
  ('not-a-loan', 'A Benefit Is Not a Loan, and the Two Have Different Tests',
   '<p>Subsection 15(1) sets aside amounts the Act deals with elsewhere, and '
   'a loan to a shareholder is the main one. A loan is tested under '
   'subsection 15(2) instead, and that test is a deadline rather than a '
   'valuation: repay it by the end of the tax year following the one in '
   'which it was made and nothing is included at all.</p>\n'
   '<p>That distinction decides which tool answers a question. The '
   + a(P_SHDUE, 'shareholder loan repayment deadline calculator')
   + ' gives the date, the '
   + a(P_SHINC, 'shareholder loan income inclusion calculator')
   + ' gives the amount once the date has gone, and the '
   + a(P_SHBAL, 'shareholder loan balance checker')
   + ' and '
   + a(P_SHDIR, 'due to versus due from shareholder checker')
   + ' sort out which way a standing balance runs.</p>\n'
   '<p>A benefit has no equivalent cure. It cannot be repaid out of '
   'existence, because the inclusion is of the value conferred at the time '
   'it was conferred. Where the corporation and the shareholder genuinely '
   'intended a loan, the paperwork and the repayment are what make it one, '
   'and the '
   + a(G_SHARE, 'guide to Schedule 50 and shareholder reporting')
   + ' sets out what the return discloses either way.</p>'),
  ('on-a-nil-year', 'Why the Corporate Year Can Still Be Nil',
   '<p>This is the part that surprises people, and it follows from the rule '
   'rather than from any concession. A subsection 15(1) benefit is an '
   'inclusion in the shareholder income. It is not revenue of the '
   'corporation, and the corporation gets no deduction for the outlay, '
   'because the outlay was not made to earn income. So the corporation '
   'taxable income is the same figure it would have been, and a year with no '
   'trading in it is still reported as a nil one.</p>\n'
   '<p>Two things on the return itself change, though. Share ownership is '
   'disclosed on Schedule 50, which the '
   + a(P_SCH50, 'Schedule 50 shareholder threshold checker')
   + ' settles, and transactions with shareholders are disclosed on '
   'Schedule 11, which the '
   + a(P_SCH11, 'Schedule 11 shareholder transactions checker')
   + ' covers. A corporation that paid a personal cost did have a '
   'transaction with a shareholder, however quiet the year looked.</p>\n'
   '<p>Whether the year is nil at all is the '
   + a(P_DORM, 'dormant corporation test')
   + ', and whether a return is owed at all has a checker of its own in the '
   'list below. '
   + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the corporate return for one tax year. The shareholder '
   'personal return is a separate filing and is not part of the fee.</p>\n'
   '<p>' + CLOSE['shareholder-benefit-checker'] + '</p>'),
 ],
 faq=[
  ('What is a shareholder benefit under subsection 15(1)?',
   'The value of a benefit a corporation confers on a shareholder, included '
   'in that shareholder income for the year it was conferred.'),
  ('Who reports it?',
   'The shareholder, on a personal return. It is not revenue of the '
   'corporation and does not go in the corporate return as income.'),
  ('Can the corporation deduct it?',
   'No. The outlay was not made to earn income, so no deduction follows and '
   'the corporate taxable income is unchanged.'),
  ('Is it treated as a dividend?',
   'No. There is no gross-up and no dividend tax credit, which is one of the '
   'reasons a benefit is a worse outcome than a dividend of the same size.'),
  ('Does paying a personal expense of a shareholder count?',
   'That is the common case. Where the corporation settles a cost that '
   'belongs to the shareholder, the amount paid is the value conferred.'),
  ('What about using a corporate vehicle or property?',
   'Using corporate property for less than it is worth is a benefit, and the '
   'amount is what the use was worth rather than what was paid for it.'),
  ('How is a loan different?',
   'A loan is tested under subsection 15(2), which asks whether it was '
   'repaid by the end of the tax year following the one it was made in. '
   'Repayment in time means nothing is included.'),
  ('Can a benefit be repaid to undo it?',
   'Not in the way a loan can. The inclusion is of the value conferred when '
   'it was conferred, so repaying it later does not remove the inclusion.'),
  ('Can the corporate year still be nil?',
   'It can. The inclusion lands on the shareholder and the corporation gets '
   'no deduction, so the corporate figures are unchanged by it.'),
  ('Does the nil T2 fee cover the shareholder personal return?',
   'No. The fee covers the federal corporate income tax return for one tax '
   'year. A personal return is a separate engagement.'),
 ],
 related=[
  (P_SHDUE, 'Shareholder loan repayment deadline calculator'),
  (P_SHINC, 'Shareholder loan income inclusion calculator'),
  (P_SHBAL, 'Shareholder loan balance checker'),
  (P_SHDIR, 'Due to versus due from shareholder checker'),
  (P_SCH11, 'Schedule 11 shareholder transactions checker'),
  (P_SCH50, 'Schedule 50 shareholder threshold checker'),
 ],
)

# ============================= 120. notice of change
T120_JS = RBASE + MONEY_JS + r"""
var WINDOW=15;
var out=document.getElementById('out');
function filings(mark){
  var ROWS=[['The registered office address',
             'A change of registered office address','15 days',
             'The incorporating registry','office'],
            ['A director appointed or resigned',
             'A change regarding directors','15 days',
             'The incorporating registry','dir'],
            ['A director home address',
             'A change regarding directors','15 days',
             'The incorporating registry','dir'],
            ['The corporate name',
             'Articles of amendment, which is not a notice of change',
             'No fixed window','The incorporating registry','name'],
            ['The address the Agency holds',
             'An update to the business number record','No fixed window',
             'The Canada Revenue Agency','cra']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">What changed</th><th scope="col">What is filed</th>'
   +'<th scope="col">Window</th><th scope="col">Where</th>'
   +'<th scope="col">Your answer</th></tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][0]+'</td><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]
     +'</td><td>'+ROWS[i][3]+'</td><td>'
     +(mark.indexOf(ROWS[i][4])===-1?'':'Yes')+'</td></tr>';
  }
  h+='</tbody></table>';
  return h;
}
function show(){
  var off=pick('office'),dir=pick('dirs'),nm=pick('name'),
      rawD=document.getElementById('since').value.trim(),wait=0,i;
  var ans=[off,dir,nm];
  for(i=0;i!==ans.length;i++){if(ans[i]===null){wait++;}}
  if(rawD===''){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the four answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  var days=parseInt(rawD,10);
  if(isNaN(days)||0 > days){
    out.innerHTML='<p>Enter the number of days as a whole number.</p>';
    return;
  }
  var hits=[],notices=0,h;
  if(off==='y'){hits.push('office');notices++;}
  if(dir==='y'){hits.push('dir');notices++;}
  if(nm==='y'){hits.push('name');}
  if(hits.length===0){
    h='<h3>Nothing here calls for a notice</h3>';
    h+='<p>On these answers the registry record still matches the '
     +'corporation, so no notice is outstanding. The annual return is a '
     +'separate filing on its own cycle and is still due whether or not '
     +'anything changed.</p>';
    h+=filings([]);
  }else{
    var late=(days > WINDOW);
    h='<h3>'+(notices===0?'Articles of amendment, not a notice of change'
      :plural(notices,'notice')+' to file'
       +(late?', and the fifteen days have gone':''))+'</h3>';
    if(notices > 0){
      h+='<p>A change of registered office address and a change in the '
       +'directors are each notified to the incorporating registry within '
       +'fifteen days of the change taking effect. At '+plural(days,'day')
       +', '+(late?'that window has passed. The notice is still filed, and '
         +'filed late rather than not at all'
         :'there '+(WINDOW-days===1?'is':'are')+' '
          +plural(WINDOW-days,'day')+' left in the window')+'.</p>';
    }
    if(nm==='y'){
      h+='<p>A change of corporate name is not a notice of change. It is '
       +'done by articles of amendment, and the new name takes effect when '
       +'the registry issues the certificate rather than on a date the '
       +'corporation picks. Everything that carries the old name, the '
       +'business number record included, is updated after that.</p>';
    }
    h+=filings(hits);
    h+='<p>None of these filings is the corporate income tax return and '
     +'none of them is the annual return. They are registry filings, and a '
     +'corporation that trades nothing still makes them.</p>';
  }
  h+='<p>The practical reason this matters on a quiet corporation: a demand '
   +'to file is sent to the address on the record. A registered office that '
   +'has not been updated is how a demand goes unanswered, and an '
   +'unanswered demand is what leads to an assessment raised without a '
   +'return. '+QUALJS+'</p>';
  h+='<p>Nil T2 filing itself is '+PRICE_JS+' and each unfiled year is its '
   +'own return at that fee. '+NOTNILJS+'</p>';
  h+='<p>'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T120 = dict(
 slug='notice-of-change-requirement-checker',
 title='Notice of Change Requirement Checker | 15 Days',
 h1_pre='Notice of Change ', h1_span='Requirement Checker',
 h1='Notice of Change Requirement Checker',
 eyebrow='The registry',
 keyword='notice of change requirement',
 seo_title='Notice of Change Requirement Checker',
 seo_desc=('A change of registered office or of directors is notified to the '
           'registry within fifteen days. Answer four questions to see which '
           'one applies.'),
 meta=('The registry filings that are not the annual return and not the T2, '
       'and the one of them that decides where a demand to file lands.'),
 tags=['Fifteen days from the change', 'Office and directors',
       'A name change is an amendment', 'Not the annual return'],
 form=tool('What changed',
           [yn('office', 'Has the registered office address changed?'),
            yn('dirs', 'Has a director been appointed or resigned, or has a '
                       'director address changed?'),
            yn('name', 'Has the corporate name changed?'),
            num('since', 'Days since the change took effect',
                'Counted from the effective date', 0, 3650, '0')],
           'Answer the three questions and enter the day count above.'),
 js=None,
 sections=[
  ('which-notice', 'Two Changes, One Window, and One That Is Not a Notice',
   '<p>A corporation tells its incorporating registry about two kinds of '
   'change within fifteen days of the change taking effect. The first is the '
   'registered office address. The second is the directors, which covers an '
   'appointment, a resignation and a change in a director home address.</p>\n'
   '<p>A change of corporate name belongs in neither category. It is done by '
   'articles of amendment, and the new name takes effect when the registry '
   'issues its certificate rather than on a date the corporation chooses. '
   'Putting it with the notices is a common mistake and it costs time, '
   'because the amendment has to be issued before anything else can carry '
   'the new name.</p>\n'
   + _tbl(['What changed', 'What is filed', 'Window', 'Where'],
          [['The registered office address',
            'A change of registered office address', '15 days',
            'The incorporating registry'],
           ['A director appointed or resigned',
            'A change regarding directors', '15 days',
            'The incorporating registry'],
           ['A director home address', 'A change regarding directors',
            '15 days', 'The incorporating registry'],
           ['The corporate name',
            'Articles of amendment, which is not a notice of change',
            'No fixed window', 'The incorporating registry'],
           ['The address the Agency holds',
            'An update to the business number record', 'No fixed window',
            'The Canada Revenue Agency']])
   + '\n<p>The last row is there because it is the one people assume is '
   'covered by the others. The registry and the Canada Revenue Agency keep '
   'separate records, and a notice filed with one does not reach the other.'
   '</p>'),
  ('not-the-annual-return', 'None of This Is the Annual Return, and None of It Is the T2',
   '<p>Three separate obligations get confused with each other, and a '
   'corporation that trades nothing owes all three. The notices above go to '
   'the registry when something changes. The annual return goes to the '
   'registry on a yearly cycle whether anything changed or not. The '
   'corporate income tax return goes to the Canada Revenue Agency for each '
   'tax year.</p>\n'
   '<p>The '
   + a(P_ARVSTAX, 'annual return vs tax return checker')
   + ' separates the second from the third. The '
   + a(P_ONAR, 'Ontario annual return due date calculator')
   + ' and the '
   + a(P_FEDAR, 'federal annual return anniversary calculator')
   + ' give the date for each registry, and the '
   + a(G_AR, 'guide to provincial and federal annual returns')
   + ' sets out how the two cycles differ. Where the corporation is '
   'registered outside its home jurisdiction as well, the '
   + a(P_EXTRA, 'extra-provincial registration checker')
   + ' covers that record.</p>\n'
   '<p>Provinces set their own notice periods, and the fifteen days above is '
   'the federal and Ontario one. A corporation incorporated elsewhere checks '
   'its own statute, and the figure is a window rather than a fee, so being '
   'late means filing late rather than being barred from filing.</p>'),
  ('on-a-nil-year', 'Why a Stale Registry Address Is a Tax Problem',
   '<p>The reason this page sits on a nil filing site is narrow and '
   'practical. A demand to file is sent to the address on the record. So is '
   'a notice of assessment. A registered office that moved three years ago '
   'and was never updated is the usual way a demand goes unanswered, and an '
   'unanswered demand is how an assessment gets raised without a return '
   'behind it.</p>\n'
   '<p>The '
   + a(P_DEMAND, 'CRA demand to file deadline calculator')
   + ' carries the response window, the '
   + a(P_ARB, 'arbitrary assessment response checker')
   + ' carries what to do once an assessment has been raised that way, and '
   'the '
   + a(G_DEMAND, 'guide to responding to a CRA demand to file')
   + ' sets out the sequence. Directors have their own exposure for certain '
   'unremitted amounts, which the '
   + a(P_DIRLIAB, 'director liability exposure checker')
   + ' covers, so a resignation that was never notified is worth '
   'straightening out.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal corporate income tax return for one tax year, and '
   'each unfiled year is its own return at that fee. Registry notices and '
   'annual returns are separate filings and sit outside the fee.</p>\n'
   '<p>' + CLOSE['notice-of-change-requirement-checker'] + '</p>'),
 ],
 faq=[
  ('How long is there to file a notice of change?',
   'Fifteen days from the day the change took effect, for a change of '
   'registered office address and for a change in the directors.'),
  ('Does a change of director address count?',
   'Yes. A change in a director home address is notified the same way as an '
   'appointment or a resignation.'),
  ('Is a corporate name change a notice of change?',
   'No. A name change is made by articles of amendment, and the new name '
   'takes effect when the registry issues its certificate.'),
  ('Is the notice the same thing as the annual return?',
   'No. A notice is filed when something changes. The annual return is filed '
   'on a yearly cycle whether anything changed or not.'),
  ('Does filing a notice with the registry update the CRA record?',
   'No. The registry and the Canada Revenue Agency keep separate records, '
   'and the business number record is updated separately.'),
  ('What happens if the fifteen days have passed?',
   'The notice is still filed, and filed late rather than not at all. The '
   'window is a deadline for filing rather than a bar on it.'),
  ('Does a dormant corporation still file notices?',
   'Yes. The obligation follows the change rather than the trading, so a '
   'corporation that does nothing but move its office still notifies it.'),
  ('Why does the registered office address matter for tax?',
   'A demand to file and a notice of assessment are sent to the address on '
   'the record, so a stale address is how both go unanswered.'),
  ('Do all provinces use fifteen days?',
   'Fifteen days is the federal and Ontario window. Other provinces set '
   'their own, so a corporation checks the statute it was incorporated '
   'under.'),
  ('Is a notice of change part of the nil T2 fee?',
   'No. The fee covers the federal corporate income tax return for one tax '
   'year. Registry filings sit outside it.'),
 ],
 related=[
  (P_ARVSTAX, 'Annual return vs tax return checker'),
  (P_ONAR, 'Ontario annual return due date calculator'),
  (P_FEDAR, 'Federal annual return anniversary calculator'),
  (P_EXTRA, 'Extra-provincial registration checker'),
  (P_DEMAND, 'CRA demand to file deadline calculator'),
  (P_DIRLIAB, 'Director liability exposure checker'),
 ],
)

# ============================= 121. penalty on a zero balance
T121_JS = RBASE + MONEY_JS + r"""
var out=document.getElementById('out');
function sweep(mark){
  var ROWS=[['Subsection 162(1), a late return of income',
             'Tax unpaid at the due date','$0.00','ret'],
            ['Subsection 162(2), a repeated failure after a demand',
             'Tax unpaid at the due date','$0.00','ret'],
            ['Section 280.1 of the Excise Tax Act, a late GST/HST return',
             'The amount owing when the return was due','$0.00','gst'],
            ['Subsection 162(7), a failure to comply',
             'Nothing. It is flat and daily','$100.00 to $2,500.00',
             'foreign'],
            ['Subsection 162(7.01), a return carrying slips',
             'Nothing. The slip count sets the band',
             'The band still applies','slips'],
            ['Section 283 of the Excise Tax Act, no return after a demand',
             'Nothing. It is a flat amount','$250.00','demand'],
            ['Subsection 162(2.1), a non-resident corporation return',
             'Nothing. It is flat and daily','$100.00 to $2,500.00','nr']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">The charge</th><th scope="col">What it multiplies</th>'
   +'<th scope="col">On a $0.00 balance</th>'
   +'<th scope="col">Your answer</th></tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][0]+'</td><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]
     +'</td><td>'+(mark.indexOf(ROWS[i][3])===-1?'':'Yes')+'</td></tr>';
  }
  h+='</tbody></table>';
  return h;
}
function show(){
  var ret=pick('ret'),slips=pick('slips'),gst=pick('gst'),
      fgn=pick('foreign'),dem=pick('demand'),wait=0,i;
  var ans=[ret,slips,gst,fgn,dem];
  for(i=0;i!==ans.length;i++){if(ans[i]===null){wait++;}}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the five answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  var hits=[],flat=0,pct=0,h;
  if(ret==='y'){hits.push('ret');pct++;}
  if(gst==='y'){hits.push('gst');pct++;}
  if(slips==='y'){hits.push('slips');flat++;}
  if(fgn==='y'){hits.push('foreign');flat++;}
  if(dem==='y'){hits.push('demand');flat++;}
  if(hits.length===0){
    h='<h3>Nothing is late, so nothing is charged</h3>';
    h+='<p>On these answers there is no late filing in any of the five '
     +'areas, so none of the charges below is engaged. The table is worth '
     +'reading anyway, because it is sorted by the thing that decides '
     +'whether a charge survives a nil year.</p>';
    h+=sweep([]);
  }else{
    h='<h3>'+(flat===0?'The charges here are percentages, so they come to '
      +'$0.00':plural(flat,'charge')+' that a $0.00 balance does not stop')
     +'</h3>';
    if(pct > 0){
      h+='<p>The late return of income and the late GST/HST return are both '
       +'charged as percentages. Subsection 162(1) is a percentage of the '
       +'tax unpaid at the due date, and section 280.1 of the Excise Tax Act '
       +'is built on one per cent of the amount owing. A corporation that '
       +'owes $0.00 multiplies by nothing on both, so both figures are '
       +'$0.00. The T2 late filing penalty calculator and the GST/HST nil '
       +'filing penalty calculator, both in the list below, show the '
       +'arithmetic rather than asserting it.</p>';
    }
    if(flat > 0){
      h+='<p>The rest do not ask what is owed. Subsection 162(7) charges the '
       +'greater of $100.00 and $25.00 a day to a hundred days, and it is '
       +'the provision that reaches a late T1135 or T106. A return carrying '
       +'slips is charged on the sliding scale in subsection 162(7.01), set '
       +'by how many slips it carries. Section 283 of the Excise Tax Act '
       +'charges a flat $250.00 once a demand has gone unanswered. Each of '
       +'those is the same figure for a corporation owing $0.00 as for one '
       +'owing a great deal.</p>';
    }else{
      h+='<p>That is the whole of the monetary answer on these facts, and it '
       +'is also where most readings of it stop. The charges that do not '
       +'depend on tax owing are in the table below, and a quiet corporation '
       +'is far likelier to meet one of those than a percentage one.</p>';
    }
    h+=sweep(hits);
  }
  h+='<p>What does not appear in any column: the unfiled year itself. '+QUALJS
   +'</p>';
  h+='<p>The flat provisions each have their own tool, and the section '
   +'above links all four. The failure to comply penalty calculator prices '
   +'subsection 162(7) for a day count, the T4 late filing penalty '
   +'calculator runs the slip scale, the T1135 foreign property checker '
   +'says whether that form was owed in the first place, and the '
   +'non-resident T2 penalty calculator covers a corporation owned from '
   +'outside Canada.</p>';
  h+='<p>Nil T2 filing itself is '+PRICE_JS+' and each unfiled year is its '
   +'own return at that fee. '+NOTNILJS+'</p>';
  h+='<p>'+DISC_JS+'</p>';
  out.innerHTML=h;
}
""".replace('SITELATE', P_LATE).replace('SITEGSTPEN', S_GSTPEN) \
   .replace('SITECOMPLY', P_COMPLY).replace('SITET4PEN', P_T4PEN) \
   .replace('SITET1135', S_T1135).replace('SITENRPEN', P_NRPEN)

T121 = dict(
 slug='penalty-on-zero-balance-owing-checker',
 title='Penalty on a Zero Balance Owing Checker',
 h1_pre='Penalty on a Zero ', h1_span='Balance Owing Checker',
 h1='Penalty on a Zero Balance Owing Checker',
 eyebrow='Penalties',
 keyword='penalty on zero balance owing',
 seo_title='Penalty on a Zero Balance Owing Checker',
 seo_desc=('Some charges are a percentage of tax owing and come to $0.00 on '
           'a nil year. Others are flat or daily. Answer five questions to '
           'see which apply.'),
 meta=('Sorted by what each charge multiplies, because that is the only '
       'thing that decides whether a $0.00 balance stops it.'),
 tags=['Percentage charges reach $0.00', 'Flat and daily ones do not',
       'Both Acts in one table', 'Sorted by what it multiplies'],
 form=tool('What was filed late',
           [yn('ret', 'Was the corporate income tax return itself late?'),
            yn('slips', 'Were T4 or T5018 slips late?'),
            yn('gst', 'Was a GST/HST return late?'),
            yn('foreign', 'Was a T1135 or T106 late?'),
            yn('demand', 'Has a demand to file gone unanswered?')],
           'Answer the five questions above.'),
 js=None,
 sections=[
  ('sorted-by-the-base', 'Sort the Charges by What They Multiply',
   '<p>There is one question that decides whether a charge survives a year '
   'in which the corporation owes $0.00, and it is not which Act the charge '
   'comes from or how serious the failure was. It is what the charge '
   'multiplies. A charge built on a percentage of tax owing multiplies by '
   'zero and comes to $0.00. A charge that is a flat amount, or a daily one, '
   'multiplies nothing and arrives unchanged.</p>\n'
   '<p>Sorted that way the whole set fits in one table, across both the '
   'Income Tax Act and the Excise Tax Act.</p>\n'
   + _tbl(['The charge', 'What it multiplies', 'On a $0.00 balance'],
          [['Subsection 162(1), a late return of income',
            'Tax unpaid at the due date', '$0.00'],
           ['Subsection 162(2), a repeated failure after a demand',
            'Tax unpaid at the due date', '$0.00'],
           ['Section 280.1 of the Excise Tax Act, a late GST/HST return',
            'The amount owing when the return was due', '$0.00'],
           ['Subsection 162(7), a failure to comply',
            'Nothing. It is flat and daily', '$100.00 to $2,500.00'],
           ['Subsection 162(7.01), a return carrying slips',
            'Nothing. The slip count sets the band',
            'The band still applies'],
           ['Section 283 of the Excise Tax Act, no return after a demand',
            'Nothing. It is a flat amount', '$250.00'],
           ['Subsection 162(2.1), a non-resident corporation return',
            'Nothing. It is flat and daily', '$100.00 to $2,500.00']])
   + '\n<p>Four of the seven rows are unaffected by the balance. That is the '
   'ratio worth carrying away, because the two rows that do fall to $0.00 '
   'are the two everybody has heard of.</p>'),
  ('each-one-priced', 'Which Tool Prices Which Row',
   '<p>This page sorts the charges. It does not compute any of them, because '
   'each has a tool of its own and each takes a different input.</p>\n'
   '<p>The percentage ones: the '
   + a(P_LATE, 'T2 late filing penalty calculator')
   + ' runs subsection 162(1), the repeated failure to file penalty '
   'calculator runs subsection 162(2), and the '
   + a(S_GSTPEN, 'GST/HST nil filing penalty calculator')
   + ' runs section 280.1. All three come to $0.00 on a true nil year, which '
   'is a useful thing to be able to show rather than assert.</p>\n'
   '<p>The flat and daily ones: the '
   + a(P_COMPLY, 'failure to comply penalty calculator')
   + ' prices subsection 162(7) for a day count, the '
   + a(P_T4PEN, 'T4 late filing penalty calculator')
   + ' runs the slip scale in subsection 162(7.01), the '
   + a(S_T1135, 'T1135 foreign property checker')
   + ' settles whether that form was owed at all, and the '
   + a(P_NRPEN, 'non-resident T2 penalty calculator')
   + ' covers a corporation owned from outside Canada. Where a charge has '
   'already been assessed, the '
   + a(P_RELIEF, 'taxpayer relief eligibility checker')
   + ' sets out the grounds, and a voluntary disclosure is the other route '
   'where the filings themselves are the problem.</p>'),
  ('on-a-nil-year', 'What the Table Has No Column For',
   '<p>Every row above is money. The consequences that actually bite a '
   'dormant corporation are mostly not, and no amount of arithmetic surfaces '
   'them.</p>\n'
   '<p>An unfiled year stays open indefinitely, because the clock the Agency '
   'is bound by does not start until the return goes in. It invites a demand '
   'to file and then an assessment raised without a return behind it. It '
   'blocks the clearance certificate a dissolution needs, so the corporation '
   'cannot be wound up while it is outstanding. And it sits on the record '
   'that a lender, a buyer or a new accountant reads first.</p>\n'
   '<p>The '
   + a(P_DEMAND, 'CRA demand to file deadline calculator')
   + ' carries the response window, an arbitrary assessment response '
   'checker carries what to do once an assessment has been raised that way, '
   'a clearance certificate requirement checker carries the dissolution '
   'side, and the '
   + a(P_NILPEN, 'nil return late penalty checker')
   + ' is the short version of this whole page. The '
   + a(G_PEN, 'guide to T2 late filing penalties')
   + ' sets out how the provisions interact.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal corporate income tax return for one tax year, and '
   'each unfiled year is its own return at that fee. An amount the Agency '
   'has already assessed sits outside it.</p>\n'
   '<p>' + CLOSE['penalty-on-zero-balance-owing-checker'] + '</p>'),
 ],
 faq=[
  ('Is anything charged when the corporation owes $0.00?',
   'The percentage charges come to $0.00, because they multiply tax owing. '
   'The flat and daily ones arrive unchanged, and there are four of those.'),
  ('Which charges fall to $0.00?',
   'Subsection 162(1) on a late return of income, subsection 162(2) on a '
   'repeated failure, and section 280.1 of the Excise Tax Act on a late '
   'GST/HST return.'),
  ('Which charges do not?',
   'Subsection 162(7) at the greater of $100.00 and $25.00 a day, the slip '
   'scale in subsection 162(7.01), section 283 of the Excise Tax Act at a '
   'flat $250.00, and subsection 162(2.1) for a non-resident corporation.'),
  ('Why does the base matter so much?',
   'Because a percentage of zero is zero. Once a charge is a flat amount or '
   'a daily one, the balance owing drops out of the calculation entirely.'),
  ('Does a late T1135 reach a corporation with no income?',
   'It does. The charge is subsection 162(7), which is flat and daily, so it '
   'does not ask what tax was payable.'),
  ('What does an unanswered demand cost on a nil year?',
   'For a GST/HST return, section 283 charges a flat $250.00. For the income '
   'tax return the demand itself opens the way to an assessment raised '
   'without a return.'),
  ('Is interest charged on a nil year?',
   'Interest runs on an unpaid amount, so with nothing unpaid there is '
   'nothing for it to run on. It is not a reason to leave the return '
   'outstanding.'),
  ('What is the real cost of an unfiled nil year then?',
   'The year stays open indefinitely, invites a demand and then an '
   'assessment raised without a return, and blocks the clearance certificate '
   'a dissolution needs.'),
  ('Can an assessed amount be reconsidered?',
   'Relief can be requested on the statutory grounds and the request reaches '
   'back ten years. It is discretionary rather than automatic.'),
  ('Does the nil T2 fee cover an assessed amount?',
   'No. The fee covers preparing and transmitting the federal corporate '
   'income tax return. An amount already assessed sits outside it.'),
 ],
 related=[
  (P_LATE, 'T2 late filing penalty calculator'),
  (P_COMPLY, 'Failure to comply penalty calculator'),
  (S_GSTPEN, 'GST/HST nil filing penalty calculator'),
  (P_T4PEN, 'T4 late filing penalty calculator'),
  (P_NILPEN, 'Nil return late penalty checker'),
  (P_RELIEF, 'Taxpayer relief eligibility checker'),
 ],
)

TOOLS19 = [T117, T118, T119, T120, T121]
_JS19 = [T117_JS, T118_JS, T119_JS, T120_JS, T121_JS]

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

for _t, _js in zip(TOOLS19, _JS19):
    assert OVERFLOW_WAS in _js, (
        '%s: the overflow price moved; re-check the shadow' % _t['slug'])
    _t['js'] = (_js + wire(_t['form'])).replace(OVERFLOW_WAS, OVERFLOW_NOW)

# ---- the contract ------------------------------------------------------
_LIVE = {f[:-5] for f in os.listdir(HERE) if f.endswith('.html')}
_THIS = {t['slug'] for t in TOOLS19}
_EARLIER = _LIVE - _THIS
assert len(_EARLIER) >= 116, (
    'expected at least the 116 tools of batches 1 to 18, found %d'
    % len(_EARLIER))
PUBLISHED = _THIS <= _LIVE

_PLAN = io.open(os.path.join(HERE, '..', '..', 'docs',
                             'corpnilfilingfor300-seo-website-plan.md'),
                encoding='utf-8').read()
for t in TOOLS19:
    assert '\n/%s/\n' % t['slug'] in _PLAN, (
        '%s is not an Appendix A URL' % t['slug'])

for t in TOOLS19:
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

assert len({t['seo_title'] for t in TOOLS19}) == len(TOOLS19), 'title clash'
assert len({t['seo_desc'] for t in TOOLS19}) == len(TOOLS19), 'desc clash'
assert len({t['keyword'] for t in TOOLS19}) == len(TOOLS19), 'keyword clash'
assert len({t['h1'] for t in TOOLS19}) == len(TOOLS19), 'h1 clash'


if __name__ == '__main__':
    import build_f2
    build_f2.TODAY, build_f2.ISO = TODAY, ISO
    build_f2.PRICE = PRICE
    recs = []
    for t in TOOLS19:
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
    json.dump(recs, io.open(os.path.join(HERE, 'f2s-manifest.json'), 'w',
                            encoding='utf-8'), ensure_ascii=False, indent=1)
    for r in recs:
        print('%-52s %6d bytes' % (r['slug'], len(r['content'].encode())))

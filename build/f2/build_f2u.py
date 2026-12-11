# -*- coding: utf-8 -*-
"""Family 2 batch 21: five more Appendix A tools, every figure read from the Act.

Navneet, 2026-12-10: "now work o next calculatiors", and on being told that
Appendix A's remainder all needs figures the plan never states: "follow plan.
do research and complete". So this batch does the research the earlier batches
could not: `laws-lois.justice.gc.ca` is reachable from the build environment as
of 2026-12-11, and every figure and rule below was read out of the consolidated
Act rather than recalled. The citations are in `docs/statutory-sources.md`,
which is also the list for Sharad Gondaliya to confirm before launch.

  127  /tools/federal-dissolution-eligibility-checker/   Appendix A 2818
  128  /tools/treaty-based-return-checker/               Appendix A 2908
  129  /tools/section-116-clearance-checker/             Appendix A 2916
  130  /tools/non-resident-director-checker/             Appendix A 2922
  131  /tools/non-resident-gst-registration-checker/     Appendix A 2926

WHY THE ONE-PER-GROUP RULE BENDS HERE
-------------------------------------
Batches 18 to 20 took one tool per tools-hub group. This batch takes two from
"Provincial, Non-Resident and Director Exposure" (128 and 129) because Appendix
A has run out of anything else that can be built. Screened against all 126 live
pages, the 24 unbuilt plan slugs divide exactly two ways: about eighteen are
renames of tools already live, and the rest need a figure or rule from outside
the plan. There is no third kind. Four of the five below are the only remaining
subjects with both a verifiable source and no live tool answering them, so the
fifth doubles up in a group holding seven rather than inventing a subject or
publishing a second copy of a live tool. Group sizes before this batch:
schedules 25, GST and payroll 15, registry 13, deadlines 12, shareholders 10,
is-a-return-owed 10, year-end 9, unfiled 8, non-resident 7, penalties 7,
signing 5, dissolution 5. Batch 17's mistake was doubling up in the *crowded*
penalties group; doubling up in a group of seven is not that mistake.

WHAT EACH ONE ADDS THAT A LIVE TOOL DOES NOT
--------------------------------------------
Checked by grepping all 126 built pages. Five terms came back with zero hits:
"section 116", "treaty-based", "resident director", "consent to dissolve" and
"permanent establishment" in a GST sense.

- 127: live /tools/dissolution-readiness-checker/ asks the four CRA-side
  questions -- every year filed, final T2 filed, clearance requested, accounts
  closed. It never asks whether the corporation is *eligible* to dissolve under
  its incorporating statute, which is a different question with a different
  answer: subsection 210(1) lets a corporation that never issued shares go by
  director resolution alone, and subsection 210(3) requires property gone and
  liabilities discharged *before* articles are sent, not after.
- 128: live /tools/non-resident-corporation-filing-checker/ turns on ownership
  and place of incorporation. It does not reach subparagraph 150(1)(a)(ii)(B),
  which requires the return where tax "would be, but for a tax treaty,
  payable". That is the one case where a visitor is most likely to conclude the
  opposite: the treaty removes the tax, so surely it removes the return. It
  does not, and the Act says so in terms.
- 129: /tools/clearance-certificate-requirement-checker/ is the subsection
  159(2) clearance on a wind-up. Section 116 is a different certificate on a
  different event, and the party at risk is the *purchaser*, who is liable
  under subsection 116(5) unless a certificate was issued. Nothing on the site
  carries it.
- 130: seven live tools cover the registry and the annual return; none mentions
  director residency. The CBCA requires twenty-five per cent resident
  Canadians, and the answer a visitor wants is that this changes nothing about
  the T2, which is worth saying plainly rather than leaving to inference.
- 131: /tools/gst-hst-registration-requirement-checker/ is the $30,000
  threshold and nothing else: "non-resident" appears once in it, "permanent
  establishment" and "security" not at all. Paragraph 240(1)(c) exempts a
  non-resident carrying on no business in Canada outright, and subsection
  240(6) makes a non-resident registrant without a permanent establishment post
  security. Both are decisive and neither is anywhere on the site.

WHAT IS STILL NOT HERE, AND WHY
-------------------------------
/tools/ontario-dissolution-consent-checker/ needs Ontario's rule on the
Ministry of Finance consent to dissolve. `ontario.ca` is refused by the network
policy, so it cannot be sourced and is not built.

/tools/gifi-code-lookup-checker/ needs the GIFI code table, which lives in a
CRA guide. `canada.ca` is refused too.

/tools/stated-capital-account-checker/ is dropped as spent ground rather than
unsourceable: /tools/paid-up-capital-calculator/ from batch 20 already carries
stated capital as a row of its three-figures table and a sentence explaining
what moves it.

/tools/capital-dividend-account-calculator/ needs the capital gains inclusion
rate, which moved twice in 2024 and 2025 and is exactly the kind of figure
batch 5 ruled out.

Prescribed interest rates, government fee schedules and treaty rate tables are
unchanged from batch 5's reasoning: set quarterly or by regulation, not
readable here, so /tools/cra-arrears-interest-calculator/,
/tools/instalment-interest-calculator/,
/tools/shareholder-loan-prescribed-interest-calculator/,
/tools/annual-return-late-fee-calculator/,
/tools/voluntary-dissolution-cost-calculator/,
/tools/part-xiii-withholding-calculator/ and /tools/branch-tax-calculator/ all
stay unbuilt.

THE FEE WORDING
---------------
All five are national tools, so none names HST. Same 2026-11-12 decision
build_f2o.py through build_f2t.py record.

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
TODAY, ISO = 'December 11, 2026', '2026-12-11'

# Live tools these five link to; every one asserted to exist by the contract.
P_DISSREADY = T + 'dissolution-readiness-checker/'
P_CLEAR     = T + 'clearance-certificate-requirement-checker/'
P_FINAL     = T + 'final-t2-return-due-date-calculator/'
P_POSTDISS  = T + 'post-dissolution-return-checker/'
P_REVIVAL   = T + 'corporate-revival-requirement-checker/'
P_INVOL     = T + 'involuntary-dissolution-risk-checker/'
P_CLOSESEQ  = T + 'cra-account-closure-sequencer/'
P_KEEPCOST  = T + 'dissolve-or-keep-filing-cost-calculator/'
P_DISSTIME  = T + 'dissolution-timeline-calculator/'
P_NRFILE    = T + 'non-resident-corporation-filing-checker/'
P_COB       = T + 'carrying-on-business-in-canada-checker/'
P_PE        = T + 'permanent-establishment-checker/'
P_NRPEN     = T + 'non-resident-t2-penalty-calculator/'
P_T1135     = T + 't1135-foreign-property-checker/'
P_T1134     = T + 't1134-filing-requirement-checker/'
P_NILDUE    = T + 'nil-t2-deadline-calculator/'
P_PROVRET   = T + 'provincial-return-requirement-checker/'
P_DIRLIAB   = T + 'director-liability-exposure-checker/'
P_NOTICE    = T + 'notice-of-change-requirement-checker/'
P_FEDAR     = T + 'federal-annual-return-anniversary-calculator/'
P_SHREG     = T + 'shareholder-register-completeness-checker/'
P_GSTREG    = T + 'gst-hst-registration-requirement-checker/'
P_GSTNIL    = T + 'gst-hst-nil-filing-checker/'
P_GSTCLOSE  = T + 'gst-hst-account-closure-checker/'
P_GSTFREQ   = T + 'gst-hst-filing-frequency-calculator/'
P_PAYCLOSE  = T + 'payroll-account-closure-checker/'
P_PUC       = T + 'paid-up-capital-calculator/'
P_OUTST     = T + 'outstanding-returns-count-checker/'
P_T2REQ     = T + 't2-filing-requirement-checker/'
P_SHARECAP  = T + 'share-capital-reporting-checker/'
# Forward reference inside this batch. Written as a constant like every
# other link rather than as a bare path: the batch 21 build first shipped
# '/tools/treaty-based-return-checker/' relative, which is the only
# relative href anywhere in the family.
P_TREATY    = T + 'treaty-based-return-checker/'

# Section 6(g) guides.
G_FINAL   = G + 'final-t2-and-dissolution/'
G_WIND    = G + 'winding-up-an-inactive-corporation/'
G_NR      = G + 'non-resident-owned-corporation-nil-filing/'
G_ACCTS   = G + 'cra-accounts-on-a-dormant-corporation/'
G_AR      = G + 'provincial-and-federal-annual-returns/'


def _tbl(head, rows):
    return ('<table class="ei-tbl"><thead><tr>'
            + ''.join('<th scope="col">%s</th>' % h for h in head)
            + '</tr></thead><tbody>\n'
            + '\n'.join('<tr>' + ''.join('<td>%s</td>' % c for c in r)
                        + '</tr>' for r in rows)
            + '\n</tbody></table>')


CLOSE = {
 'federal-dissolution-eligibility-checker':
   'Which of the three routes applies turns on two facts the corporation '
   'already knows, and the one that catches people is that property has to be '
   'gone before the articles go in rather than after.',
 'treaty-based-return-checker':
   'A treaty can take the tax to nothing and leave the return exactly where '
   'it was, because the Act asks whether tax would have been payable without '
   'the treaty rather than whether any is payable with it.',
 'section-116-clearance-checker':
   'The person most exposed by a missing certificate is the buyer, who is '
   'liable for the tax and has to go looking for it from a vendor who has '
   'already left.',
 'non-resident-director-checker':
   'Director residency is a corporate law requirement with a corporate law '
   'remedy, and nothing in it reaches the corporate income tax return either '
   'way.',
 'non-resident-gst-registration-checker':
   'Carrying on business in Canada is what decides registration, and a '
   'corporation can be outside the GST system entirely while still owing a '
   'T2 every year.',
}


# ============== 127. Federal dissolution eligibility (CBCA 210) ==============
T127_JS = RBASE + r"""
var out=document.getElementById('out');
function routeTable(mark){
  var ROWS=[
   ['r1','No shares have ever been issued',
    'Resolution of all the directors','Subsection 210(1)'],
   ['r2','Shares issued, and no property and no liabilities remain',
    'Special resolution of the shareholders','Subsection 210(2)'],
   ['r3','Shares issued, and property or liabilities remain',
    'Special resolution authorising the directors, then property distributed '
    +'and liabilities discharged before the articles go in',
    'Subsection 210(3)']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">The corporation</th><th scope="col">What dissolves it</th>'
   +'<th scope="col">Authority</th><th scope="col">Yours</th>'
   +'</tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]+'</td><td>'+ROWS[i][3]
     +'</td><td>'+(ROWS[i][0]===mark?'Yes':'')+'</td></tr>';
  }
  return h+'</tbody></table>';
}
function show(){
  var sh=pick('shares'),pr=pick('prop'),li=pick('liab'),
      cl=pick('classes'),rt=pick('returns'),wait=0;
  if(sh===null){wait++;}
  if(pr===null){wait++;}
  if(li===null){wait++;}
  if(cl===null){wait++;}
  if(rt===null){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the five answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  var route,h;
  if(sh==='n'){route='r1';}
  else if(pr==='n'&&li==='n'){route='r2';}
  else{route='r3';}
  var vote=(cl==='y')
    ?'special resolutions of the holders of each class, whether or not that '
     +'class is otherwise entitled to vote'
    :'a special resolution of the shareholders';
  if(route==='r1'){
    h='<h3>Eligible now, by resolution of all the directors</h3>';
    h+='<p>A corporation that has never issued a share is dissolved under '
     +'subsection 210(1) by resolution of all the directors. No shareholder '
     +'vote is involved, because there are no shareholders, and the property '
     +'and liability questions do not gate this route.</p>';
    if(pr==='y'||li==='y'){
      h+='<p>Something is still recorded as property or as a liability. That '
       +'does not block subsection 210(1), but whatever is there has to go '
       +'somewhere, and a liability left behind outlives the corporation as a '
       +'claim against those who received its property.</p>';
    }
  }else if(route==='r2'){
    h='<h3>Eligible now, by special resolution</h3>';
    h+='<p>Shares have been issued and nothing is left on either side of the '
     +'balance sheet, which is the case subsection 210(2) is written for. It '
     +'is dissolved by '+vote+'. Nothing has to be distributed or discharged '
     +'first, because there is nothing to distribute or discharge.</p>';
  }else{
    h='<h3>Not eligible yet: clear the balance sheet first</h3>';
    var what=(pr==='y'&&li==='y')?'property and liabilities'
            :((pr==='y')?'property':'liabilities');
    h+='<p>Shares have been issued and '+what+' remain, so subsection 210(3) '
     +'applies and it runs in a fixed order. The shareholders pass '+vote
     +' authorising the directors to distribute any property and discharge '
     +'any liabilities. The distributing and discharging then has to be '
     +'finished <em>before</em> the articles of dissolution are sent, not '
     +'after. Sending them first is the ordinary mistake, and it is the one '
     +'the subsection is worded to prevent.</p>';
  }
  h+=routeTable(route);
  h+='<p>Whichever route applies, the articles of dissolution go to the '
   +'Director, who issues a certificate of dissolution. The corporation '
   +'ceases to exist on the date shown on that certificate, and that date is '
   +'what ends its final tax year. Picking a date is therefore also picking a '
   +'filing deadline.</p>';
  if(rt==='n'){
    h+='<p>On the answers given, at least one tax year is still unfiled. The '
     +'Canada Business Corporations Act does not ask about tax returns, so '
     +'this does not stop the corporate law steps. It stops the part that '
     +'matters afterwards: an unfiled year keeps the tax year open, invites a '
     +'demand to file and an arbitrary assessment, and stands in the way of a '
     +'clearance certificate. Dissolving on top of unfiled years does not '
     +'retire them.</p>';
  }else{
    h+='<p>Every year up to the final one has been filed, which is the state '
     +'the clearance request and the account closures are meant to follow. '
     +'The order that works is file, then clearance, then distribute, then '
     +'the articles.</p>';
  }
  h+='<p>'+QUALJS+'</p>';
  h+='<p>Each unfiled year is its own return at '+PRICE_JS+', the final '
   +'short year included. '+NOTNILJS+'</p>';
  h+='<p class="ei-note">'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T127 = dict(
 slug='federal-dissolution-eligibility-checker',
 title='Federal Dissolution Eligibility Checker | Three Routes',
 h1_pre='Federal Dissolution ', h1_span='Eligibility Checker',
 h1='Federal Dissolution Eligibility Checker',
 eyebrow='Dissolution',
 keyword='federal dissolution eligibility',
 seo_title='Federal Dissolution Eligibility Checker',
 seo_desc=('Which of the three Canada Business Corporations Act routes '
           'dissolves your corporation, and what has to be cleared before the '
           'articles go in.'),
 meta=('Whether a federal corporation may be dissolved yet, and which of the '
       'three statutory routes it takes.'),
 tags=['Three routes, one applies', 'Shares issued or never',
       'Property gone before the articles', 'The certificate date ends the year'],
 form=tool('The corporation',
           [yn('shares', 'Has the corporation ever issued shares?'),
            yn('prop', 'Does it still hold any property?'),
            yn('liab', 'Does it still have any liabilities?'),
            yn('classes', 'Has it issued more than one class of shares?'),
            yn('returns', 'Has a T2 been filed for every tax year up to and '
                          'including the final one?')],
           'Answer the five questions above and the route appears here.'),
 js=None,
 sections=[
  ('three-routes', 'Three Routes, and the Facts That Choose Between Them',
   '<p>A federal corporation is not dissolved by deciding to be. The Canada '
   'Business Corporations Act gives three routes, and which one applies is '
   'settled by two facts: whether shares were ever issued, and whether '
   'anything is left on the balance sheet. The routes are not alternatives to '
   'choose between. Exactly one fits.</p>\n'
   + _tbl(['The corporation', 'What dissolves it', 'Authority'],
          [['No shares have ever been issued',
            'Resolution of all the directors', 'Subsection 210(1)'],
           ['Shares issued, and no property and no liabilities remain',
            'Special resolution of the shareholders', 'Subsection 210(2)'],
           ['Shares issued, and property or liabilities remain',
            'Special resolution authorising the directors, then property '
            'distributed and liabilities discharged before the articles go in',
            'Subsection 210(3)']])
   + '\n<p>The first route is the one people do not expect. A shelf company '
   'that was incorporated and then never used has issued nothing, so the '
   'directors can resolve to dissolve it between themselves. No shareholder '
   'meeting arises, because no shareholder does. A numbered company holding a '
   'single common share is in the second or third route instead, and the '
   'single share is the whole difference.</p>\n'
   '<p>More than one class of shares changes the vote rather than the route. '
   'Each class passes its own special resolution, whether or not that class '
   'is otherwise entitled to vote, so a non-voting class gets a vote on this '
   'and only this.</p>'),
  ('order-of-operations', 'The Third Route Runs in a Fixed Order',
   '<p>Subsection 210(3) is the route most corporations are actually in, and '
   'it is the only one with a sequence inside it. The shareholders authorise '
   'the directors to distribute the property and discharge the liabilities. '
   'The distributing and discharging then has to be complete before the '
   'articles of dissolution are sent. The order is in the subsection, and '
   'sending the articles while a bank account is still open is the ordinary '
   'way of getting it wrong.</p>\n'
   '<p>That ordering is also where the tax side attaches. Paying out what is '
   'left to a shareholder is a transaction with a tax character decided years '
   'earlier, which the '
   + a(P_PUC, 'paid-up capital calculator')
   + ' sets out, and distributing property before a clearance certificate '
   'leaves the person who distributed it exposed. The '
   + a(P_CLEAR, 'clearance certificate requirement checker')
   + ' covers that certificate, and the '
   + a(P_CLOSESEQ, 'CRA account closure sequencer')
   + ' covers the order the accounts come down in.</p>\n'
   '<p>The articles go to the Director, who issues a certificate of '
   'dissolution, and the corporation ceases to exist on the date shown on it. '
   'That date is not administrative: it closes the final tax year, which '
   'fixes the final filing deadline. The '
   + a(P_FINAL, 'final T2 return due date calculator')
   + ' takes that date and returns the deadline.</p>'),
  ('what-this-does-not-decide', 'What Eligibility Does Not Settle',
   '<p>Being eligible under the Act is not the same as being finished with '
   'the Canada Revenue Agency, and the two bodies ask different questions. '
   'Nothing in section 210 mentions a tax return. A corporation with four '
   'unfiled years and an empty balance sheet is eligible under subsection '
   '210(2) and is nowhere near ready, because the unfiled years keep those '
   'tax years open indefinitely and block the clearance certificate that '
   'makes distributing safe.</p>\n'
   '<p>So this checker answers the corporate law half. The '
   + a(P_DISSREADY, 'dissolution readiness checker')
   + ' answers the Canada Revenue Agency half, the '
   + a(P_OUTST, 'outstanding returns count checker')
   + ' counts what is missing, and the '
   + a(P_KEEPCOST, 'dissolve or keep filing cost calculator')
   + ' prices dissolving against carrying on. Dissolving without filing does '
   'not retire the years: the '
   + a(P_POSTDISS, 'post-dissolution return checker')
   + ' and the '
   + a(P_REVIVAL, 'corporate revival requirement checker')
   + ' cover what happens when a return is owed by a corporation that no '
   'longer exists. Being struck instead of dissolving is the '
   + a(P_INVOL, 'involuntary dissolution risk checker')
   + ', and the '
   + a(G_FINAL, 'guide to the final T2 and dissolution')
   + ' sets out the whole sequence.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal corporate income tax return for one quiet tax '
   'year, and the final short year is one of those. Filing the articles, the '
   'registry fee and the legal steps sit outside it.</p>\n'
   '<p>' + CLOSE['federal-dissolution-eligibility-checker'] + '</p>'),
 ],
 faq=[
  ('Can a corporation that never issued shares be dissolved by the directors?',
   'Yes. Subsection 210(1) allows a corporation that has not issued any '
   'shares to be dissolved at any time by resolution of all the directors. '
   'All of them, not a majority.'),
  ('What if the corporation has no property and no liabilities?',
   'Subsection 210(2) applies and a special resolution of the shareholders '
   'dissolves it. Where more than one class of shares has been issued, each '
   'class passes its own special resolution.'),
  ('What if property or liabilities are left?',
   'Subsection 210(3) applies. The shareholders authorise the directors to '
   'distribute the property and discharge the liabilities, and that has to be '
   'done before the articles of dissolution are sent.'),
  ('Can the articles be sent first and the bank account closed after?',
   'No. The subsection requires the distribution and discharge to have '
   'happened before the articles go in. Doing it the other way round is the '
   'common error.'),
  ('Do non-voting shares get a vote on dissolution?',
   'Yes. Where more than one class has been issued, the holders of each class '
   'pass a special resolution whether or not that class is otherwise entitled '
   'to vote.'),
  ('When does the corporation actually stop existing?',
   'On the date shown in the certificate of dissolution issued by the '
   'Director. Not the date of the resolution and not the date the articles '
   'were sent.'),
  ('Does the Act require the tax returns to be filed first?',
   'No. Section 210 does not mention tax returns. The Canada Revenue Agency '
   'side is separate, and an unfiled year keeps that tax year open whatever '
   'the registry has done.'),
  ('Does dissolving clear unfiled years?',
   'No. The years remain outstanding, and a return can still be required from '
   'a corporation that has been dissolved. Reviving it is sometimes the only '
   'way to deal with them.'),
  ('Is a clearance certificate the same as eligibility to dissolve?',
   'No. A clearance certificate is about distributing property safely and '
   'protects the person distributing it. Eligibility is about which route '
   'under the Act applies.'),
  ('Does the nil T2 fee cover dissolving the corporation?',
   'No. The fee covers preparing and transmitting the corporate income tax '
   'return for a tax year, including the final short one. Articles of '
   'dissolution and registry fees are outside it.'),
 ],
 related=[
  (P_DISSREADY, 'Dissolution readiness checker'),
  (P_FINAL, 'Final T2 return due date calculator'),
  (P_CLEAR, 'Clearance certificate requirement checker'),
  (P_CLOSESEQ, 'CRA account closure sequencer'),
  (P_POSTDISS, 'Post-dissolution return checker'),
  (P_KEEPCOST, 'Dissolve or keep filing cost calculator'),
 ],
)


# ================ 128. Treaty-based return (ITA 150(1)(a)) ==================
T128_JS = RBASE + r"""
var out=document.getElementById('out');
function trigTable(hits){
  var ROWS=[
   ['res','Resident in Canada at any time in the year',
    'Clause 150(1)(a)(i)(A)'],
   ['cob','Carried on business in Canada at any time in the year',
    'Clause 150(1)(a)(i)(B)'],
   ['tcp','Disposed of taxable Canadian property in the year',
    'Clause 150(1)(a)(i)(D)'],
   ['tre','Tax would have been payable but for a tax treaty',
    'Clause 150(1)(a)(ii)(B)']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">What brings the return</th><th scope="col">Authority</th>'
   +'<th scope="col">Yours</th></tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]+'</td><td>'
     +(hits[ROWS[i][0]]?'Yes':'')+'</td></tr>';
  }
  return h+'</tbody></table>';
}
function show(){
  var rs=pick('resident'),cb=pick('cob'),tc=pick('tcp'),tr=pick('treaty'),
      ye=parse('ye'),wait=0;
  if(rs===null){wait++;}
  if(cb===null){wait++;}
  if(tc===null){wait++;}
  if(tr===null){wait++;}
  if(ye===null){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the five answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  if(ye===undefined){
    out.innerHTML='<p>Enter the tax year end as a date.</p>';return;
  }
  var hits={res:(rs==='y'),cob:(cb==='y'),tcp:(tc==='y'),tre:(tr==='y')},
      n=0,h;
  if(hits.res){n++;}
  if(hits.cob){n++;}
  if(hits.tcp){n++;}
  if(hits.tre){n++;}
  var due=nextBusiness(dueDate(ye));
  if(n===0){
    h='<h3>No return required under subsection 150(1)</h3>';
    h+='<p>None of the four things that bring a corporate return applies on '
     +'the answers given. The corporation is not resident in Canada, did not '
     +'carry on business here, disposed of no taxable Canadian property, and '
     +'no Canadian tax would have been payable even without a treaty. A '
     +'corporation outside all four is outside the filing requirement.</p>';
    h+='<p>That is a narrower result than it looks. Each of the four is '
     +'tested at any time in the year, so one month of activity is enough, '
     +'and whether holding something quiet in Canada amounts to carrying on '
     +'business is its own question.</p>';
  }else if(hits.res){
    h='<h3>A T2 is due '+fmt(due)+'</h3>';
    h+='<p>The corporation is resident in Canada, which is the first clause '
     +'of subsection 150(1) and the end of the enquiry. A resident '
     +'corporation files for every tax year whatever its income was and '
     +'whatever any treaty says, and the only exception in the subsection is '
     +'a registered charity throughout the year.</p>';
    if(hits.tre){
      h+='<p>The treaty answer does not change this. Treaty relief is '
       +'computed on the return; it is not a reason to skip one.</p>';
    }
  }else{
    h='<h3>A T2 is due '+fmt(due)+'</h3>';
    var why=[];
    if(hits.cob){why.push('it carried on business in Canada');}
    if(hits.tcp){why.push('it disposed of taxable Canadian property');}
    if(hits.tre){why.push('Canadian tax would have been payable but for a '
      +'tax treaty');}
    h+='<p>The corporation is not resident in Canada, and the return is '
     +'required because '+why.join(', and because ')+'. Any one of those is '
     +'enough on its own.</p>';
    if(hits.tre){
      h+='<p>This is the case that surprises people. Subparagraph '
       +'150(1)(a)(ii)(B) asks whether tax <em>would be</em> payable but for '
       +'a tax treaty. It is written in the conditional on purpose: the '
       +'treaty is assumed away, the question is asked, and if the answer is '
       +'yes then the return is filed. So a treaty that reduces the Canadian '
       +'tax to nothing leaves the filing obligation standing, and the return '
       +'is where the exemption is claimed rather than something the '
       +'exemption replaces.</p>';
      h+='<p>The one carve-out is narrow and is in the same subparagraph: it '
       +'does not catch a corporation whose only exposure is a disposition of '
       +'taxable Canadian property that is treaty-protected property.</p>';
    }
  }
  h+=trigTable(hits);
  if(n > 0){
    h+='<p>The deadline is six months after the tax year end, which from '
     +fmt(ye)+' is '+fmt(due)+', moved to the next business day where it '
     +'landed on a weekend or a public holiday. A non-resident-owned '
     +'corporation that misses it is charged on the flat and daily basis '
     +'rather than on a percentage of tax, which is why a return showing no '
     +'tax at all still costs something to file late.</p>';
    h+='<p>A return filed to claim a treaty exemption is very often a nil '
     +'return in substance: the income is reported, the exemption is claimed, '
     +'and the tax comes to $0.00. That is a return we file at '+PRICE_JS
     +'.</p>';
  }
  h+='<p>'+NOTNILJS+'</p>';
  h+='<p class="ei-note">'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T128 = dict(
 slug='treaty-based-return-checker',
 title='Treaty-Based Return Checker | Filed Even Where Exempt',
 h1_pre='Treaty-Based ', h1_span='Return Checker',
 h1='Treaty-Based Return Checker',
 eyebrow='Non-Resident',
 keyword='treaty-based return',
 seo_title='Treaty-Based Return Checker',
 seo_desc=('A tax treaty can remove the Canadian tax and leave the T2 due. '
           'Check which clause of subsection 150(1) applies and the date it '
           'falls on.'),
 meta=('Whether a corporation files a T2 where a tax treaty removes the '
       'Canadian tax, and when the return is due.'),
 tags=['Four clauses, any one is enough', 'The treaty is assumed away',
       'Six months after the year end', 'Treaty-protected property excepted'],
 form=tool('The corporation and the year',
           [yn('resident', 'Is the corporation resident in Canada?'),
            yn('cob', 'Did it carry on business in Canada at any time in the '
                      'year?'),
            yn('tcp', 'Did it dispose of taxable Canadian property in the '
                      'year?'),
            yn('treaty', 'Would Canadian tax have been payable for the year '
                         'if no tax treaty applied?'),
            date('ye', 'Tax year end of the corporation')],
           'Answer the four questions and enter the year end above.'),
 js=None,
 sections=[
  ('four-clauses', 'Four Clauses, and Any One of Them Is Enough',
   '<p>Subsection 150(1) does not ask whether a corporation owes tax. It asks '
   'four separate questions, and a yes to any one of them requires the '
   'return. Three are about what the corporation did or was. The fourth is '
   'about what the tax would have been in a world without treaties.</p>\n'
   + _tbl(['What brings the return', 'Authority'],
          [['Resident in Canada at any time in the year',
            'Clause 150(1)(a)(i)(A)'],
           ['Carried on business in Canada at any time in the year',
            'Clause 150(1)(a)(i)(B)'],
           ['Disposed of taxable Canadian property in the year',
            'Clause 150(1)(a)(i)(D)'],
           ['Tax would have been payable but for a tax treaty',
            'Clause 150(1)(a)(ii)(B)']])
   + '\n<p>Each of the first three is tested at any time in the year, so a '
   'single month of business in Canada brings a full year&rsquo;s return. For a '
   'corporation resident in Canada the enquiry stops at the first line: it '
   'files every year, and the subsection&rsquo;s only exception is a '
   'corporation that was a registered charity throughout the year.</p>'),
  ('the-conditional', 'The Clause Written in the Conditional',
   '<p>The fourth clause is the one worth reading twice. It requires the '
   'return where tax under Part I would be, but for a tax treaty, payable for '
   'the year. The verb is conditional on purpose. The treaty is set aside, '
   'the tax is computed as though it did not exist, and if that produces tax '
   'then the return is due &mdash; even though, with the treaty, nothing is '
   'owed.</p>\n'
   '<p>Which turns the intuition around. A visitor reasons that the treaty '
   'exempts the income, so there is nothing to report. The Act reasons that '
   'the exemption is a position taken on a return, and a position nobody '
   'filed is a position nobody took. The return is how the exemption is '
   'claimed, not something the exemption removes.</p>\n'
   '<p>One carve-out sits in the same subparagraph and it is narrow: it does '
   'not reach a corporation whose only exposure is a disposition of taxable '
   'Canadian property that is treaty-protected property. Everything else in '
   'the clause stands, and whether the corporation was carrying on business '
   'here at all is the '
   + a(P_COB, 'carrying on business in Canada checker')
   + ', with the related test in the '
   + a(P_PE, 'permanent establishment checker')
   + '.</p>'),
  ('what-the-return-looks-like', 'What That Return Usually Contains',
   '<p>A return filed because of the treaty clause is frequently nil in '
   'substance. The Canadian-source amounts are reported, the treaty position '
   'is taken, and the tax computed on the return comes to $0.00. Nothing '
   'about that makes it optional, and nothing about it makes it cheaper to '
   'skip: a non-resident-owned corporation that files late is charged on a '
   'flat and daily basis that takes no account of the tax being nil, which '
   'the '
   + a(P_NRPEN, 'non-resident T2 penalty calculator')
   + ' prices.</p>\n'
   '<p>Whether the corporation is caught at all on ownership and place of '
   'incorporation is the '
   + a(P_NRFILE, 'non-resident corporation filing checker')
   + '. The information returns that sit beside the T2 are different tests '
   'again: the '
   + a(P_T1135, 'T1135 foreign property checker')
   + ' runs a cost threshold and the '
   + a(P_T1134, 'T1134 filing requirement checker')
   + ' runs an ownership one. The '
   + a(G_NR, 'guide to non-resident-owned corporation nil filing')
   + ' sets out the surrounding obligations, and the deadline itself is the '
   + a(P_NILDUE, 'nil T2 deadline calculator')
   + '.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal corporate income tax return for one tax year where '
   'the year is nil. A treaty position on a year with Canadian-source income '
   'is not a nil return, and we route that to our sister office rather than '
   'take it at this fee.</p>\n'
   '<p>' + CLOSE['treaty-based-return-checker'] + '</p>'),
 ],
 faq=[
  ('Does a tax treaty remove the obligation to file a T2?',
   'No. Subparagraph 150(1)(a)(ii)(B) requires the return where tax would be '
   'payable but for the treaty. The treaty can take the tax to nothing and '
   'leave the return due.'),
  ('What is a treaty-based return?',
   'A return filed to report Canadian-source amounts and claim relief under a '
   'tax treaty. The tax computed on it is often nil, which is the point of '
   'filing it.'),
  ('Why would the Act ask about tax that is not payable?',
   'Because the exemption is a position taken on a return. Testing the tax '
   'without the treaty is how the Act identifies the corporations that have a '
   'position to take.'),
  ('Is there any exception in that clause?',
   'One, and it is narrow: it does not reach a corporation whose only '
   'exposure is a disposition of taxable Canadian property that is '
   'treaty-protected property.'),
  ('Does a resident corporation need to consider the treaty clause?',
   'No. A corporation resident in Canada at any time in the year is already '
   'required to file by the first clause, so nothing later in the subsection '
   'can change the answer.'),
  ('When is the return due?',
   'Within six months after the end of the tax year, moved to the next '
   'business day where that lands on a weekend or a public holiday.'),
  ('How much of a year does carrying on business in Canada have to cover?',
   'None in particular. The test is whether it happened at any time in the '
   'year, so one month of activity brings a full year of filing.'),
  ('Is a late treaty-based return penalised when no tax is owed?',
   'A non-resident-owned corporation is charged on a flat and daily basis '
   'that does not multiply tax, so a return showing nothing owing still costs '
   'something when it is late.'),
  ('Does an exempt corporation have to file?',
   'The only corporate exception in subsection 150(1.1) is a corporation that '
   'was a registered charity throughout the year. Treaty relief is not that '
   'exception.'),
  ('Does the nil T2 fee cover a treaty-based return?',
   'It covers a nil tax year. Where there is Canadian-source income and a '
   'treaty position to argue, the year is not nil and we route it to our '
   'sister office instead.'),
 ],
 related=[
  (P_NRFILE, 'Non-resident corporation filing checker'),
  (P_COB, 'Carrying on business in Canada checker'),
  (P_PE, 'Permanent establishment checker'),
  (P_NRPEN, 'Non-resident T2 penalty calculator'),
  (P_T1134, 'T1134 filing requirement checker'),
  (P_NILDUE, 'Nil T2 deadline calculator'),
 ],
)


# ================= 129. Section 116 clearance (ITA 116) =====================
T129_JS = RBASE + MONEY_JS + r"""
var RATE=25,NOTIFY=10,REMIT=30;
var out=document.getElementById('out');
function stepTable(certIssued){
  var ROWS=[
   ['The vendor may notify before closing','Subsection 116(1)','Optional'],
   ['The vendor must notify after disposing','Subsection 116(3)',
    'Within 10 days'],
   ['The certificate follows payment or security','Subsections 116(2) and (4)',
    '25 per cent of the gain, or security'],
   ['Without a certificate the purchaser is liable','Subsection 116(5)',
    certIssued?'Not engaged: a certificate was issued'
      :'Remits within 30 days after the month end']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">Step</th><th scope="col">Authority</th>'
   +'<th scope="col">What it requires</th></tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][0]+'</td><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]
     +'</td></tr>';
  }
  return h+'</tbody></table>';
}
function show(){
  var disp=parse('disp'),ce=pick('cert'),no=pick('notice'),
      rawP=document.getElementById('proceeds').value.trim(),
      rawA=document.getElementById('acb').value.trim(),wait=0;
  if(disp===null){wait++;}
  if(rawP===''){wait++;}
  if(rawA===''){wait++;}
  if(ce===null){wait++;}
  if(no===null){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the five answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  if(disp===undefined){
    out.innerHTML='<p>Enter the date of the disposition as a date.</p>';return;
  }
  var pro=parseFloat(rawP),acb=parseFloat(rawA);
  if(isNaN(pro)||isNaN(acb)||0 > pro||0 > acb){
    out.innerHTML='<p>Enter the proceeds and the adjusted cost base as '
     +'figures of zero or more.</p>';return;
  }
  var gain=pro-acb;
  if(0 > gain){gain=0;}
  var payCents=Math.round(gain*RATE);
  var notifyBy=new Date(disp.getTime()+NOTIFY*86400000);
  var eom=u(disp.getUTCFullYear(),disp.getUTCMonth()+1,0);
  var remitBy=new Date(eom.getTime()+REMIT*86400000);
  var h='<h3>Notify by '+fmt(notifyBy)+'</h3>';
  h+='<p>Subsection 116(3) requires the vendor to send the Minister notice of '
   +'the disposition by registered mail not later than ten days after it. '
   +'From '+fmt(disp)+' that is '+fmt(notifyBy)+'. The ten days are counted '
   +'plainly and are not moved for a weekend or a holiday, which is the '
   +'difference between this deadline and a filing deadline.</p>';
  if(no==='y'){
    h+='<p>A notice under subsection 116(1) was sent before closing. That '
     +'route is optional and it is the better one: it is sent before the '
     +'disposition, it names the proposed purchaser and the estimated '
     +'proceeds, and the certificate it produces fixes a certificate limit in '
     +'advance so the purchaser knows at closing what has to be held back.</p>';
  }else{
    h+='<p>No notice was sent before closing. Subsection 116(1) allows one '
     +'and does not require it, so nothing is wrong, but the certificate now '
     +'has to be chased after the fact while the purchaser is already exposed '
     +'under subsection 116(5).</p>';
  }
  if(gain > 0){
    h+='<h3>'+money(payCents)+' buys the certificate</h3>';
    h+='<p>Proceeds of '+money(Math.round(pro*100))+' against an adjusted '
     +'cost base of '+money(Math.round(acb*100))+' is a gain of '
     +money(Math.round(gain*100))+'. Subsections 116(2) and 116(4) issue the '
     +'certificate once the vendor has paid '+RATE+' per cent of that excess '
     +'to the Receiver General, which is '+money(payCents)+', or has given '
     +'the Minister security the Minister finds acceptable. Paying is not the '
     +'tax: it is an amount on account, and the actual liability is settled '
     +'on the return.</p>';
  }else{
    h+='<h3>Nothing to pay for the certificate</h3>';
    h+='<p>The adjusted cost base of '+money(Math.round(acb*100))+' is at '
     +'least the proceeds of '+money(Math.round(pro*100))+', so there is no '
     +'excess for the '+RATE+' per cent to apply to and the amount on account '
     +'is $0.00. The notice under subsection 116(3) is still required, and a '
     +'disposition at or below cost is still a disposition.</p>';
  }
  if(ce==='y'){
    h+='<h3>The purchaser is covered</h3>';
    h+='<p>A certificate under subsection 116(4) has been issued, which is '
     +'one of the two things that takes the purchaser out of subsection '
     +'116(5). No remittance arises from the purchaser and no deadline runs '
     +'against them.</p>';
  }else{
    h+='<h3>The purchaser remits by '+fmt(remitBy)+'</h3>';
    h+='<p>With no certificate issued, subsection 116(5) makes the purchaser '
     +'liable for the tax and requires it to be remitted within thirty days '
     +'after the end of the month in which the property was acquired. For a '
     +'disposition on '+fmt(disp)+' the month ends '+fmt(eom)+' and the '
     +'remittance is due '+fmt(remitBy)+'. The purchaser may then recover it '
     +'from the vendor, which is a good deal easier to write down than to '
     +'do.</p>';
    h+='<p>The purchaser&rsquo;s other escape is reasonable inquiry: the '
     +'subsection does not apply where, after reasonable inquiry, the '
     +'purchaser had no reason to believe the vendor was not resident in '
     +'Canada. That is a standard about what was asked at the time, not a '
     +'presumption, and it is why a purchaser asks.</p>';
  }
  h+=stepTable(ce==='y');
  h+='<p>None of this is the corporate income tax return. A disposition of '
   +'taxable Canadian property is itself one of the things that requires a T2 '
   +'from a non-resident corporation, and that return is due six months after '
   +'the tax year end whatever the section 116 certificate did. The amount '
   +'paid on account is credited there.</p>';
  h+='<p>'+NOTNILJS+'</p>';
  h+='<p class="ei-note">'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T129 = dict(
 slug='section-116-clearance-checker',
 title='Section 116 Clearance Checker | Ten Days and the Certificate',
 h1_pre='Section 116 ', h1_span='Clearance Checker',
 h1='Section 116 Clearance Checker',
 eyebrow='Non-Resident',
 keyword='section 116 clearance certificate',
 seo_desc=('A non-resident disposing of taxable Canadian property notifies '
           'within ten days. Work out the dates and what the certificate '
           'costs.'),
 seo_title='Section 116 Clearance Checker',
 meta=('The section 116 notice dates, the amount that buys the certificate, '
       'and what the purchaser owes without one.'),
 tags=['Ten days to notify', 'Twenty-five per cent of the gain',
       'The purchaser is liable', 'Not the same as a 159(2) clearance'],
 form=tool('The disposition',
           [date('disp', 'Date of the disposition'),
            num('proceeds', 'Proceeds of disposition, in dollars',
                'The amount the property sold for', 0, 999999999, '250000'),
            num('acb', 'Adjusted cost base immediately before, in dollars',
                'The vendor&rsquo;s cost amount', 0, 999999999, '100000'),
            yn('notice', 'Was a notice sent under subsection 116(1) before '
                         'closing?'),
            yn('cert', 'Has a certificate under subsection 116(4) been '
                       'issued?')],
           'Enter the date, the two amounts and the two answers above.'),
 js=None,
 sections=[
  ('two-notices', 'One Notice Is Optional and One Is Not',
   '<p>Section 116 runs on two notices that are easy to mistake for each '
   'other. The first, under subsection 116(1), may be sent before the '
   'disposition: the vendor names the proposed purchaser, describes the '
   'property, estimates the proceeds and states the adjusted cost base. It is '
   'permissive, and the certificate it produces fixes a limit in advance so '
   'the parties know at closing what is held back.</p>\n'
   + _tbl(['Step', 'Authority', 'What it requires'],
          [['The vendor may notify before closing', 'Subsection 116(1)',
            'Optional'],
           ['The vendor must notify after disposing', 'Subsection 116(3)',
            'Within 10 days, by registered mail'],
           ['The certificate follows payment or security',
            'Subsections 116(2) and (4)',
            '25 per cent of the gain, or security the Minister accepts'],
           ['Without a certificate the purchaser is liable',
            'Subsection 116(5)',
            'Remits within 30 days after the end of the month of '
            'acquisition']])
   + '\n<p>The second notice is mandatory. A non-resident who disposes of '
   'taxable Canadian property shall send notice by registered mail not later '
   'than ten days after the disposition. Ten days is short, it is counted '
   'plainly rather than in business days, and it starts at the disposition '
   'rather than at closing paperwork catching up.</p>'),
  ('the-money', 'What the Certificate Costs, and Who Is Really Exposed',
   '<p>The certificate is issued once the vendor has paid twenty-five per '
   'cent of the amount by which the proceeds exceed the adjusted cost base, '
   'or has given the Minister acceptable security. The percentage applies to '
   'the gain rather than to the price, and the payment is on account of tax '
   'rather than the tax itself: what is actually owed is worked out on the '
   'return, and the amount paid is credited against it.</p>\n'
   '<p>The party with the real problem is the buyer. Where no certificate has '
   'been issued, subsection 116(5) makes the purchaser liable for the tax and '
   'requires remittance within thirty days after the end of the month in '
   'which the property was acquired. The purchaser is entitled to recover it '
   'from the vendor, and a vendor who has taken the sale proceeds out of the '
   'country is not an easy person to recover from.</p>\n'
   '<p>Two things take the purchaser out of it. One is a certificate under '
   'subsection 116(4). The other is reasonable inquiry: the subsection does '
   'not apply where, after reasonable inquiry, the purchaser had no reason to '
   'believe the vendor was not resident in Canada. That is a test about what '
   'was asked before closing, which is why the question gets asked at '
   'all.</p>'),
  ('not-the-other-clearance', 'Not the Clearance Certificate on a Wind-Up',
   '<p>Two different certificates on this site both get called clearance and '
   'they have nothing in common beyond the word. Section 116 is about a '
   'non-resident disposing of taxable Canadian property, it is triggered by a '
   'sale, and it protects the purchaser. The certificate under subsection '
   '159(2) is about a representative distributing the property of a '
   'corporation, it is triggered by a wind-up, and it protects the person '
   'distributing. The '
   + a(P_CLEAR, 'clearance certificate requirement checker')
   + ' covers that one, and the '
   + a(P_DISSREADY, 'dissolution readiness checker')
   + ' covers the sequence it belongs to.</p>\n'
   '<p>A disposition of taxable Canadian property is also one of the four '
   'things that bring a corporate return from a non-resident corporation, '
   'which the '
   + a(P_TREATY, 'treaty-based return checker')
   + ' works through, with the '
   + a(P_NRFILE, 'non-resident corporation filing checker')
   + ' on ownership and place of incorporation. Whether the corporation is '
   'carrying on business here is the '
   + a(P_COB, 'carrying on business in Canada checker')
   + ', and the '
   + a(G_NR, 'guide to non-resident-owned corporation nil filing')
   + ' sets out what else follows.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers a quiet tax year. A year with a disposition of taxable Canadian '
   'property in it is not a quiet year, and the section 116 notices are '
   'separate filings on their own dates regardless.</p>\n'
   '<p>' + CLOSE['section-116-clearance-checker'] + '</p>'),
 ],
 faq=[
  ('How long does a non-resident have to notify after a sale?',
   'Not later than ten days after the disposition, by registered mail, under '
   'subsection 116(3). The ten days are counted plainly, not in business '
   'days.'),
  ('Is the notice before closing required?',
   'No. Subsection 116(1) says the vendor may send it at any time before the '
   'disposition. It is optional, and it is the better route because the '
   'certificate limit is fixed before money changes hands.'),
  ('What does the certificate cost?',
   'Twenty-five per cent of the amount by which the proceeds exceed the '
   'adjusted cost base, paid to the Receiver General, or security the '
   'Minister finds acceptable.'),
  ('Is that twenty-five per cent the tax?',
   'No. It is an amount on account. The actual liability is computed on the '
   'return and the amount paid is credited against it.'),
  ('What happens if the property sold at or below cost?',
   'There is no excess for the percentage to apply to, so nothing is payable '
   'for the certificate. The notice under subsection 116(3) is still '
   'required.'),
  ('What is the purchaser liable for?',
   'Where no certificate has been issued, the purchaser is liable for the tax '
   'and remits it within thirty days after the end of the month in which the '
   'property was acquired.'),
  ('Can the purchaser get out of that?',
   'Yes, two ways. A certificate under subsection 116(4), or reasonable '
   'inquiry leaving the purchaser with no reason to believe the vendor was '
   'not resident in Canada.'),
  ('Can the purchaser recover it from the vendor?',
   'The subsection entitles the purchaser to deduct or withhold it, or '
   'otherwise recover it. Whether that works in practice depends on how much '
   'of the price is still in reach.'),
  ('Is this the same as the clearance certificate on a dissolution?',
   'No. That one is under subsection 159(2), it is about distributing a '
   'corporation&rsquo;s property, and it protects the representative '
   'distributing it. Different trigger, different party.'),
  ('Does a section 116 certificate replace the T2?',
   'No. A disposition of taxable Canadian property is one of the things that '
   'requires the return, and the return is due six months after the tax year '
   'end whatever the certificate did.'),
 ],
 related=[
  (P_CLEAR, 'Clearance certificate requirement checker'),
  (P_TREATY, 'Treaty-based return checker'),
  (P_NRFILE, 'Non-resident corporation filing checker'),
  (P_COB, 'Carrying on business in Canada checker'),
  (P_PE, 'Permanent establishment checker'),
  (P_DISSREADY, 'Dissolution readiness checker'),
 ],
)


# =============== 130. Non-resident directors (CBCA 105) =====================
T130_JS = RBASE + r"""
var QUARTER=25,SMALLBOARD=4;
var out=document.getElementById('out');
function resTable(mark){
  var ROWS=[
   ['q','Four directors or more, ordinary business',
    'At least 25 per cent resident Canadians','Subsection 105(3)'],
   ['one','Fewer than four directors, ordinary business',
    'At least one resident Canadian','Subsection 105(3)'],
   ['maj','A prescribed business sector, or a Canadian ownership requirement',
    'A majority resident Canadians','Subsection 105(3.1)']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">The board</th><th scope="col">The requirement</th>'
   +'<th scope="col">Authority</th><th scope="col">Yours</th>'
   +'</tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]+'</td><td>'+ROWS[i][3]
     +'</td><td>'+(ROWS[i][0]===mark?'Yes':'')+'</td></tr>';
  }
  return h+'</tbody></table>';
}
function show(){
  var fe=pick('fed'),se=pick('sector'),
      rawD=document.getElementById('dirs').value.trim(),
      rawR=document.getElementById('rescan').value.trim(),wait=0;
  if(fe===null){wait++;}
  if(se===null){wait++;}
  if(rawD===''){wait++;}
  if(rawR===''){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the four answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  var dirs=parseInt(rawD,10),res=parseInt(rawR,10);
  if(isNaN(dirs)||isNaN(res)||1 > dirs){
    out.innerHTML='<p>Enter the number of directors as one or more, and how '
     +'many are resident Canadians.</p>';return;
  }
  if(res > dirs){
    out.innerHTML='<p>More resident Canadians than directors. Check the two '
     +'figures.</p>';return;
  }
  var h;
  if(fe==='n'){
    h='<h3>The federal rule does not apply</h3>';
    h+='<p>The corporation is not incorporated under the Canada Business '
     +'Corporations Act, so subsection 105(3) is not its rule. Provincial and '
     +'territorial statutes set their own director residency requirements and '
     +'they differ from one another, including whether there is one at all. '
     +'This tool does not state them: the registry pages that carry them '
     +'cannot be read from where this site is built, and a requirement '
     +'guessed at is worse than one looked up. Check the articles and the '
     +'statute of the jurisdiction of incorporation.</p>';
    h+='<p>What does carry over is the part that matters here. Director '
     +'residency is a corporate law requirement wherever it applies, and '
     +'nothing in it changes the corporate income tax return. The T2 is due '
     +'six months after the tax year end for a corporation resident in '
     +'Canada, however its board is composed.</p>';
    h+=resTable('');
  }else{
    var band,need;
    if(se==='y'){band='maj';need=Math.floor(dirs/2)+1;}
    else if(dirs > SMALLBOARD-1){band='q';need=Math.ceil(dirs*QUARTER/100);}
    else{band='one';need=1;}
    var short=need-res;
    if(short > 0){
      h='<h3>Short by '+short+' resident Canadian '
       +(short===1?'director':'directors')+'</h3>';
      h+='<p>With '+dirs+' '+(dirs===1?'director':'directors')+' the Act '
       +'requires '+need+' resident '+(need===1?'Canadian':'Canadians')
       +' and the board has '+res+'. That is a corporate law shortfall, and '
       +'it is fixed by appointing a resident Canadian or by reducing the '
       +'board, not by anything done on a tax return.</p>';
    }else{
      h='<h3>The residency requirement is met</h3>';
      h+='<p>With '+dirs+' '+(dirs===1?'director':'directors')+' the Act '
       +'requires '+need+' resident '+(need===1?'Canadian':'Canadians')
       +' and the board has '+res+'.</p>';
    }
    if(band==='maj'){
      h+='<p>The majority rule in subsection 105(3.1) applies rather than the '
       +'ordinary twenty-five per cent, because the corporation operates in a '
       +'prescribed business sector or is subject to a Canadian ownership or '
       +'control requirement. A majority of '+dirs+' is '+need+'.</p>';
    }else if(band==='one'){
      h+='<p>Subsection 105(3) has a floor for small boards: where a '
       +'corporation has fewer than four directors, at least one of them must '
       +'be a resident Canadian. A quarter of a two-person board would be '
       +'half a director, so the Act states the answer instead of computing '
       +'it.</p>';
    }else{
      h+='<p>At least twenty-five per cent of '+dirs+' directors must be '
       +'resident Canadians, and a part of a director counts as a whole one, '
       +'so the requirement rounds up to '+need+'.</p>';
    }
    h+=resTable(band);
  }
  h+='<p>Who may be a director at all is a separate list in subsection '
   +'105(1), and residency is not on it: a person under eighteen, a person '
   +'who is incapable, anything that is not an individual, and a person who '
   +'has the status of bankrupt are disqualified. A non-resident is none of '
   +'those.</p>';
  h+='<p>Nothing here touches the return. A corporation resident in Canada '
   +'files a T2 for every tax year whoever sits on its board, and a quiet '
   +'year is filed at '+PRICE_JS+'. Non-resident ownership does change what a '
   +'late return costs, which is a different question from who the directors '
   +'are.</p>';
  h+='<p>'+NOTNILJS+'</p>';
  h+='<p class="ei-note">'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T130 = dict(
 slug='non-resident-director-checker',
 title='Non-Resident Director Checker | Twenty-Five Per Cent',
 h1_pre='Non-Resident ', h1_span='Director Checker',
 h1='Non-Resident Director Checker',
 eyebrow='Registry',
 keyword='non-resident director',
 seo_title='Non-Resident Director Checker',
 seo_desc=('The Canada Business Corporations Act wants a quarter of the board '
           'resident Canadian. Check your board against it, and what it means '
           'for the T2.'),
 meta=('How many resident Canadian directors a federal corporation needs, and '
       'why it changes nothing on the corporate return.'),
 tags=['Twenty-five per cent of the board', 'Under four, at least one',
       'A majority in some sectors', 'No effect on the T2'],
 form=tool('The board',
           [yn('fed', 'Is the corporation incorporated federally under the '
                      'Canada Business Corporations Act?'),
            num('dirs', 'How many directors are there?',
                'Count every director currently in office', 1, 100, '2'),
            num('rescan', 'How many of them are resident Canadians?',
                'Zero is a valid answer', 0, 100, '1'),
            yn('sector', 'Does the corporation operate in a prescribed '
                         'business sector, or is it subject to a Canadian '
                         'ownership or control requirement?')],
           'Answer the two questions and enter the two counts above.'),
 js=None,
 sections=[
  ('the-requirement', 'A Quarter of the Board, With a Floor Under It',
   '<p>The Canada Business Corporations Act asks for Canadian residency on '
   'part of the board, and the fraction is small. At least twenty-five per '
   'cent of the directors of a corporation must be resident Canadians. '
   'Because a quarter of a small board is a fraction of a person, the same '
   'subsection puts a floor under it: where a corporation has fewer than four '
   'directors, at least one must be a resident Canadian.</p>\n'
   + _tbl(['The board', 'The requirement', 'Authority'],
          [['Four directors or more, ordinary business',
            'At least 25 per cent resident Canadians', 'Subsection 105(3)'],
           ['Fewer than four directors, ordinary business',
            'At least one resident Canadian', 'Subsection 105(3)'],
           ['A prescribed business sector, or a Canadian ownership '
            'requirement',
            'A majority resident Canadians', 'Subsection 105(3.1)']])
   + '\n<p>So a sole director of a federal corporation has to be a resident '
   'Canadian, and so does one of two. A board of four needs one; a board of '
   'eight needs two. Some sectors are stricter: where the corporation '
   'operates in a prescribed business sector, or is required to attain or '
   'maintain a level of Canadian ownership or control, a majority of the '
   'directors must be resident Canadians.</p>'),
  ('who-may-serve', 'Residency Is Not a Disqualification',
   '<p>Two separate questions get run together. Whether a person may be a '
   'director at all is a short list, and residency is not on it: a person '
   'under eighteen, a person who is incapable, anything that is not an '
   'individual, and a person who has the status of bankrupt are disqualified '
   'from being a director. A non-resident is none of those and may serve.</p>\n'
   '<p>The residency rule is about the composition of the board rather than '
   'the eligibility of a person. A corporation with three non-resident '
   'directors has not appointed anybody it was forbidden to appoint; it has a '
   'board that does not meet the proportion the Act wants. The remedy is '
   'corporate: appoint a resident Canadian, or reduce the board so the floor '
   'is satisfied. Changing the directors is itself a registry filing, which '
   'the '
   + a(P_NOTICE, 'notice of change requirement checker')
   + ' covers, and the annual return reports the board as it stands, which '
   'is the '
   + a(P_FEDAR, 'federal annual return anniversary calculator')
   + '.</p>'),
  ('nothing-to-do-with-the-t2', 'None of This Reaches the Tax Return',
   '<p>The reason this page exists is the inference people draw from it. A '
   'corporation whose directors all live abroad is assumed to have become '
   'something else for tax purposes, and it has not. Residency of directors '
   'is a Canada Business Corporations Act requirement with a corporate '
   'remedy. A corporation resident in Canada files a T2 for every tax year, '
   'and the composition of its board is not one of the things the filing '
   'requirement turns on.</p>\n'
   '<p>What non-resident involvement does change is narrower and sits '
   'elsewhere. Where the corporation is owned by non-residents, a late return '
   'is charged on a flat and daily basis rather than as a percentage of tax, '
   'which the '
   + a(P_NRPEN, 'non-resident T2 penalty calculator')
   + ' prices and which is the reason a nil year still costs something to '
   'file late. Whether the corporation is caught by Canadian filing at all is '
   'the '
   + a(P_NRFILE, 'non-resident corporation filing checker')
   + '. What a director can be assessed for personally is the '
   + a(P_DIRLIAB, 'director liability exposure checker')
   + ', and the records the corporation keeps about its own people are the '
   + a(P_SHREG, 'shareholder register completeness checker')
   + '. The '
   + a(G_AR, 'guide to provincial and federal annual returns')
   + ' covers the filings the board shows up in.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the corporate income tax return for one quiet tax year, '
   'whoever the directors are and wherever they live. Appointing directors '
   'and filing notices of change are registry matters outside it.</p>\n'
   '<p>' + CLOSE['non-resident-director-checker'] + '</p>'),
 ],
 faq=[
  ('How many directors of a federal corporation must be resident Canadians?',
   'At least twenty-five per cent of them. Where the corporation has fewer '
   'than four directors, at least one must be a resident Canadian.'),
  ('Does a sole director have to be a resident Canadian?',
   'Under the Canada Business Corporations Act, yes. A board of one is fewer '
   'than four, so the floor of one resident Canadian applies to that single '
   'director.'),
  ('Can a non-resident be a director at all?',
   'Yes. The disqualifications are being under eighteen, being incapable, not '
   'being an individual, and having the status of bankrupt. Residency is not '
   'among them.'),
  ('Is the requirement ever higher than a quarter?',
   'Yes. Where the corporation operates in a prescribed business sector or is '
   'subject to a Canadian ownership or control requirement, a majority of the '
   'directors must be resident Canadians.'),
  ('Does a quarter round up or down?',
   'Up, in the sense that the requirement is a number of whole directors. A '
   'board of six needs two resident Canadians rather than one and a half.'),
  ('What happens if the board does not meet it?',
   'It is a corporate law shortfall with a corporate remedy: appoint a '
   'resident Canadian or change the size of the board. Nothing about it is '
   'settled on a tax return.'),
  ('Do provincial corporations have the same rule?',
   'Not necessarily. Each province and territory sets its own requirement and '
   'they differ, including on whether one exists. Check the statute of the '
   'jurisdiction of incorporation.'),
  ('Does having non-resident directors change the T2 filing obligation?',
   'No. A corporation resident in Canada files for every tax year whoever '
   'sits on its board.'),
  ('Does it change what a late return costs?',
   'Not by itself. Non-resident ownership is what brings the flat daily '
   'charge on a late return, and ownership is a different question from who '
   'the directors are.'),
  ('Does the nil T2 fee cover appointing a director?',
   'No. The fee covers the corporate income tax return for a tax year. '
   'Appointments and notices of change are registry filings outside it.'),
 ],
 related=[
  (P_FEDAR, 'Federal annual return anniversary calculator'),
  (P_NOTICE, 'Notice of change requirement checker'),
  (P_DIRLIAB, 'Director liability exposure checker'),
  (P_NRFILE, 'Non-resident corporation filing checker'),
  (P_NRPEN, 'Non-resident T2 penalty calculator'),
  (P_SHREG, 'Shareholder register completeness checker'),
 ],
)


# ========= 131. Non-resident GST registration (ETA 240 and 148) =============
T131_JS = RBASE + MONEY_JS + r"""
var SMALL=30000;
var out=document.getElementById('out');
function regTable(mark){
  var ROWS=[
   ['nosupply','No taxable supply made in Canada in a commercial activity',
    'Outside subsection 240(1) altogether','Subsection 240(1)'],
   ['nrnobus','A non-resident carrying on no business in Canada',
    'Excepted from registering','Paragraph 240(1)(c)'],
   ['small','A small supplier','Excepted from registering',
    'Paragraph 240(1)(a)'],
   ['must','Taxable supplies in Canada above the threshold',
    'Required to be registered','Subsection 240(1)']];
  var h='<table class="ei-tbl"><thead><tr>'
   +'<th scope="col">The corporation</th><th scope="col">Where that leaves it</th>'
   +'<th scope="col">Authority</th><th scope="col">Yours</th>'
   +'</tr></thead><tbody>';
  for(var i=0;i!==ROWS.length;i++){
    h+='<tr><td>'+ROWS[i][1]+'</td><td>'+ROWS[i][2]+'</td><td>'+ROWS[i][3]
     +'</td><td>'+(ROWS[i][0]===mark?'Yes':'')+'</td></tr>';
  }
  return h+'</tbody></table>';
}
function show(){
  var nr=pick('nres'),cb=pick('cob'),su=pick('supply'),pe=pick('pe'),
      rawV=document.getElementById('rev').value.trim(),wait=0;
  if(nr===null){wait++;}
  if(cb===null){wait++;}
  if(su===null){wait++;}
  if(pe===null){wait++;}
  if(rawV===''){wait++;}
  if(wait > 0){
    out.innerHTML='<p>'+wait+' of the five answers '
     +(wait===1?'is':'are')+' still to come.</p>';return;
  }
  var rev=parseFloat(rawV);
  if(isNaN(rev)||0 > rev){
    out.innerHTML='<p>Enter the worldwide taxable supplies as a figure of '
     +'zero or more.</p>';return;
  }
  var band,h;
  if(su==='n'){band='nosupply';}
  else if(nr==='y'&&cb==='n'){band='nrnobus';}
  else if(rev > SMALL){band='must';}
  else{band='small';}
  if(band==='nosupply'){
    h='<h3>Subsection 240(1) is not engaged</h3>';
    h+='<p>Registration follows from making a taxable supply in Canada in the '
     +'course of a commercial activity carried on in Canada. On the answers '
     +'given there is no such supply, so the requirement does not arise and '
     +'the exceptions do not need to be reached. A corporation that holds '
     +'something and sells nothing is in this position.</p>';
  }else if(band==='nrnobus'){
    h='<h3>Excepted: a non-resident carrying on no business in Canada</h3>';
    h+='<p>Paragraph 240(1)(c) takes a non-resident person who does not carry '
     +'on any business in Canada out of the requirement outright. The figure '
     +'entered does not matter to this result and neither does the '
     +'threshold: the exception is about the absence of business in Canada '
     +'rather than about size.</p>';
    h+='<p>Whether the corporation carries on business in Canada is therefore '
     +'the whole question, and it is a question with its own answer rather '
     +'than an obvious one. Holding a bank account, owning an asset and '
     +'staying registered are not the same as carrying on business.</p>';
  }else if(band==='small'){
    h='<h3>Excepted as a small supplier</h3>';
    h+='<p>Worldwide taxable supplies of '+money(Math.round(rev*100))+' over '
     +'the four preceding calendar quarters do not exceed '+money(SMALL*100)
     +', so paragraph 240(1)(a) applies and registration is not required. '
     +'Note what is being measured: the threshold counts taxable supplies '
     +'made inside or outside Canada, so it is a worldwide figure rather than '
     +'a Canadian one, and it is tested over four quarters rather than over a '
     +'fiscal year.</p>';
    h+='<p>A public service body has a higher figure of '+money(50000*100)
     +'. Most corporations this site serves are nowhere near either, because '
     +'a dormant corporation makes no supplies at all.</p>';
  }else{
    h='<h3>Required to be registered</h3>';
    h+='<p>There are taxable supplies in Canada in the course of a commercial '
     +'activity, and worldwide taxable supplies of '
     +money(Math.round(rev*100))+' over the four preceding calendar quarters '
     +'exceed '+money(SMALL*100)+'. No exception in subsection 240(1) '
     +'applies, so registration is required rather than optional.</p>';
    if(nr==='y'&&pe==='n'){
      h+='<h3>And security has to be posted</h3>';
      h+='<p>Subsection 240(6) applies to a person who is not resident in '
       +'Canada, does not have a permanent establishment in Canada, and '
       +'applies or is required to be registered. Such a person shall give '
       +'and then maintain security that they will pay or remit everything '
       +'payable, in an amount and a form satisfactory to the Minister. The '
       +'Act fixes no figure for it, so this tool states none: the amount is '
       +'the Minister&rsquo;s to set. Failing to give or maintain it has '
       +'consequences of its own under subsection 240(7).</p>';
    }else if(nr==='y'){
      h+='<p>A permanent establishment in Canada keeps the corporation out of '
       +'the security requirement in subsection 240(6), which applies to a '
       +'non-resident registrant without one.</p>';
    }
  }
  h+=regTable(band);
  h+='<p>None of this decides the corporate income tax return, and the two '
   +'are often assumed to move together. A corporation can be outside the GST '
   +'system entirely &mdash; no supplies, no registration, no account &mdash; '
   +'and still owe a T2 for every tax year until it is dissolved. A quiet '
   +'year is filed at '+PRICE_JS+'.</p>';
  if(band==='must'){
    h+='<p>Going the other way, a registered account brings its own returns '
     +'on its own frequency, and those are due even for a period with nothing '
     +'in it. A nil GST/HST return is still a return.</p>';
  }
  h+='<p>'+NOTNILJS+'</p>';
  h+='<p class="ei-note">'+DISC_JS+'</p>';
  out.innerHTML=h;
}
"""

T131 = dict(
 slug='non-resident-gst-registration-checker',
 title='Non-Resident GST Registration Checker | Business in Canada',
 h1_pre='Non-Resident GST ', h1_span='Registration Checker',
 h1='Non-Resident GST Registration Checker',
 eyebrow='GST/HST',
 keyword='non-resident gst registration',
 seo_title='Non-Resident GST Registration Checker',
 seo_desc=('A non-resident carrying on no business in Canada is excepted '
           'outright. Check which paragraph of subsection 240(1) applies to '
           'your corporation.'),
 meta=('Whether a non-resident corporation has to register for GST/HST, and '
       'when security has to be posted.'),
 tags=['Business in Canada decides it', 'Thirty thousand, worldwide',
       'Security without an establishment', 'Separate from the T2'],
 form=tool('The corporation and its supplies',
           [yn('nres', 'Is the corporation a non-resident of Canada?'),
            yn('cob', 'Does it carry on any business in Canada?'),
            yn('supply', 'Does it make taxable supplies in Canada in the '
                         'course of a commercial activity?'),
            num('rev', 'Worldwide taxable supplies over the last four '
                       'calendar quarters, in dollars',
                'Supplies made inside or outside Canada', 0, 999999999, '0'),
            yn('pe', 'Does it have a permanent establishment in Canada?')],
           'Answer the four questions and enter the figure above.'),
 js=None,
 sections=[
  ('what-starts-it', 'Registration Starts With a Supply, Not With a Presence',
   '<p>The requirement is narrower than it is usually read. Every person who '
   'makes a taxable supply in Canada in the course of a commercial activity '
   'engaged in by the person in Canada is required to be registered. Both '
   'halves matter: a taxable supply made in Canada, and a commercial activity '
   'carried on in Canada. A corporation that makes no supplies is not in the '
   'subsection at all, and nothing about owning something here puts it '
   'there.</p>\n'
   + _tbl(['The corporation', 'Where that leaves it', 'Authority'],
          [['No taxable supply made in Canada in a commercial activity',
            'Outside subsection 240(1) altogether', 'Subsection 240(1)'],
           ['A non-resident carrying on no business in Canada',
            'Excepted from registering', 'Paragraph 240(1)(c)'],
           ['A small supplier', 'Excepted from registering',
            'Paragraph 240(1)(a)'],
           ['Taxable supplies in Canada above the threshold',
            'Required to be registered', 'Subsection 240(1)']])
   + '\n<p>The third paragraph of the exceptions is the decisive one for a '
   'non-resident. A non-resident person who does not carry on any business in '
   'Canada is excepted outright, whatever the figures are. So the enquiry '
   'collapses into one question, and it is the question the '
   + a(P_COB, 'carrying on business in Canada checker')
   + ' exists for.</p>'),
  ('the-threshold-and-the-security', 'A Worldwide Threshold, and Security',
   '<p>The small supplier exception is measured in a way that catches people '
   'out. The threshold is $30,000 of consideration for taxable supplies over '
   'the four calendar quarters immediately preceding, and those supplies are '
   'counted whether they were made inside or outside Canada. It is a '
   'worldwide figure tested over a rolling four quarters, not Canadian '
   'revenue in a fiscal year. A public service body gets $50,000 '
   'instead.</p>\n'
   '<p>Where registration is required and the corporation is a non-resident '
   'without a permanent establishment in Canada, a further requirement '
   'arrives: it shall give and then maintain security that it will pay or '
   'remit everything payable, in an amount and a form satisfactory to the '
   'Minister. The Act sets no figure, so no figure is stated here. A '
   'permanent establishment in Canada takes the corporation out of that '
   'requirement, and whether it has one is the '
   + a(P_PE, 'permanent establishment checker')
   + '.</p>\n'
   '<p>Registration once made brings returns with it on a frequency the '
   + a(P_GSTFREQ, 'GST/HST filing frequency calculator')
   + ' works out, and a period with nothing in it still produces a return, '
   'which is the '
   + a(P_GSTNIL, 'GST/HST nil filing checker')
   + '. Closing the account rather than filing forever is the '
   + a(P_GSTCLOSE, 'GST/HST account closure checker')
   + '.</p>'),
  ('separate-from-the-return', 'The GST Account and the T2 Are Not Linked',
   '<p>These are two systems that share a business number and almost nothing '
   'else. A corporation can sit entirely outside the GST system &mdash; no '
   'supplies, no registration, no account &mdash; and still owe a corporate '
   'income tax return for every tax year until it is dissolved. The T2 '
   'obligation does not run on supplies, on registration or on revenue, and '
   'the '
   + a(P_T2REQ, 'T2 filing requirement checker')
   + ' runs the test it does turn on.</p>\n'
   '<p>The reverse trips people up more often. Closing a GST account is '
   'sometimes taken as closing the corporation&rsquo;s obligations, and it '
   'closes one account. The '
   + a(P_GSTREG, 'GST/HST registration requirement checker')
   + ' runs the ordinary resident threshold, the '
   + a(P_PAYCLOSE, 'payroll account closure checker')
   + ' covers the other account a dormant corporation often still holds, and '
   'the '
   + a(G_ACCTS, 'guide to CRA accounts on a dormant corporation')
   + ' puts the set of them in order.</p>\n'
   '<p>' + a(COST, 'Nil T2 filing at ' + PRICE)
   + ' covers the federal corporate income tax return for one quiet tax '
   'year. GST/HST returns, registration and any security the Minister '
   'requires are separate filings and sit outside that fee.</p>\n'
   '<p>' + CLOSE['non-resident-gst-registration-checker'] + '</p>'),
 ],
 faq=[
  ('Does a non-resident corporation have to register for GST/HST?',
   'Only where it makes a taxable supply in Canada in the course of a '
   'commercial activity carried on in Canada. A non-resident carrying on no '
   'business in Canada is excepted outright.'),
  ('Which paragraph gives that exception?',
   'Paragraph 240(1)(c). It excepts a non-resident person who does not carry '
   'on any business in Canada, whatever the amounts involved.'),
  ('What is the small supplier threshold?',
   '$30,000 of consideration for taxable supplies over the four calendar '
   'quarters immediately preceding. A public service body gets $50,000.'),
  ('Is the threshold measured on Canadian sales only?',
   'No. It counts taxable supplies made inside or outside Canada, so it is a '
   'worldwide figure. That is the part most often got wrong.'),
  ('Is it measured over a fiscal year?',
   'No. It runs over the four calendar quarters immediately preceding the '
   'quarter in question, so it moves every three months.'),
  ('When does a non-resident have to post security?',
   'Where it is not resident in Canada, has no permanent establishment in '
   'Canada, and applies or is required to be registered. It has to give and '
   'then maintain that security.'),
  ('How much security is required?',
   'An amount and a form satisfactory to the Minister. The Act states no '
   'figure, so neither does this tool.'),
  ('Does a permanent establishment in Canada avoid the security?',
   'Yes. The requirement applies to a non-resident registrant without a '
   'permanent establishment in Canada.'),
  ('Does being outside GST mean no T2 is due?',
   'No. The corporate income tax return does not run on supplies or '
   'registration. A corporation resident in Canada files every year until it '
   'is dissolved.'),
  ('Does the nil T2 fee cover GST/HST returns?',
   'No. The fee covers the corporate income tax return for a tax year. '
   'GST/HST registration and returns are separate filings outside it.'),
 ],
 related=[
  (P_GSTREG, 'GST/HST registration requirement checker'),
  (P_COB, 'Carrying on business in Canada checker'),
  (P_PE, 'Permanent establishment checker'),
  (P_GSTNIL, 'GST/HST nil filing checker'),
  (P_GSTCLOSE, 'GST/HST account closure checker'),
  (P_PAYCLOSE, 'Payroll account closure checker'),
 ],
)


TOOLS21 = [T127, T128, T129, T130, T131]
_JS21 = [T127_JS, T128_JS, T129_JS, T130_JS, T131_JS]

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

for _t, _js in zip(TOOLS21, _JS21):
    assert OVERFLOW_WAS in _js, (
        '%s: the overflow price moved; re-check the shadow' % _t['slug'])
    _t['js'] = (_js + wire(_t['form'])).replace(OVERFLOW_WAS, OVERFLOW_NOW)

# ---- the contract ------------------------------------------------------
_LIVE = {f[:-5] for f in os.listdir(HERE) if f.endswith('.html')}
_THIS = {t['slug'] for t in TOOLS21}
_EARLIER = _LIVE - _THIS
assert len(_EARLIER) >= 126, (
    'expected at least the 126 tools of batches 1 to 20, found %d'
    % len(_EARLIER))
PUBLISHED = _THIS <= _LIVE

_PLAN = io.open(os.path.join(HERE, '..', '..', 'docs',
                             'corpnilfilingfor300-seo-website-plan.md'),
                encoding='utf-8').read()
for t in TOOLS21:
    assert '\n/%s/\n' % t['slug'] in _PLAN, (
        '%s is not an Appendix A URL' % t['slug'])

# Every statutory figure this batch states has a row in docs/statutory-sources.md.
# The batch 20 entry claimed the plan carried its figures and it did not, so the
# claim is now checked by the build rather than written in prose.
_SRC = io.open(os.path.join(HERE, '..', '..', 'docs', 'statutory-sources.md'),
               encoding='utf-8').read()
for _cite in ('210(1)', '210(2)', '210(3)', '210(6)', '150(1)(a)(ii)(B)',
              '116(3)', '116(5)', '105(3)', '105(3.1)', '105(1)',
              '240(1)(c)', '240(6)', '148(1)'):
    assert _cite in _SRC, '%s is cited by this batch but has no source row' % _cite

for t in TOOLS21:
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

assert len({t['slug'] for t in TOOLS21}) == len(TOOLS21), 'slug clash'
assert len({t['seo_title'] for t in TOOLS21}) == len(TOOLS21), 'seo title clash'
assert len({t['seo_desc'] for t in TOOLS21}) == len(TOOLS21), 'desc clash'
assert len({t['keyword'] for t in TOOLS21}) == len(TOOLS21), 'keyword clash'
assert len({t['h1'] for t in TOOLS21}) == len(TOOLS21), 'h1 clash'


if __name__ == '__main__':
    import build_f2
    build_f2.TODAY, build_f2.ISO = TODAY, ISO
    build_f2.PRICE = PRICE
    recs = []
    for t in TOOLS21:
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
    json.dump(recs, io.open(os.path.join(HERE, 'f2u-manifest.json'), 'w',
                            encoding='utf-8'), ensure_ascii=False, indent=1)
    for r in recs:
        print('%-52s %6d bytes' % (r['slug'], len(r['content'].encode())))

// Renders every batch 20 result screen in a DOM stub and asserts on the text a
// visitor reads. Harness unchanged from batches 15 through 19; see
// test_f2o_dom.js for where it came from.
//
// Every money figure below is worked out by hand from the statute, and every
// date by hand from the calendar, not from the page's own arithmetic. Batch 17
// shipped a build whose penalty band array had its columns transposed: every
// sentence read correctly and only the arithmetic was wrong. That is the class
// of defect these assertions exist for, which is why none of them is a loose
// substring like "165(1)".
const fs = require('fs');
let pass = 0, fail = 0;

function render(slug, vals) {
  const html = fs.readFileSync(slug + '.html', 'utf8');
  const i = html.lastIndexOf('<script>'), j = html.indexOf('</script>', i);
  let src = html.slice(i + 8, j);
  // Expose show() so it can be called without an event.
  src = src.replace(/\}\)\(\);\s*$/, 'globalThis.__show=show;})();');
  if (!/__show/.test(src)) throw new Error(slug + ': could not reach show()');

  const els = {}, out = { className: '', innerHTML: '' };
  Object.keys(vals).forEach(function (id) {
    els[id] = { id: id, value: String(vals[id]), className: '', innerHTML: '',
                addEventListener: function () {} };
  });
  global.document = {
    getElementById: function (id) {
      if (id === 'out') return out;
      if (!(id in els)) return null;      // the real DOM returns null
      return els[id];
    },
    querySelector: function (sel) {
      const m = /name="([^"]+)"/.exec(sel || '');
      if (m && vals[m[1]] !== undefined) return { value: String(vals[m[1]]) };
      return null;
    },
    querySelectorAll: function () { return []; }
  };
  global.window = global;
  new Function(src)();
  globalThis.__show();
  return out.innerHTML;
}

function text(h) {
  return h.replace(/<\/t[dh]>/g, ' | ').replace(/<[^>]+>/g, ' ')
          .replace(/&#8217;/g, "'").replace(/&rsquo;/g, "'")
          .replace(/&#8212;/g, '-').replace(/&mdash;/g, '-')
          .replace(/\s+/g, ' ').trim();
}

// A radio question is left UNANSWERED by omitting its name from vals. Passing
// null does not work: the stub only treats a name as unanswered when it is
// undefined, so vals.demand = null returns the string "null" as the value and
// the page reads it as an answer. Recorded in batch 19 after three assertions
// were written that way and all three failed against correct pages.
//
// A DATE field is different: parse() reads .value off the element, so the key
// has to be present. An unanswered date is the empty string, never omitted,
// or the page throws on a null element.
function check(slug, vals, want, notWant) {
  let t;
  try { t = text(render(slug, vals)); }
  catch (e) { console.log('THREW  ' + slug + ' ' + JSON.stringify(vals) + ': ' + e.message); fail++; return; }
  let ok = true;
  (want || []).forEach(function (w) {
    if (t.indexOf(w) === -1) { console.log('MISSING ' + slug + ' ' + JSON.stringify(vals) + '\n  want: ' + w + '\n  got:  ' + t.slice(0, 300)); ok = false; }
  });
  (notWant || []).forEach(function (w) {
    if (t.indexOf(w) !== -1) { console.log('PRESENT ' + slug + ' ' + JSON.stringify(vals) + '\n  must not contain: ' + w); ok = false; }
  });
  ['undefined', 'NaN', 'null'].forEach(function (w) {
    if (t.indexOf(w) !== -1) { console.log('BAD TOKEN ' + slug + ' ' + JSON.stringify(vals) + ': ' + w + '\n  ' + t.slice(0, 300)); ok = false; }
  });
  const h = render(slug, vals);
  if (/<tbody>\s*<\/tbody>/.test(h)) {
    console.log('EMPTY TABLE ' + slug + ' ' + JSON.stringify(vals)); ok = false;
  }
  for (const tag of ['table', 'tbody', 'thead', 'tr']) {
    const o = (h.match(new RegExp('<' + tag + '[ >]', 'g')) || []).length;
    const c = (h.match(new RegExp('</' + tag + '>', 'g')) || []).length;
    if (o !== c) {
      console.log('UNBALANCED <' + tag + '> ' + slug + ' ' + JSON.stringify(vals)
                  + ': ' + o + ' open, ' + c + ' closed');
      ok = false;
    }
  }
  if (ok) pass++; else fail++;
}

// A decoy must FAIL. Each one is a real defect this harness has to bite on:
// if a decoy passes, the harness is not testing what it claims to.
function decoy(name, fn) {
  const realLog = console.log, p0 = pass, f0 = fail;
  console.log = function () {};
  try { fn(); } catch (e) { /* a throw is a failure too */ }
  console.log = realLog;
  const bit = fail > f0;
  pass = p0; fail = f0;
  if (bit) { pass++; } else { console.log('DECOY NOT CAUGHT: ' + name); fail++; }
}

// Two of the five tools count from today, so their expectations are derived
// here with the same calendar rather than hard-coded to one run date. The page
// builds today() out of local date components, so this does the same.
function iso(offsetDays) {
  const n = new Date();
  const d = new Date(Date.UTC(n.getFullYear(), n.getMonth(), n.getDate())
                     + offsetDays * 86400000);
  return d.toISOString().slice(0, 10);
}

// ============ 122. Which clock a CRA letter starts
// Subsection 165(1) gives ninety days from the date of a notice; a demand or
// an information request runs the days printed on the letter; a collections
// letter starts no clock of its own. Every count lands on the next business
// day where it falls on a weekend or one of the nine statutory holidays.
const L = 'cra-letter-response-deadline-calculator';

// January 5, 2026 + 90 days = April 5, 2026, which is Easter Sunday that year,
// so the date to act by is Monday April 6. The 30 in the days field is read
// off the letter and a notice of assessment does not use it.
check(L, { ltrdate: '2026-01-05', kind: 'a', days: '30' },
      ['April 6, 2026',
       'ninety days from the date of the notice, under subsection 165(1)',
       'a Monday',
       'Ninety days is the objection window',
       'A notice of assessment or reassessment | Subsection 165(1)'],
      ['30 days from the date on the letter',
       'A demand to file is an instruction']);

// A demand to file dated March 2, 2026 allowing 30 days: April 1, 2026, a
// Wednesday, no shift.
check(L, { ltrdate: '2026-03-02', kind: 'd', days: '30' },
      ['April 1, 2026',
       '30 days from the date on the letter',
       'a Wednesday',
       'A demand to file is an instruction with a date attached'],
      ['subsection 165(1)', 'ninety days from the date of the notice']);

// A request for information dated May 1, 2020 allowing 15 days counts to
// Saturday May 16; May 18 is Victoria Day that year, so it lands on Tuesday
// May 19, which is in the past.
check(L, { ltrdate: '2020-05-01', kind: 'r', days: '15' },
      ['May 19, 2020',
       '15 days from the date on the letter',
       'a Tuesday',
       'That date has passed',
       'A request for information is answered with what it asks for'],
      ['Ninety days is the objection window']);

// A date still ahead reports both counts rather than a passed window.
check(L, { ltrdate: iso(2), kind: 'd', days: '30' },
      ['the date to act by is', 'calendar day', 'business day'],
      ['That date has passed', 'That date is today']);

// A letter that names no days cannot be counted, and must not invent a date.
check(L, { ltrdate: '2026-03-02', kind: 'd', days: '0' },
      ['This letter carries its own date rather than a statutory one',
       'a demand to file commonly allows about thirty',
       'A demand to file | Subsection 150(2)'],
      ['the date to act by is', 'A demand to file is an instruction']);

// A collections letter starts no clock, whatever the days field says.
check(L, { ltrdate: '2026-03-02', kind: 'c', days: '30' },
      ['No window of its own',
       'A collections letter does not start a clock',
       'the clock that mattered ran from the notice of assessment',
       'The order matters at this stage'],
      ['the date to act by is', '30 days from the date on the letter']);

// The price line and the not-nil qualification ride every answered screen.
check(L, { ltrdate: '2026-03-02', kind: 'd', days: '30' },
      ['ordinary nil return at $300.00 plus applicable sales tax per tax year',
       'each unfiled year is its own return at that fee']);

// Unanswered questions produce no date.
check(L, { ltrdate: '', days: '' },
      ['3 of the three answers are still to come'],
      ['the date to act by is']);
check(L, { ltrdate: '2026-01-05', kind: 'a', days: '' },
      ['1 of the three answers is still to come'],
      ['the date to act by is']);
check(L, { ltrdate: 'not-a-date', kind: 'a', days: '30' },
      ['Enter the date printed on the letter as a date'],
      ['the date to act by is']);
check(L, { ltrdate: '2026-01-05', kind: 'a', days: '-5' },
      ['as a figure that is not negative'],
      ['the date to act by is']);

decoy('122 counts ninety days without the Easter Sunday shift', function () {
  check(L, { ltrdate: '2026-01-05', kind: 'a', days: '30' },
        ['April 5, 2026']);
});
decoy('122 reads the days field on a notice of assessment', function () {
  check(L, { ltrdate: '2026-01-05', kind: 'a', days: '30' },
        ['30 days from the date on the letter']);
});
decoy('122 gives a collections letter a deadline', function () {
  check(L, { ltrdate: '2026-03-02', kind: 'c', days: '30' },
        ['the date to act by is']);
});

// ============ 123. Schedule 33, the $10,000,000.00 line
// The schedule is filed where taxable capital employed in Canada reaches ten
// million dollars. The two figures the tool asks for are the core of the base,
// not the whole of it.
const S = 'schedule-33-taxable-capital-checker';

// $100.00 of equity and nothing owing: nowhere near the line, and nothing the
// other components could add would bridge it.
check(S, { capital: '100', debt: '0', related: 'n' },
      ['No Schedule 33 at $100.00',
       'The two figures entered come to $100.00',
       'Nothing the other components could add would bridge a gap of this size',
       'Under $10,000,000.00 | Not filed | Yes',
       'With no related corporations the test is this corporation on its own'],
      ['Schedule 33 is in play',
       'close enough to the line']);

// One cent under the line is still under it.
check(S, { capital: '9999999', debt: '0.99', related: 'n' },
      ['No Schedule 33 at $9,999,999.99',
       'close enough to the line that the items this tool does not ask for '
       + 'start to matter'],
      ['Schedule 33 is in play',
       'Nothing the other components could add']);

// Exactly ten million reaches it.
check(S, { capital: '9999999', debt: '1', related: 'n' },
      ['Schedule 33 is in play at $10,000,000.00',
       'which reaches or passes $10,000,000.00',
       '$10,000,000.00 or more | Filed with the return | Yes',
       'A corporation at this size is also not a nil filer'],
      ['No Schedule 33 at']);

// Related corporations move the test to the group.
check(S, { capital: '600000', debt: '0', related: 'y' },
      ['No Schedule 33 at $600,000.00',
       'close enough to the line',
       'the ten million dollar test is applied to the group rather than to '
       + 'this corporation alone',
       'a group can cross it while no single member does'],
      ['With no related corporations']);

check(S, { capital: '', debt: '' },
      ['3 of the three answers are still to come'],
      ['Schedule 33']);
check(S, { capital: '100', debt: '' , related: 'n' },
      ['1 of the three answers is still to come']);
check(S, { capital: '-5', debt: '0', related: 'n' },
      ['Enter both figures as amounts that are not negative'],
      ['No Schedule 33 at']);
check(S, { capital: 'abc', debt: '0', related: 'n' },
      ['Enter both figures as amounts that are not negative']);

decoy('123 treats one cent under ten million as over the line', function () {
  check(S, { capital: '9999999', debt: '0.99', related: 'n' },
        ['Schedule 33 is in play at $9,999,999.99']);
});
decoy('123 drops the debt side out of the base', function () {
  check(S, { capital: '9999999', debt: '1', related: 'n' },
        ['No Schedule 33 at $9,999,999.00']);
});

// ============ 124. Paid-up capital of a class, and subsection 84(3)
// Paid-up capital is what the corporation received for the class less capital
// already returned on it, spread across the shares outstanding. A redemption
// above that figure is a deemed dividend of the excess.
const P = 'paid-up-capital-calculator';

// $100.00 across 100 shares is $1.00 a share.
check(P, { issued: '100', shares: '100', returned: '0', redeem: '0' },
      ['$100.00 for the class, $1.00 a share',
       'The corporation received $100.00 for the shares of this class',
       'the paid-up capital of the class is $100.00',
       'Spread across the 100 shares outstanding that is $1.00 a share',
       'The class figure spread across the 100 shares outstanding',
       'No redemption is being priced here'],
      ['has returned', 'deemed dividend']);

// $1,000.00 in, $400.00 already returned: $600.00 of paid-up capital across
// 100 shares is $6.00 a share.
check(P, { issued: '1000', shares: '100', returned: '400', redeem: '0' },
      ['$600.00 for the class, $6.00 a share',
       'has returned $400.00 of it as capital',
       'the paid-up capital of the class is $600.00'],
      ['deemed dividend']);

// $2,500.00 paid to redeem a class carrying $1,000.00 of paid-up capital is a
// deemed dividend of $1,500.00.
check(P, { issued: '1000', shares: '100', returned: '0', redeem: '2500' },
      ['A deemed dividend of $1,500.00 on the redemption',
       'Paying $2,500.00 to redeem the whole class against $1,000.00 of '
       + 'paid-up capital',
       'subsection 84(3)',
       'the year it happens in is not a quiet year'],
      ['No deemed dividend', 'Redeeming below paid-up capital']);

// Paying exactly the paid-up capital produces nothing.
check(P, { issued: '1000', shares: '100', returned: '0', redeem: '1000' },
      ['No deemed dividend on the redemption',
       'returns exactly what was put in'],
      ['A deemed dividend of', 'Redeeming below paid-up capital']);

// Paying less than it is a shareholder-side loss, not a dividend.
check(P, { issued: '1000', shares: '100', returned: '0', redeem: '500' },
      ['Redeeming below paid-up capital',
       'pays out less than was put in',
       'as a loss on the disposition'],
      ['A deemed dividend of', 'No deemed dividend on the redemption']);

// $100.00 across 3 shares rounds to the cent: $33.33.
check(P, { issued: '100', shares: '3', returned: '0', redeem: '0' },
      ['$100.00 for the class, $33.33 a share',
       'Spread across the 3 shares outstanding that is $33.33 a share']);

// More returned than ever received cannot be reconciled here.
check(P, { issued: '100', shares: '100', returned: '200', redeem: '0' },
      ['More capital has been returned than the corporation received for the '
       + 'class',
       'Paid-up capital cannot go below zero'],
      ['for the class, ']);
check(P, { issued: '100', shares: '0', returned: '0', redeem: '0' },
      ['Enter the number of shares of the class as a whole number of one or '
       + 'more'],
      ['a share<']);
check(P, { issued: '-1', shares: '100', returned: '0', redeem: '0' },
      ['Enter the three amounts as figures that are not negative']);
check(P, { issued: '', shares: '', returned: '', redeem: '' },
      ['4 of the four figures are still to come'],
      ['a share']);
check(P, { issued: '100', shares: '100', returned: '0', redeem: '' },
      ['1 of the four figures is still to come']);

decoy('124 spreads the class figure over the wrong divisor', function () {
  check(P, { issued: '100', shares: '3', returned: '0', redeem: '0' },
        ['$33.00 a share']);
});
decoy('124 ignores capital already returned', function () {
  check(P, { issued: '1000', shares: '100', returned: '400', redeem: '0' },
        ['$1,000.00 for the class, $10.00 a share']);
});
decoy('124 calls a redemption at paid-up capital a dividend', function () {
  check(P, { issued: '1000', shares: '100', returned: '0', redeem: '1000' },
        ['A deemed dividend of $0.00 on the redemption']);
});

// ============ 125. The Ontario company key
// The key is the registry's credential for a direct filing. It is sent to the
// contact details on the record, so a stale record is fixed before the key is
// asked for. An intermediary filing needs no key at all.
const K = 'ontario-corporate-key-checker';
const FAR = iso(120);

check(K, { direct: 'y', haskey: 'y', addr: 'y', due: FAR },
      ['Nothing stands between you and the filing',
       'the only credential the registry asks for',
       'Nothing further is needed to make the filing',
       'Filing directly, key in hand | Nothing to obtain | Ready to file | Yes',
       'None of this touches the federal corporate income tax return'],
      ['Request the company key', 'The address on the record comes first']);

check(K, { direct: 'y', haskey: 'n', addr: 'y', due: FAR },
      ['Request the company key, and allow time for it',
       'the key is not issued on the spot',
       'That is room enough to obtain the key and still file on time'],
      ['The address on the record comes first',
       'That is tight for a credential']);

// Inside thirty days the same position is tight rather than roomy.
check(K, { direct: 'y', haskey: 'n', addr: 'y', due: iso(10) },
      ['Request the company key, and allow time for it',
       'That is tight for a credential that arrives by post or by email'],
      ['That is room enough']);

check(K, { direct: 'y', haskey: 'n', addr: 'n', due: FAR },
      ['The address on the record comes first',
       'requesting it while those details are stale sends the credential '
       + 'somewhere nobody is reading',
       'Updating those details is itself a registry filing with its own window'],
      ['Nothing stands between you and the filing']);

// An intermediary needs no key, whatever the other two answers say.
check(K, { direct: 'n', haskey: 'n', addr: 'n', due: FAR },
      ['No key is needed for a filing somebody else makes',
       'It is still worth obtaining and keeping',
       'Nothing further is needed to make the filing'],
      ['The address on the record comes first', 'Request the company key,']);

check(K, { direct: 'y', haskey: 'y', addr: 'y', due: iso(0) },
      ['The return is due today', 'The filing can still be made'],
      ['calendar day', 'already outstanding']);

// A date already gone is outstanding, and stays outstanding.
check(K, { direct: 'y', haskey: 'y', addr: 'y', due: '2020-01-02' },
      ['That date passed', 'already outstanding',
       'An outstanding Ontario annual return does not expire',
       'on the path to being dissolved by the province'],
      ['room enough', 'The return is due today']);

check(K, { due: '' },
      ['4 of the four answers are still to come'],
      ['company key']);
check(K, { direct: 'y', haskey: 'y', addr: 'y', due: 'nope' },
      ['Enter the date the next Ontario annual return is due as a date'],
      ['Nothing stands between you']);

decoy('125 lets a stale record read as ready to request the key', function () {
  check(K, { direct: 'y', haskey: 'n', addr: 'n', due: FAR },
        ['Request the company key, and allow time for it']);
});
decoy('125 calls ten days room enough', function () {
  check(K, { direct: 'y', haskey: 'n', addr: 'y', due: iso(10) },
        ['That is room enough to obtain the key and still file on time']);
});

// ============ 126. Foreign affiliate, and the T1134
// Both conditions hold or there is no affiliate: one per cent held by the
// corporation itself, and ten per cent held by it together with related
// persons. The return is due ten months after the tax year end.
const F = 't1134-filing-requirement-checker';

// Under one per cent fails the first condition however large the group holding.
check(F, { equity: '0.5', grp: '50', ye: '2026-12-31', dormantq: 'n' },
      ['Not a foreign affiliate at 0.5 per cent',
       'an equity percentage of at least one per cent held by the corporation '
       + 'itself',
       'no T1134 is filed for it however much the related group holds',
       'Under 1 per cent held by the corporation | Not a foreign affiliate '
       + '| No T1134 | Yes',
       'This is a different test from the one for foreign property'],
      ['A T1134 is due', 'ten months after the tax year end']);

// One per cent met, ten per cent across the group not met.
check(F, { equity: '5', grp: '8', ye: '2026-12-31', dormantq: 'n' },
      ['Not a foreign affiliate at 8 per cent across the group',
       "The corporation's own 5 per cent meets the first condition",
       'at 8 per cent across the group that is not met',
       'Both conditions have to hold'],
      ['A T1134 is due']);

// Exactly one and exactly ten meet both. December 31, 2026 plus ten months is
// October 31, 2027, a Sunday, so the return is due Monday November 1, 2027.
check(F, { equity: '1', grp: '10', ye: '2026-12-31', dormantq: 'n' },
      ['A T1134 is due November 1, 2027',
       'The corporation holds 1 per cent',
       'the related group holds 10 per cent',
       'From December 31, 2026 that is November 1, 2027',
       'ten months after the tax year end',
       'six months after the same year end',
       '$25.00 a day, a minimum of $100.00 and a maximum of $2,500.00',
       'The affiliate was not dormant or inactive',
       '1 per cent or more, and the group holds 10 per cent or more '
       + '| A foreign affiliate | T1134 for the year | Yes'],
      // The table lists all three bands, so the notWant has to be the
      // headline form rather than the bare phrase.
      ['Not a foreign affiliate at']);

// A dormant affiliate shortens the form, it does not remove the return.
check(F, { equity: '100', grp: '100', ye: '2026-06-30', dormantq: 'y' },
      ['the affiliate is dormant or inactive for the year, which reduces what '
       + 'has to be completed for it rather than removing the return',
       'The summary is still filed'],
      ['The affiliate was not dormant or inactive']);

// The dormant question does not arise where there is no affiliate.
check(F, { equity: '0.5', grp: '50', ye: '2026-12-31', dormantq: 'y' },
      ['The dormant or inactive question does not arise'],
      ['A T1134 is due']);

// The group figure includes the corporation's own holding.
check(F, { equity: '20', grp: '10', ye: '2026-12-31', dormantq: 'n' },
      ['it cannot be smaller than it', 'Check the two percentages'],
      ['A T1134 is due', 'Not a foreign affiliate at']);
check(F, { equity: '101', grp: '101', ye: '2026-12-31', dormantq: 'n' },
      ['Enter both percentages as figures between 0 and 100']);
check(F, { equity: '', grp: '', ye: '' },
      ['4 of the four answers are still to come'],
      ['foreign affiliate']);
check(F, { equity: '1', grp: '10', ye: '', dormantq: 'n' },
      ['1 of the four answers is still to come']);
check(F, { equity: '1', grp: '10', ye: 'nope', dormantq: 'n' },
      ['Enter the tax year end as a date'],
      ['A T1134 is due']);

decoy('126 files a T1134 at nine tenths of a per cent', function () {
  check(F, { equity: '0.9', grp: '50', ye: '2026-12-31', dormantq: 'n' },
        ['A T1134 is due']);
});
decoy('126 dates the return six months out', function () {
  check(F, { equity: '1', grp: '10', ye: '2026-12-31', dormantq: 'n' },
        ['A T1134 is due June 30, 2027']);
});
decoy('126 lets a dormant affiliate out of the return', function () {
  check(F, { equity: '100', grp: '100', ye: '2026-06-30', dormantq: 'y' },
        ['no T1134 is filed']);
});

console.log((pass + fail) + ' checks: ' + pass + ' passed, ' + fail + ' failed');
if (fail) { process.exitCode = 1; }

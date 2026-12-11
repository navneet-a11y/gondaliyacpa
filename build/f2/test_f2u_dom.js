// Renders every batch 21 result screen in a DOM stub and asserts on the text a
// visitor reads. Harness unchanged from batches 15 through 20; see
// test_f2o_dom.js for where it came from.
//
// Every date below is counted by hand on a calendar and every money figure
// worked out by hand from the statute, never from the page's own arithmetic.
// Batch 17 shipped a build whose penalty band array had its columns
// transposed: every sentence read correctly and only the arithmetic was wrong.
// That is the class of defect these assertions exist for.
//
// Worked by hand, for the record:
//   128  year end 2026-12-31, six months out is 2027-06-30, a Wednesday, so
//        the date stands without a business-day shift.
//   129  proceeds 250,000 less cost 100,000 is a gain of 150,000; a quarter of
//        that is 37,500. Disposition 2026-06-15 plus ten days is 2026-06-25.
//        June 2026 ends on the 30th; thirty days after that is 2026-07-30.
//   130  a quarter of 8 is 2; a quarter of 5 is 1.25, which rounds up to 2; a
//        majority of 5 is 3; a board of 2 is under four, so the floor of 1
//        applies.
const fs = require('fs');
let pass = 0, fail = 0;

function render(slug, vals) {
  const html = fs.readFileSync(slug + '.html', 'utf8');
  const i = html.lastIndexOf('<script>'), j = html.indexOf('</script>', i);
  let src = html.slice(i + 8, j);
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
      if (!(id in els)) return null;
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
// undefined. A number or date field is different -- parse() and .value read
// the element, so the key has to be present or the page throws on null.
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
  if (bit) { pass++; console.log('decoy bit: ' + name); }
  else { fail++; console.log('DECOY PASSED (harness is blind): ' + name); }
}

// ===================== 127. federal dissolution eligibility =================
const A = 'federal-dissolution-eligibility-checker';

// Never issued a share: subsection 210(1), directors only, no shareholder vote.
check(A, { shares: 'n', prop: 'n', liab: 'n', classes: 'n', returns: 'y' },
      ['Eligible now, by resolution of all the directors',
       'subsection 210(1) by resolution of all the directors',
       'there are no shareholders'],
      ['Not eligible yet']);

// Shares issued and a clean balance sheet: subsection 210(2).
check(A, { shares: 'y', prop: 'n', liab: 'n', classes: 'n', returns: 'y' },
      ['Eligible now, by special resolution',
       'subsection 210(2)',
       'a special resolution of the shareholders',
       'nothing to distribute or discharge'],
      ['resolution of all the directors is']);

// Property left, two classes, unfiled years: 210(3), per-class vote, and the
// order-of-operations warning.
check(A, { shares: 'y', prop: 'y', liab: 'n', classes: 'y', returns: 'n' },
      ['Not eligible yet: clear the balance sheet first',
       'subsection 210(3)',
       'special resolutions of the holders of each class',
       'before',
       'at least one tax year is still unfiled']);

// Liabilities only still lands in 210(3), and names liabilities not property.
check(A, { shares: 'y', prop: 'n', liab: 'y', classes: 'n', returns: 'y' },
      ['Not eligible yet', 'liabilities remain',
       'The order that works is file, then clearance']);

// 210(1) is unconditional, so property does not block it, but it is flagged.
check(A, { shares: 'n', prop: 'y', liab: 'y', classes: 'n', returns: 'y' },
      ['Eligible now, by resolution of all the directors',
       'does not block subsection 210(1)']);

// One answer missing: no verdict.
check(A, { shares: 'y', prop: 'n', liab: 'n', classes: 'n' },
      ['1 of the five answers is still to come'],
      ['Eligible now']);

// ========================== 128. treaty-based return =======================
const B = 'treaty-based-return-checker';

// Resident: the first clause settles it, and the date is six months out.
check(B, { resident: 'y', cob: 'n', tcp: 'n', treaty: 'n', ye: '2026-12-31' },
      ['A T2 is due June 30, 2027',
       'resident in Canada, which is the first clause',
       'registered charity throughout the year'],
      ['No return required']);

// The whole point of the tool: treaty only, non-resident, return still due.
check(B, { resident: 'n', cob: 'n', tcp: 'n', treaty: 'y', ye: '2026-12-31' },
      ['A T2 is due June 30, 2027',
       'Canadian tax would have been payable but for a tax treaty',
       'whether tax would be payable but for a tax treaty',
       'treaty-protected property'],
      ['No return required']);

// Nothing applies: no return.
check(B, { resident: 'n', cob: 'n', tcp: 'n', treaty: 'n', ye: '2026-12-31' },
      ['No return required under subsection 150(1)'],
      ['A T2 is due']);

// Two triggers at once are both named.
check(B, { resident: 'n', cob: 'y', tcp: 'y', treaty: 'n', ye: '2026-06-30' },
      ['A T2 is due December 31, 2026',
       'it carried on business in Canada',
       'it disposed of taxable Canadian property']);

// A resident corporation is not told the treaty changes anything.
check(B, { resident: 'y', cob: 'y', tcp: 'n', treaty: 'y', ye: '2026-06-30' },
      ['A T2 is due December 31, 2026',
       'Treaty relief is computed on the return']);

// An unreadable date stops short of a verdict.
check(B, { resident: 'y', cob: 'n', tcp: 'n', treaty: 'n', ye: 'not-a-date' },
      ['Enter the tax year end as a date'],
      ['A T2 is due']);

// ======================= 129. section 116 clearance ========================
const C = 'section-116-clearance-checker';

// 250,000 less 100,000 is 150,000; a quarter is 37,500. Ten days from
// 2026-06-15 is 2026-06-25. June ends the 30th; thirty days on is 2026-07-30.
check(C, { disp: '2026-06-15', proceeds: '250000', acb: '100000',
           notice: 'y', cert: 'n' },
      ['Notify by June 25, 2026',
       '$37,500.00 buys the certificate',
       '$250,000.00',
       '$100,000.00',
       '$150,000.00',
       'The purchaser remits by July 30, 2026',
       'reasonable inquiry']);

// A certificate takes the purchaser out of subsection 116(5) entirely.
check(C, { disp: '2026-06-15', proceeds: '250000', acb: '100000',
           notice: 'y', cert: 'y' },
      ['The purchaser is covered', 'No remittance arises from the purchaser'],
      ['The purchaser remits by']);

// Sold at cost: no excess, so nothing buys the certificate, notice still due.
check(C, { disp: '2026-03-02', proceeds: '100000', acb: '100000',
           notice: 'n', cert: 'n' },
      ['Nothing to pay for the certificate',
       'Notify by March 12, 2026',
       'is still required',
       'No notice was sent before closing'],
      ['buys the certificate']);

// Sold at a loss is treated the same as at cost, not as a negative.
check(C, { disp: '2026-03-02', proceeds: '80000', acb: '100000',
           notice: 'n', cert: 'n' },
      ['Nothing to pay for the certificate', '$0.00']);

// Month-end disposition: the month still ends the 31st and thirty days on is
// 2026-01-30 of the following month... counted by hand: 2025-12-31 ends the
// month on the 31st, and thirty days after that is 2026-01-30.
check(C, { disp: '2025-12-31', proceeds: '500000', acb: '0',
           notice: 'y', cert: 'n' },
      ['Notify by January 10, 2026',
       '$125,000.00 buys the certificate',
       'The purchaser remits by January 30, 2026']);

// A missing amount holds the verdict back.
check(C, { disp: '2026-06-15', proceeds: '', acb: '100000',
           notice: 'y', cert: 'n' },
      ['1 of the five answers is still to come'],
      ['Notify by']);

// ====================== 130. non-resident directors ========================
const D = 'non-resident-director-checker';

// A board of two is under four, so the floor of one applies and zero is short.
check(D, { fed: 'y', dirs: '2', rescan: '0', sector: 'n' },
      ['Short by 1 resident Canadian director',
       'requires 1 resident Canadian and the board has 0',
       'fewer than four directors, at least one',
       'half a director'],
      ['The residency requirement is met']);

// A quarter of eight is two, so one is short.
check(D, { fed: 'y', dirs: '8', rescan: '1', sector: 'n' },
      ['Short by 1 resident Canadian director',
       'requires 2 resident Canadians and the board has 1',
       'At least twenty-five per cent of 8 directors']);

// Two of eight meets it.
check(D, { fed: 'y', dirs: '8', rescan: '2', sector: 'n' },
      ['The residency requirement is met',
       'requires 2 resident Canadians and the board has 2'],
      ['Short by']);

// A majority of five is three, and the sector rule displaces the quarter.
check(D, { fed: 'y', dirs: '5', rescan: '3', sector: 'y' },
      ['The residency requirement is met',
       'A majority of 5 is 3',
       'rather than the ordinary twenty-five per cent'],
      ['At least twenty-five per cent of 5 directors']);

// A quarter of five is 1.25, which rounds up to two.
check(D, { fed: 'y', dirs: '5', rescan: '1', sector: 'n' },
      ['Short by 1 resident Canadian director',
       'requires 2 resident Canadians',
       'rounds up to 2']);

// Not federal: the tool declines to state a provincial rule, and says the T2
// is unaffected either way.
check(D, { fed: 'n', dirs: '3', rescan: '0', sector: 'n' },
      ['The federal rule does not apply',
       'subsection 105(3) is not its rule',
       'does not state them',
       'nothing in it changes the corporate income tax return'],
      ['Short by']);

// More resident Canadians than directors is rejected rather than computed.
check(D, { fed: 'y', dirs: '2', rescan: '5', sector: 'n' },
      ['More resident Canadians than directors'],
      ['The residency requirement is met']);

// Residency is never presented as a disqualification.
check(D, { fed: 'y', dirs: '4', rescan: '1', sector: 'n' },
      ['The residency requirement is met',
       'has the status of bankrupt',
       'A non-resident is none of those']);

// ==================== 131. non-resident GST registration ===================
const E = 'non-resident-gst-registration-checker';

// No supply at all: the subsection is never reached.
check(E, { nres: 'y', cob: 'n', supply: 'n', pe: 'n', rev: '0' },
      ['Subsection 240(1) is not engaged',
       'holds something and sells nothing'],
      ['so registration is required rather than optional']);

// Paragraph 240(1)(c) is decisive whatever the figure says.
check(E, { nres: 'y', cob: 'n', supply: 'y', pe: 'n', rev: '500000' },
      ['Excepted: a non-resident carrying on no business in Canada',
       'Paragraph 240(1)(c)',
       'The figure entered does not matter'],
      ['so registration is required rather than optional', 'security has to be posted']);

// Under the threshold: small supplier, and the threshold is worldwide.
check(E, { nres: 'y', cob: 'y', supply: 'y', pe: 'n', rev: '20000' },
      ['Excepted as a small supplier',
       '$20,000.00',
       '$30,000.00',
       'inside or outside Canada',
       '$50,000.00'],
      ['so registration is required rather than optional']);

// Over the threshold, non-resident, no establishment: registration and
// security, and no figure is invented for the security.
check(E, { nres: 'y', cob: 'y', supply: 'y', pe: 'n', rev: '500000' },
      ['so registration is required rather than optional',
       'And security has to be posted',
       'Subsection 240(6) applies to a person',
       'The Act fixes no figure for it',
       'subsection 240(7)']);

// A permanent establishment keeps it out of the security requirement.
check(E, { nres: 'y', cob: 'y', supply: 'y', pe: 'y', rev: '500000' },
      ['so registration is required rather than optional',
       'keeps the corporation out of the security requirement'],
      ['And security has to be posted']);

// A resident corporation over the threshold gets no security paragraph at all.
check(E, { nres: 'n', cob: 'y', supply: 'y', pe: 'y', rev: '500000' },
      ['so registration is required rather than optional'],
      ['And security has to be posted',
       'keeps the corporation out of the security requirement']);

// Exactly at the threshold is still a small supplier: the Act says the total
// must not exceed $30,000, so 30,000 itself is inside the exception.
check(E, { nres: 'n', cob: 'y', supply: 'y', pe: 'y', rev: '30000' },
      ['Excepted as a small supplier'],
      ['so registration is required rather than optional']);

// ================================= decoys ==================================
decoy('127 reads 210(2) as the no-shares route', function () {
  check(A, { shares: 'n', prop: 'n', liab: 'n', classes: 'n', returns: 'y' },
        ['Eligible now, by special resolution']);
});
decoy('127 lets 210(3) through with property still held', function () {
  check(A, { shares: 'y', prop: 'y', liab: 'y', classes: 'n', returns: 'y' },
        ['Eligible now']);
});
decoy('128 drops the return when a treaty removes the tax', function () {
  check(B, { resident: 'n', cob: 'n', tcp: 'n', treaty: 'y', ye: '2026-12-31' },
        ['No return required under subsection 150(1)']);
});
decoy('128 dates the return twelve months out', function () {
  check(B, { resident: 'y', cob: 'n', tcp: 'n', treaty: 'n', ye: '2026-12-31' },
        ['A T2 is due December 31, 2027']);
});
decoy('129 takes a quarter of the price instead of the gain', function () {
  check(C, { disp: '2026-06-15', proceeds: '250000', acb: '100000',
             notice: 'y', cert: 'n' },
        ['$62,500.00 buys the certificate']);
});
decoy('129 gives the purchaser thirty days from the sale', function () {
  check(C, { disp: '2026-06-15', proceeds: '250000', acb: '100000',
             notice: 'y', cert: 'n' },
        ['The purchaser remits by July 15, 2026']);
});
decoy('130 rounds a quarter of five down to one', function () {
  check(D, { fed: 'y', dirs: '5', rescan: '1', sector: 'n' },
        ['The residency requirement is met']);
});
decoy('130 applies the quarter to a board of two', function () {
  check(D, { fed: 'y', dirs: '2', rescan: '0', sector: 'n' },
        ['The residency requirement is met']);
});
decoy('131 registers a non-resident with no business in Canada', function () {
  check(E, { nres: 'y', cob: 'n', supply: 'y', pe: 'n', rev: '500000' },
        ['so registration is required rather than optional']);
});
decoy('131 states an amount for the security', function () {
  check(E, { nres: 'y', cob: 'y', supply: 'y', pe: 'n', rev: '500000' },
        ['security of $100,000.00']);
});

console.log((pass + fail) + ' checks: ' + pass + ' passed, ' + fail + ' failed');
if (fail) { process.exitCode = 1; }

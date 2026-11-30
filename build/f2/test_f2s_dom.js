// Renders every batch 19 result screen in a DOM stub and asserts on the text a
// visitor reads. Harness unchanged from batches 15 through 18; see
// test_f2o_dom.js for where it came from.
//
// Every money figure below is worked out by hand from the statute, not from
// the page's own arithmetic. Batch 17 shipped a build whose penalty band
// array had its columns transposed: every sentence read correctly and only
// the arithmetic was wrong. That is the class of defect these assertions
// exist for, which is why none of them is a loose substring like "162(7)".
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
// the page reads it as an answer. Three assertions were written that way and
// all three failed against correct pages.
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

// ============ 117. GST/HST nil filing penalty, Excise Tax Act 280.1
// A = 1% of the amount owing; B = 25% of A; C = complete months, max 12.
// Section 283 adds a flat $250.00 once a demand has gone unanswered.
const G = 'gst-hst-nil-filing-penalty-calculator';

// Nil return, no demand. A is a percentage of nothing, so every term is $0.00.
check(G, { owing: '0', months: '5', demand: 'n' },
      ['$0.00 in all',
       'The return was a nil one, so section 280.1 comes to $0.00',
       'No demand has been served'],
      ['section 283 adds a flat']);

// Nil return with a demand: 0 + 25000 cents = $250.00.
check(G, { owing: '0', months: '5', demand: 'y' },
      ['$250.00 in all',
       'section 283 adds a flat $250.00'],
      ['$0.00 in all']);

// $10,000.00 owing, 3 months: A = $100.00, B = $25.00, B x C = $75.00,
// total $175.00.
check(G, { owing: '10000', months: '3', demand: 'n' },
      ['$175.00 in all',
       'A is $100.00, one per cent of the $10,000.00',
       'B is $25.00, a quarter of A',
       'C is 3',
       'That makes section 280.1 $175.00'],
      ['The return was a nil one']);

// $10,000.00 owing, 24 months: C caps at 12, so 10000 + 2500x12 = $400.00,
// plus the flat $250.00 = $650.00.
check(G, { owing: '10000', months: '24', demand: 'y' },
      ['$650.00 in all',
       'C is 12 rather than 24, because C stops at twelve complete months',
       'That makes section 280.1 $400.00',
       'section 283 adds a flat $250.00']);

// $1,000.00 owing, 1 month: A = $10.00, B = $2.50, total $12.50.
check(G, { owing: '1000', months: '1', demand: 'n' },
      ['$12.50 in all', 'A is $10.00', 'B is $2.50',
       'That makes section 280.1 $12.50']);

// An unanswered question must not produce a figure.
check(G, { owing: '', months: '3', demand: 'n' },
      ['1 of the three answers is still to come'], ['in all']);
check(G, { owing: '10000', months: '' },
      ['2 of the three answers are still to come'], ['in all']);

decoy('117 reads $400.00 where the statute gives $175.00', function () {
  check(G, { owing: '10000', months: '3', demand: 'n' }, ['$400.00 in all']);
});
decoy('117 lets a demand on a nil return come to $0.00', function () {
  check(G, { owing: '0', months: '5', demand: 'y' }, ['$0.00 in all']);
});
decoy('117 forgets that C stops at twelve', function () {
  check(G, { owing: '10000', months: '24', demand: 'n' },
        ['That makes section 280.1 $700.00']);
});

// ============ 118. T1135, the $100,000.00 cost threshold
// Over $100,000.00 brings the form; under $250,000.00 allows Part A.
const F = 't1135-foreign-property-checker';

// Exactly $100,000.00 is not over the threshold.
check(F, { cost: '100000', active: 'n', quiet: 'y' },
      ['No T1135 at $100,000.00',
       'went over $100,000.00 at any point in the year',
       'the threshold is not crossed'],
      ['A T1135 is required']);

// A dollar over: required, Part A.
check(F, { cost: '100001', active: 'n', quiet: 'y' },
      ['A T1135 is required, on Part A',
       'At $100,001.00 the total cost amount is over $100,000.00',
       'Under $250,000.00 the simplified method in Part A is available'],
      ['Part B is completed']);

// Exactly $250,000.00 loses the simplified method.
check(F, { cost: '250000', active: 'n', quiet: 'n' },
      ['A T1135 is required, on Part B',
       'At $250,000.00 or more the simplified method is not available',
       'six months after the tax year end',
       'between $100.00 and $2,500.00'],
      ['Part A is available']);

// Active-business property is left out of the count entirely.
check(F, { cost: '500000', active: 'y', quiet: 'y' },
      ['Property used only in an active business is left out of the count',
       'does not go into the total'],
      ['A T1135 is required']);

// The quiet-year paragraph has to say the test is cost rather than income.
check(F, { cost: '150000', active: 'n', quiet: 'y' },
      ['A T1135 is required, on Part A',
       'The threshold is a cost test, not an income test']);
check(F, { cost: '150000', active: 'n', quiet: 'n' },
      ['A T1135 is required, on Part A',
       'the form sits alongside the ordinary return'],
      ['The threshold is a cost test, not an income test']);

check(F, { cost: '', active: 'n', quiet: 'n' },
      ['1 of the three answers is still to come'], ['T1135 is required']);

decoy('118 treats exactly $100,000.00 as over the threshold', function () {
  check(F, { cost: '100000', active: 'n', quiet: 'y' }, ['A T1135 is required']);
});
decoy('118 offers Part A at $250,000.00', function () {
  check(F, { cost: '250000', active: 'n', quiet: 'n' },
        ['A T1135 is required, on Part A']);
});

// ============ 119. shareholder benefit, subsection 15(1)
const B = 'shareholder-benefit-checker';

check(B, { paid: 'y', use: 'n', forgave: 'n', loan: 'n' },
      ["A benefit was conferred, and the amount goes in the shareholder's income",
       'includes the value of a benefit a corporation confers',
       'The corporation gets no deduction for it',
       'can still be reported as nil'],
      ['2 benefits were conferred']);

check(B, { paid: 'y', use: 'y', forgave: 'y', loan: 'n' },
      ["3 benefits were conferred, and the amount goes in the shareholder's income"],
      ['A benefit was conferred,']);

// A loan is subsection 15(2) and must not be answered as a 15(1) benefit,
// even when a benefit question was also answered yes.
check(B, { paid: 'y', use: 'n', forgave: 'n', loan: 'y' },
      ['A loan is tested under subsection 15(2), not 15(1)',
       'repaid by the end of the tax year following'],
      ['benefit was conferred', 'benefits were conferred']);

check(B, { paid: 'n', use: 'n', forgave: 'n', loan: 'n' },
      ['Nothing here is a subsection 15(1) benefit',
       'the corporate year is unaffected']);

check(B, { paid: 'n', use: 'n', forgave: 'n' },
      ['1 of the four answers is still to come'],
      ['benefit was conferred']);

decoy('119 answers a loan with the 15(1) benefit screen', function () {
  check(B, { paid: 'y', use: 'n', forgave: 'n', loan: 'y' },
        ['A benefit was conferred']);
});
decoy('119 miscounts two benefits as one', function () {
  check(B, { paid: 'y', use: 'y', forgave: 'n', loan: 'n' },
        ['A benefit was conferred,']);
});

// ============ 120. notice of change, the fifteen-day window
const N = 'notice-of-change-requirement-checker';

// One notice, three days in: twelve left.
check(N, { office: 'y', dirs: 'n', name: 'n', since: '3' },
      ['1 notice to file',
       'At 3 days, there are 12 days left in the window'],
      ['the fifteen days have gone', 'Articles of amendment, not a notice']);

// The singular branch: fourteen days in leaves one.
check(N, { office: 'n', dirs: 'y', name: 'n', since: '14' },
      ['1 notice to file',
       'At 14 days, there is 1 day left in the window']);

// Two notices and the window gone.
check(N, { office: 'y', dirs: 'y', name: 'n', since: '20' },
      ['2 notices to file, and the fifteen days have gone',
       'At 20 days, that window has passed',
       'filed late rather than not at all'],
      ['left in the window']);

// A name change is an amendment, not a notice.
check(N, { office: 'n', dirs: 'n', name: 'y', since: '1' },
      ['Articles of amendment, not a notice of change',
       'the registry issues the certificate'],
      ['notice to file', 'notices to file']);

check(N, { office: 'n', dirs: 'n', name: 'n', since: '0' },
      ['Nothing here calls for a notice',
       'The annual return is a separate filing']);

check(N, { office: 'y', dirs: 'n', name: 'n', since: '' },
      ['1 of the four answers is still to come'], ['notice to file']);

decoy('120 shows days left after the window has gone', function () {
  check(N, { office: 'y', dirs: 'y', name: 'n', since: '20' },
        ['left in the window']);
});
decoy('120 calls a name change a notice of change', function () {
  check(N, { office: 'n', dirs: 'n', name: 'y', since: '1' },
        ['1 notice to file']);
});

// ============ 121. penalty on a zero balance owing
const Z = 'penalty-on-zero-balance-owing-checker';

check(Z, { ret: 'n', slips: 'n', gst: 'n', foreign: 'n', demand: 'n' },
      ['Nothing is late, so nothing is charged'],
      ['does not stop']);

// Only percentage charges engaged: the heading must say they come to $0.00
// and the screen must not claim a surviving charge.
check(Z, { ret: 'y', slips: 'n', gst: 'n', foreign: 'n', demand: 'n' },
      ['The charges here are percentages, so they come to $0.00',
       'A corporation that owes $0.00 multiplies by nothing on both',
       'That is the whole of the monetary answer on these facts'],
      ['does not stop']);

// One flat charge: subsection 162(7) on a late T1135.
check(Z, { ret: 'n', slips: 'n', gst: 'n', foreign: 'y', demand: 'n' },
      ['1 charge that a $0.00 balance does not stop',
       'greater of $100.00 and $25.00 a day to a hundred days'],
      ['The charges here are percentages']);

// A demand alone is the flat $250.00 under section 283.
check(Z, { ret: 'n', slips: 'n', gst: 'n', foreign: 'n', demand: 'y' },
      ['1 charge that a $0.00 balance does not stop',
       'Section 283 of the Excise Tax Act charges a flat $250.00']);

// Everything late: two percentage rows and three flat ones.
check(Z, { ret: 'y', slips: 'y', gst: 'y', foreign: 'y', demand: 'y' },
      ['3 charges that a $0.00 balance does not stop',
       'A corporation that owes $0.00 multiplies by nothing on both',
       'greater of $100.00 and $25.00 a day to a hundred days',
       'stays open forever']);

check(Z, { ret: 'y', slips: 'n', gst: 'n', foreign: 'n' },
      ['1 of the five answers is still to come'],
      ['does not stop', 'percentages']);

decoy('121 claims a flat charge where only a percentage one is engaged',
      function () {
  check(Z, { ret: 'y', slips: 'n', gst: 'n', foreign: 'n', demand: 'n' },
        ['does not stop']);
});
decoy('121 miscounts three flat charges as one', function () {
  check(Z, { ret: 'y', slips: 'y', gst: 'y', foreign: 'y', demand: 'y' },
        ['1 charge that a $0.00 balance does not stop']);
});

console.log((pass + fail) + ' checks: ' + pass + ' passed, ' + fail + ' failed');
if (fail) { process.exitCode = 1; }

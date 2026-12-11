# Statutory sources for every figure and rule the tools assert

Why this file exists. On 2026-12-11 the Family 2 batch 20 entry in
[`decisions.md`](decisions.md) was found to claim that each of its five tools
"rests on a figure or a rule the plan states outright, so nothing enters the
site unverified", and to list the ten million dollars for Schedule 33, the one
and ten per cent foreign affiliate tests, the ten-month T1134 date, subsection
165(1)'s ninety days and subsection 84(3). The plan states none of them:

| Claimed as plan-stated | Occurrences in the plan |
|---|---|
| `10,000,000`, `taxable capital` | 0, 0 |
| `affiliate`, `one per cent`, `ten per cent` | 0, 0, 0 |
| `ten months`, `233.4` | 0, 0 |
| `165(1)`, `ninety days`, `84(3)` | 0, 0, 0 |

The figures are right. The provenance claim was wrong. Every one of them was
checked on **2026-12-11** against the consolidated Acts at
`laws-lois.justice.gc.ca`, and this file is where that checking lives from now
on. Nothing new goes on a tool page unless it has a row here.

**For Sharad Gondaliya.** This is the list to confirm before launch. Each row
names the provision and quotes the operative words, so a row can be checked
without reading the whole section. A statutory figure can be amended; the
retrieval date says when each was last read.

## How to check a row

    curl -s https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-<n>.html

`I-3.3` is the Income Tax Act, `C-44` the Canada Business Corporations Act and
`E-15` the Excise Tax Act. `canada.ca`, `ontario.ca` and
`corporationscanada.ic.gc.ca` are refused by the build environment's network
policy, so CRA and registry guidance cannot be cited here. That is why no row
below rests on a CRA guide, and why nothing on the eight jurisdiction hubs
names a provincial registry.

## Income Tax Act (R.S.C. 1985, c. 1 (5th Supp.)), retrieved 2026-12-11

| Figure or rule | Provision | The operative words |
|---|---|---|
| A corporation files a T2 within six months of its year end | 150(1)(a) | "within six months after the end of the year" |
| A non-resident corporation files where a treaty is the only thing removing the tax | 150(1)(a)(ii)(B) | tax "would be, but for a tax treaty, payable by the corporation for the year (otherwise than in respect of a disposition of taxable Canadian property that is treaty-protected property)" |
| Carrying on business in Canada brings the return with it | 150(1)(a)(i)(B) | "carries on business in Canada" |
| Disposing of taxable Canadian property brings the return with it | 150(1)(a)(i)(D) | "disposes of a taxable Canadian property (otherwise than in an excluded disposition)" |
| The only corporate exception is a registered charity | 150(1.1)(a) | "the taxpayer is a corporation that was a registered charity throughout the year" |
| Redeeming shares above paid-up capital is a deemed dividend | 84(3)(a) | the corporation is deemed to have paid a dividend "equal to the amount, if any, by which the amount paid ... exceeds the paid-up capital in respect of those shares" |
| A corporation has 90 days to object | 165(1)(b) | "on or before the day that is 90 days after the day of sending of the notice of assessment" |
| A foreign affiliate needs 1 per cent held directly | 95(1), definition of foreign affiliate, (a) | "the taxpayer's equity percentage is not less than 1%" |
| A foreign affiliate needs 10 per cent across related persons | 95(1), definition of foreign affiliate, (b) | the total of the equity percentages "of the taxpayer and of each person related to the taxpayer ... is not less than 10%" |
| T1134 is due ten months after the year end | 233.4(4) | "within 10 months after the end of the year or period" |
| Taxable capital of $10,000,000 starts the business limit grind | 125(5.1)(a) | "0.225% × (C – $10 million)", C being taxable capital employed in Canada |
| The grind is complete at $50,000,000 of taxable capital | 125(5.1)(a), arithmetic | B ÷ $90,000 reaches 1 where 0.225% × (C − $10 million) = $90,000, so C = $50 million |
| The business limit is $500,000 | 125(2) | "a corporation's business limit for a taxation year is $500,000" |
| Taxable capital employed in Canada is defined, not estimated | 181.2(1) | named by 125(5.1) as the measure of C |
| A non-resident disposing of taxable Canadian property notifies within 10 days | 116(3) | "not later than 10 days after the disposition, send to the Minister, by registered mail, a notice" |
| The pre-sale notice is optional; the post-sale notice is not | 116(1) vs 116(3) | 116(1) "may, at any time before the disposition, send"; 116(3) "shall, not later than 10 days after the disposition" |
| The certificate is issued on paying 25 per cent of the gain | 116(2), 116(4) | "25% of the amount, if any, by which the proceeds of disposition ... exceed the adjusted cost base" |
| Security is an alternative to paying | 116(2)(b), 116(4)(b) | "furnished the Minister with security acceptable to the Minister" |
| Without a certificate the purchaser is liable | 116(5) | the purchaser "is liable to pay, and shall remit to the Receiver General within 30 days after the end of the month in which the purchaser acquired the property" |
| The purchaser's escape is reasonable inquiry or a certificate | 116(5)(a), (b) | "after reasonable inquiry the purchaser had no reason to believe that the non-resident person was not resident in Canada"; "a certificate under subsection 116(4) has been issued" |

## Canada Business Corporations Act (R.S.C. 1985, c. C-44), retrieved 2026-12-11

| Figure or rule | Provision | The operative words |
|---|---|---|
| At least 25 per cent of directors must be resident Canadians | 105(3) | "at least twenty-five per cent of the directors of a corporation must be resident Canadians" |
| Under four directors, at least one must be | 105(3) | "if a corporation has less than four directors, at least one director must be a resident Canadian" |
| A majority is required in a prescribed business sector | 105(3.1) | "a majority of the directors of the corporation must be resident Canadians" |
| Who cannot be a director at all | 105(1) | under eighteen; incapable; "a person who is not an individual"; "a person who has the status of bankrupt" |
| A corporation that never issued shares dissolves by director resolution | 210(1) | "A corporation that has not issued any shares may be dissolved at any time by resolution of all the directors" |
| No property and no liabilities: special resolution | 210(2) | "may be dissolved by special resolution of the shareholders or, where it has issued more than one class of shares, by special resolutions of the holders of each class" |
| With property or liabilities: authorise, then clear them first | 210(3)(a), (b) | the shareholders "authorize the directors to cause the corporation to distribute any property and discharge any liabilities"; and it "has distributed any property and discharged any liabilities before it sends articles of dissolution" |
| Articles of dissolution go to the Director | 210(4) | "Articles of dissolution in the form that the Director fixes shall be sent to the Director" |
| The corporation ends on the date in the certificate | 210(6) | "The corporation ceases to exist on the date shown in the certificate of dissolution" |

## Excise Tax Act (R.S.C. 1985, c. E-15), retrieved 2026-12-11

| Figure or rule | Provision | The operative words |
|---|---|---|
| Registration follows a taxable supply made in Canada in a commercial activity | 240(1) | "Every person who makes a taxable supply in Canada in the course of a commercial activity engaged in by the person in Canada is required to be registered" |
| A small supplier is excepted | 240(1)(a) | "the person is a small supplier" |
| A non-resident carrying on no business in Canada is excepted | 240(1)(c) | "the person is a non-resident person who does not carry on any business in Canada" |
| Small supplier is $30,000 of worldwide taxable supplies over four quarters | 148(1)(a), (b) | consideration for taxable supplies "made inside or outside Canada" in "the four calendar quarters immediately preceding" does not exceed "$30,000" |
| A public service body's threshold is $50,000 | 148(1)(b) | "$30,000 or, where the person is a public service body, $50,000" |
| A non-resident registrant with no permanent establishment posts security | 240(6) | such a person "shall give and thereafter maintain security, in an amount and a form satisfactory to the Minister" |
| The amount of that security is the Minister's to set | 240(6) | "in an amount and a form satisfactory to the Minister" — no figure in the Act, so no tool states one |

## What is still not sourceable here, and so is not asserted anywhere

- **Every provincial and territorial registry.** Names, routes, fees and
  deadlines. `ontario.ca` and `corporationscanada.ic.gc.ca` are both refused by
  the network policy. This is why the eight jurisdiction hubs carry one honest
  row in place of an annual-return block, and why
  `/tools/ontario-corporate-key-checker/` asks the visitor for the Ontario due
  date instead of computing it.
- **Ontario's consent to dissolve.** Whether the Ministry of Finance consent is
  still required, and for which corporations. `/tools/ontario-dissolution-consent-checker/`
  is an Appendix A slug and is **not built** for this reason.
- **The GIFI code table.** It lives in a CRA guide, not in the Act, so
  `/tools/gifi-code-lookup-checker/` is **not built**.
- **Prescribed interest rates, government fee schedules and treaty rate
  tables.** Set quarterly or by regulation and not readable here, which is the
  standing reason the interest, late-fee and withholding-rate calculators in
  Appendix A are unbuilt. Recorded in `build/f2/build_f2f.py` since batch 5.

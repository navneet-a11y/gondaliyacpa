# Family 2 batch 19 publish state (tools 117 to 121)

BUILT, GATED, DOM-TESTED, PUBLISHED and CARDED on November 30, 2026, in one
run.

- `gate_batch.py build_f2s TOOLS19` clear on all five pages
- `gate_f2_all.py` clear across all 121 Family 2 pages (5 known pre-existing)
- `test_f2s_dom.js` 42 checks, 0 failures, 10 decoys all caught
- `gate_rank_math.py` unchanged at its 15 pre-existing failures, all of them in
  `nil_cost_non_hst_jurisdictions` and none in this batch

## All five are Appendix A entries

| # | slug | plan line | bytes | ID | content | meta | term | card |
|---|---|---|---|---|---|---|---|---|
| 117 | gst-hst-nil-filing-penalty-calculator | 2964 | 33501 | 2964 | verified | set | f2 | yes |
| 118 | t1135-foreign-property-checker | 2924 | 33747 | 2965 | verified | set | f2 | yes |
| 119 | shareholder-benefit-checker | 3002 | 35876 | 2966 | verified | set | f2 | yes |
| 120 | notice-of-change-requirement-checker | 2952 | 34699 | 2967 | verified | set | f2 | yes |
| 121 | penalty-on-zero-balance-owing-checker | 2798 | 35969 | 2968 | verified | set | f2 | yes |

Tool 117's post ID and its Appendix A line number are both 2964. That is a
coincidence and not a mapping.

All five share the 12,975-byte CSS prefix batches 5 to 18 use (sha256 prefix
`8b978623a4fb`).

`nil_calculator` reads **121 published**, 0 draft, 0 trashed, matching the 121
built files, and the `cnf_family` term `f2` has a count of **121**.

## The publish procedure, unchanged from batch 18

Per tool: `wp_create_cpt_item` (rest_base nil_calculator, status publish, slug,
title, content, and the Astra layout meta plus `cnf_primary_keyword`,
`cnf_last_verified_et` and the three Rank Math fields all in the one `meta`
object) -> `wp_add_post_terms` cnf_family ["f2"] -> live verification.

Nothing came back as `meta_ignored` on any of the five, so the one-call form
holds for the second batch running.

**The byte probe is batch 18's and it needed one fix.** It cuts the rendered
module from `<div class="ei-hero">` to the closing `</script>` and compares it
against the same span of the local file. Taking the live end with
`rindex('</script>')` runs past the module into the theme's own script tags, so
the first page reported a difference at the first byte beyond the local span
when the module was in fact byte-perfect. The probe now ends the live span on
the last 40 characters of the local one. With that corrected, all five came
back **IDENTICAL**, with no entity substitution in any module script and the
stylesheet present:

| tool | module bytes |
|---|---|
| 117 | 20,507 |
| 118 | 20,753 |
| 119 | 22,882 |
| 120 | 21,705 |
| 121 | 22,975 |

Tool 119 is the one worth noting: its result screen carries `\'` escapes
inside JavaScript string literals and they survived the output filters
unchanged.

## Getting a 33 KB page into a tool call

Bash `cat` of a page this size returns a persisted-output stub rather than the
content, so the body cannot be piped into the publish call that way. The `Read`
tool with `allow_large: true` does return it. `wp_replace_in_post` in regex mode
was considered as a way to swap a duplicated body instead and is not available:
the field cap is 20 KB in regex mode and these fields are 33 KB and up.

## The hub, inserted rather than republished

`/tools/` (page 1187) now links **121 of 121**, verified by fetching the live
page and diffing its tool links against the local build: the two sets match
exactly, with nothing live that is not carded and nothing carded that is not
live. The `[cnf_child_count]` shortcode renders 121.

The five cards went in with five `wp_replace_in_post` calls anchored on the
adjacent card, not by republishing the page, for the reason batch 18 recorded:
the live `post_content` measured 42,492 bytes before these edits while the local
build with all five cards measures 41,699, so the live page still carries
roughly 0.8 KB that `build_tools_hub.py` does not produce. A wholesale
republish would discard it sight unseen. **The residual byte drift on page 1187
is left as an open item rather than resolved by overwriting.**

One card per group, five groups:

| tool | hub group |
|---|---|
| 117 | CRA Accounts, Payroll and GST/HST |
| 118 | Provincial, Non-Resident and Director Exposure |
| 119 | Shareholders and Share Capital |
| 120 | Annual Returns and the Registry |
| 121 | Penalties, Interest and Relief |

## What the gates caught

Two failures on the first gate run, both fixed before anything published, and
both the same rule.

1. **119 exceeded the 6(g) outbound cap** at 22 same-site links against a limit
   of 20, and **121 at 29**. The cap counts every `href` occurrence, so the
   result-screen anchors inside the JavaScript counted too. Those came out of
   both modules and the tools they pointed at are named in prose instead; 121
   also lost four named body links the same way. They ship at 19 and 19.
2. Nothing else. The five are 18, 18, 19, 18, 19.

The DOM suite caught three of its own, all the same defect and all test rather
than page. Marking a radio question unanswered by passing `null` does not work:
the stub only treats a name as unanswered when it is `undefined`, so
`vals.demand = null` returns the string `"null"` and the page reads it as an
answer. Three assertions written that way failed against correct pages. They
omit the key now, and the harness carries a comment saying so.

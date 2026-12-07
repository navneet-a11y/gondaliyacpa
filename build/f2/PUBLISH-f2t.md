# Family 2 batch 20 publish state (tools 122 to 126)

BUILT, GATED, DOM-TESTED, PUBLISHED and CARDED on December 7, 2026, in one run.

- `gate_batch.py build_f2t TOOLS20` clear on all five pages
- `gate_f2_all.py` clear across all 126 Family 2 pages (5 known pre-existing)
- `test_f2t_dom.js` 62 checks, 0 failures: 52 assertions and 10 decoys, every
  decoy caught
- `gate_rank_math.py` unchanged at 20 failures, none of them in this batch: the
  15 long-standing `nil_cost_non_hst_jurisdictions` ones plus five
  over-length descriptions on F6 and F1 pages, logged in `docs/decisions.md`

## All five are Appendix A entries

| # | slug | plan line | bytes | ID | content | meta | term | card |
|---|---|---|---|---|---|---|---|---|
| 122 | cra-letter-response-deadline-calculator | 3018 | 35727 | 3094 | verified | set | f2 | yes |
| 123 | schedule-33-taxable-capital-checker | 2896 | 33827 | 3095 | verified | set | f2 | yes |
| 124 | paid-up-capital-calculator | 2980 | 34470 | 3096 | verified | set | f2 | yes |
| 125 | ontario-corporate-key-checker | 2942 | 35847 | 3097 | verified | set | f2 | yes |
| 126 | t1134-filing-requirement-checker | 2812 | 34987 | 3098 | verified | set | f2 | yes |

All five share the 12,975-byte CSS prefix batches 5 to 19 use.

`nil_calculator` reads **126 published**, 0 draft, 0 future, 0 trashed, matching
the 126 built files, and every one of the five carries `cnf_family` f2
(term_taxonomy_id 15).

## The publish procedure, unchanged from batch 19

Per tool: `wp_create_cpt_item` (rest_base nil_calculator, status publish, slug,
title, content, and the Astra layout meta plus `cnf_primary_keyword`,
`cnf_last_verified_et` and the three Rank Math fields all in the one `meta`
object) -> `wp_add_post_terms` cnf_family ["f2"] -> live byte probe.

Nothing came back as `meta_ignored` on any of the five, so the one-call form
holds for a third batch running.

**The byte probe changed, for the second time, and is now anchored at both
ends.** It cuts the rendered module from `<div class="ei-hero">` to the FIRST
occurrence of the module's own closing `\n})();\n</script>` after that anchor,
in the live page and in the local file alike. Two earlier endings were both
wrong in opposite directions: `rindex('</script>')` runs past the module into
the theme's script tags and reports a difference that is not there (batch 19),
and ending on the page's own `#webpage` JSON-LD stops short of the calculator
JavaScript, which is the half of the module most worth diffing. With the tail
anchor, all five came back **IDENTICAL**, with no entity substitution in any
module script and the stylesheet present:

| tool | module bytes |
|---|---|
| 122 | 22,733 |
| 123 | 20,833 |
| 124 | 21,476 |
| 125 | 22,853 |
| 126 | 21,993 |

## The hub, inserted rather than republished

`/tools/` (page 1187) now links **126 of 126**, verified by fetching the live
page and diffing its tool links against the local build and against the
published slug list: all three sets match exactly, with nothing live that is
not carded, nothing carded that is not live and nothing published without a
card. The `[cnf_child_count type="nil_calculator"]` shortcode renders 126.

The five cards went in with five `wp_replace_in_post` calls, each anchored on
the adjacent card and each sent with `expected_count` 1, rather than by
republishing the page. One card per group, five groups:

| tool | hub group |
|---|---|
| 122 | Deadlines and Dates |
| 123 | The Return Itself: Schedules and GIFI |
| 124 | Shareholders and Share Capital |
| 125 | Annual Returns and the Registry |
| 126 | Provincial, Non-Resident and Director Exposure |

### The page 1187 drift is identified, and it is not in the body

Two corrections to what batches 18 and 19 recorded about this.

**The figure was wrong.** Those entries put the drift at "roughly 0.8 KB" from
42,492 live against 41,699 local, but the live measurement was taken before
five cards went in and the local one after, so the subtraction compared two
different states. Measured on the same state, the drift is **2,245 bytes**: live
`post_content` stood at 43,944 against the 41,699 of the local build before
this batch's cards, and after the five inserts, which add 1,465 bytes, it
stands at 45,409 against 43,164 local. The drift has not moved.

**And it is all in the JSON-LD.** The rendered hub module is byte-identical to
the local build from the stylesheet to the end of the last section, with one
difference of 90 bytes: the `[cnf_child_count]` shortcode rendering as `126`.
The local JSON-LD is 1,004 bytes and the live one 2,931. Live carries a richer
author graph - `@id`, `jobTitle`, `image` and a `worksFor` organization with its
own `@id` - and `dateModified` 2026-11-09, where `build_tools_hub.py` emits a
short author object and 2026-11-20. So the 0.8 KB that batches 18 and 19 would
not overwrite sight unseen was never body copy; it is a better schema graph than
the generator produces, and a republish would still discard it.

The resolution is to teach `build_tools_hub.py` the live author graph rather
than to keep inserting around it. Left as an open item for Navneet, because the
live graph points at `gondaliyacpa.ca/team/sharad-gondaliya-cpa/#person` and a
person `@id` on another domain is a decision rather than a transcription.

The hub's own price wording is `$300.00 plus HST per tax year`, in the bottom
CTA and in the schema description. That is the pre-ruling form, and page 1187 is
one of the pages inside the open `plus HST` migration recorded against the
2026-11-12 sales-tax ruling, not a new divergence.

## What the gates caught

One failure on the first gate run, fixed before anything published.

1. **T123's description was 161 characters against the 160-character Rank Math
   cap.** "see whether a quiet year reaches it" became "see whether yours
   reaches it", which lands at 154.
2. Nothing else. Outbound counts are 16, 16, 15, 16 and 16 against the cap of
   20, the loosest margin in several batches, because none of these five result
   screens needed anchors in the JavaScript.

The DOM suite caught one of its own, and it was the test rather than the page: a
`notWant` of `Not a foreign affiliate` on tool 126's affiliate screen, which the
status table legitimately prints on every screen because it lists all three
bands. The assertion is the headline form `Not a foreign affiliate at` now.

Batch 19's recorded test defect was avoided rather than rediscovered: a radio
question is left unanswered by omitting its name from `vals`, never by passing
`null`. The harness also now carries the matching note for date fields, which
are the opposite case: `parse()` reads `.value` off the element, so a date key
has to be present and an unanswered date is the empty string.

## New in this batch

`pickn()`, in `build_f2t.py`: one radiogroup with more than two options, for
tool 122's four kinds of letter. It emits exactly `yn()`'s markup, which is what
`gate_batch.py` reads for its input-control check and what the wiring reads to
bind listeners, so nothing downstream needed teaching.

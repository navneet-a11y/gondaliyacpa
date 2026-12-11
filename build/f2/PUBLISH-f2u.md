# Family 2 batch 21 publish state (tools 127 to 131)

BUILT, GATED, DOM-TESTED, PUBLISHED and CARDED on December 11, 2026, in one run.

- `gate_batch.py build_f2u TOOLS21` clear on all five pages
- `gate_f2_all.py` clear across all 131 Family 2 pages (5 known pre-existing)
- `test_f2u_dom.js` 43 checks, 0 failures: 33 assertions and 10 decoys, every
  decoy caught
- `gate_rank_math.py` unchanged at 15 failures, none of them in this batch: the
  long-standing `nil_cost_non_hst_jurisdictions` set, logged in
  `docs/decisions.md`
- `build/f16/gate.py` clear on all four hubs after the cards went in

## All five are Appendix A entries, and every figure is cited

| # | slug | plan line | authority | bytes | ID | content | meta | term | card |
|---|---|---|---|---|---|---|---|---|---|
| 127 | federal-dissolution-eligibility-checker | 2818 | CBCA 210(1)-(6) | 36492 | 3418 | IDENTICAL | set | f2 | yes |
| 128 | treaty-based-return-checker | 2908 | ITA 150(1)(a) | 35265 | 3419 | IDENTICAL | set | f2 | yes |
| 129 | section-116-clearance-checker | 2916 | ITA 116(1)-(5) | 36289 | 3420 | IDENTICAL | set | f2 | yes |
| 130 | non-resident-director-checker | 2922 | CBCA 105(1),(3),(3.1) | 35471 | 3421 | IDENTICAL | set | f2 | yes |
| 131 | non-resident-gst-registration-checker | 2926 | ETA 240(1),(6), 148(1) | 36358 | 3422 | IDENTICAL | set | f2 | yes |

Every one of those provisions has a row in
[`docs/statutory-sources.md`](../../docs/statutory-sources.md) quoting the
operative words, retrieved from `laws-lois.justice.gc.ca` on 2026-12-11. The
builder asserts it: `build_f2u.py` reads that file and fails if a provision this
batch cites has no row. That check exists because the batch 20 entry claimed the
plan carried its figures and the plan carries none of them.

All five share the 12,976-byte CSS prefix batches 5 to 20 use.

`nil_calculator` reads **131 published**, 0 draft, 0 future, 0 trashed, matching
the 131 built files, and every one of the five carries `cnf_family` f2
(term_taxonomy_id 15).

## The publish procedure, unchanged from batches 19 and 20

Per tool: `wp_create_cpt_item` (rest_base nil_calculator, status publish, slug,
title, content, and the Astra layout meta plus `cnf_primary_keyword`,
`cnf_last_verified_et` and the three Rank Math fields all in the one `meta`
object) -> `wp_add_post_terms` cnf_family ["f2"] -> live byte probe.

Nothing came back as `meta_ignored` on any of the five, so the one-call form
holds for a fourth batch running.

The byte probe is batch 20's, both ends anchored: `<div class="ei-hero">` to the
first `\n})();\n</script>` after it, in the live page and the local file alike.
All five **IDENTICAL**, no entity substitution in any module script, stylesheet
present:

| tool | module bytes |
|---|---|
| 127 | 23,498 |
| 128 | 22,271 |
| 129 | 23,295 |
| 130 | 22,477 |
| 131 | 23,364 |

Byte-identical matters more than usual here. The DOM test runs against the local
file, so an identical live module is what carries those 43 checks onto the live
page; nothing else was needed to confirm live behaviour.

## One defect caught before publishing, and one found in the manifest

**Two relative hrefs.** Tool 129's forward reference to tool 128 was written as
a bare `/tools/treaty-based-return-checker/`, in the body and in Read Next. Every
other href in the family is absolute, and `check_links.py` reads absolute hrefs.
Caught by reading the rendered page before sending it, fixed by adding a
`P_TREATY` constant like every other link, and the whole batch rebuilt and
re-gated before tool 129 went up. Tools 127 and 128 were already live and are
unaffected; both re-probed IDENTICAL afterwards.

**`docs/seo/live-slugs.json` had a stale `tools` list** at 105 entries against
131 published, so `check_links.py` was reporting 26 live tools as broken
targets. That is the exact failure its own `_note` warns about. Synced from
`build/f16/tools-hub-children.json`, and broken targets across the whole repo
fell from 29 to **3**, all of them genuinely unbuilt pages:
`/answers/does-an-inactive-corporation-have-to-file-a-t2/`,
`/compare/nil-t2-filing-vs-t2-short-filing/` and
`/t183corp-signing-explained/`.

## The hub, inserted rather than republished

`/tools/` (page 1187) now links **131 of 131**, verified by fetching the live
page and checking every slug in `tools-hub-children.json` appears: none
unlinked, 135 cards rendered. Four anchored `wp_replace_in_post` inserts rather
than a republish, for the reason batch 20 recorded: the live page carries a
richer author graph than `build_tools_hub.py` writes, and republishing would
discard it. That remains an open item for Navneet.

Card placement: 127 in Winding Up and Dissolution (5 to 6), 128 and 129 in
Provincial, Non-Resident and Director Exposure (7 to 9), 130 in Annual Returns
and the Registry (13 to 14), 131 in CRA Accounts, Payroll and GST/HST (15 to
16).

## What Appendix A has left

Nineteen slugs, and on the screening recorded in `build_f2u.py` none of them is
buildable as specified: about eighteen are renames of tools already live, and
the rest need a figure or rule from outside the plan that cannot be sourced from
this environment. Three are named with their reason in that docstring:
`/tools/ontario-dissolution-consent-checker/` (ontario.ca refused),
`/tools/gifi-code-lookup-checker/` (canada.ca refused) and
`/tools/capital-dividend-account-calculator/` (the capital gains inclusion rate
moved twice in 2024 and 2025).

**For Sharad Gondaliya:** whether Family 2 stops at 131 or the remaining
nineteen are replaced with subjects outside Appendix A is the same decision the
2026-11-02 entry put to him, and it is now the binding one for this family.

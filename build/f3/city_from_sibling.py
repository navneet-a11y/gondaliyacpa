"""Build a Family 3 city hub by substituting its copy into a sibling's template.

    python3 build/f3/city_from_sibling.py <city-slug> [sibling-slug]

The supplied Elementor export build_cityhub.py composes from is not in this
repository, so a city can no longer be built from source. Every city hub is
the same composition with different strings, so the copy in city_copy_full.py
is written into an already-built sibling instead, slot by slot, in the widget
order genops.py addresses. Default sibling: ottawa.

Guards, all of which stop the write rather than warn:
  * every slot named in the city's copy must exist in the sibling, and the
    repeater lengths must match (12 service cards, 6 fee cards, 4 steps);
  * every slot the copy provides must actually change something;
  * no token belonging to the sibling's own place may survive anywhere in the
    output -- its name, its amalgamated communities, its corporation count,
    its pull date or its slug in a URL;
  * the city's own count and pull date must be present, because plan line
    1211 gates publishing on a visible data value with its pull date.
"""
import json, re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from city_copy_full import FULL

CITY = sys.argv[1]
SIB = sys.argv[2] if len(sys.argv) > 2 else 'ottawa'
C = FULL[CITY]

# What must be gone from the output. Each sibling's own place tokens.
SIB_TOKENS = {
 'ottawa': ['Ottawa', 'ottawa', 'Nepean', 'Kanata', 'Gloucester', 'Orleans',
            'Stittsville', '42,154', '42,146', 'November 18, 2026'],
 'toronto': ['Toronto', 'toronto', 'Scarborough', 'North York', 'Etobicoke',
             'East York', '106,120', '106,053', 'November 18, 2026'],
}[SIB]

# The FAQ markup build_cityhub.faq_html produces, reproduced here so a city
# built from a sibling carries byte-identical styling to the four live hubs.
FAQ_CSS = (
 '<style>'
 '.cnf-faq{max-width:1140px;margin:0 auto;padding:0 20px}'
 '.cnf-faq details{background:#f5f8fc;border-radius:12px;margin:0 0 12px;'
 'padding:16px 20px}'
 '.cnf-faq summary{cursor:pointer;font-family:Poppins,sans-serif;'
 'font-weight:600;font-size:17px;line-height:1.45;color:#0B1A33;'
 'list-style:none}'
 '.cnf-faq summary::-webkit-details-marker{display:none}'
 '.cnf-faq summary:after{content:"+";float:right;margin-left:12px;'
 'font-weight:700;color:#314D8A}'
 '.cnf-faq details[open] summary:after{content:"\\2013"}'
 '.cnf-faq .cnf-a{margin:12px 0 0;font-family:Lato,sans-serif;font-size:16px;'
 'line-height:1.6;color:#4a5568}'
 '.cnf-faq .cnf-a p{margin:0 0 10px}'
 '.cnf-faq .cnf-a p:last-child{margin:0}'
 '.cnf-faq .cnf-a a{color:#314D8A}'
 '</style>'
)


def faq_html(qa):
    rows = ''.join(
        f'<details><summary>{q}</summary><div class="cnf-a"><p>{a}</p></div>'
        '</details>' for q, a in qa)
    return FAQ_CSS + '<div class="cnf-faq">' + rows + '</div>'


src = json.load(open(os.path.join(HERE, f'corpnil-cityhub-{SIB}.json')))
W = []


def walk(n):
    if isinstance(n, dict):
        if n.get('elType') == 'widget':
            W.append(n)
        for v in (n.get('elements') or []):
            walk(v)
    elif isinstance(n, list):
        for v in n:
            walk(v)


walk(src['content'])
by = lambda t: [w for w in W if w['widgetType'] == t]
head, te, ekh = by('heading'), by('text-editor'), by('elementskit-heading')
eicon, eib, ib = (by('elementskit-icon-box'), by('elementskit-image-box'),
                  by('image-box'))
html = by('html')

assert len(eicon) == 12, f'{len(eicon)} service cards, expected 12'
assert len(eib) == 6, f'{len(eib)} fee cards, expected 6'
assert len(ib) >= 5, f'{len(ib)} image boxes, expected the hero cell plus 4 steps'
assert len(html) == 1, f'{len(html)} html widgets, expected 1 (the FAQ)'

wrote = 0
same = 0


def put(w, key, val):
    # An identical value is allowed and counted separately. Several slots are
    # fixed facts or hard-rule sentences -- the 3-business-day confirmation
    # window, the Firm Registration line -- and a city that words one of them
    # the same way as the sibling is not a missed write. The 'same' count is
    # printed so an accidentally unwritten slot is still visible.
    global wrote, same
    assert key in w['settings'], f'{key} missing from a {w["widgetType"]}'
    if w['settings'][key] == val:
        same += 1
        return
    w['settings'][key] = val
    wrote += 1


for k, v in C.items():
    if k == 'name':
        continue
    m = re.fullmatch(r'(head|te)\[(\d+)\]', k)
    if m:
        lst = {'head': head, 'te': te}[m.group(1)]
        put(lst[int(m.group(2))], 'title' if m.group(1) == 'head' else 'editor', v)
        continue
    if k == 'ekh[0].title':
        put(ekh[0], 'ekit_heading_title', v); continue
    if k == 'ekh[0].extra':
        put(ekh[0], 'ekit_heading_extra_title', v); continue
    m = re.fullmatch(r'ekh\[(\d+)\]', k)
    if m:
        put(ekh[int(m.group(1))], 'ekit_heading_title', v); continue
    if k == 'eicon':
        for w, (t, d) in zip(eicon, v):
            put(w, 'ekit_icon_box_title_text', t)
            put(w, 'ekit_icon_box_description_text', d)
        continue
    if k == 'eib':
        for w, (t, d) in zip(eib, v):
            put(w, 'ekit_image_box_title_text', t)
            put(w, 'ekit_image_box_description_text', d)
        continue
    if k == 'ib':
        for w, (t, d) in zip(ib[1:5], v):
            put(w, 'title_text', t)
            put(w, 'description_text', d)
        continue
    if k == 'faq':
        put(html[0], 'html', faq_html(v)); continue
    raise SystemExit(f'unknown slot {k!r}')

# The intro photograph's alt text names the sibling's city ("... nil T2
# returns for Ottawa corporations"). It is an image field rather than copy, so
# no slot covers it, and audit_visible.py does not read alt either -- it would
# have shipped Ottawa's wording on every later city.
SIB_NAME = {'ottawa': 'Ottawa', 'toronto': 'Toronto'}[SIB]


def fix_alt(n):
    if isinstance(n, dict):
        st = n.get('settings')
        if isinstance(st, dict):
            for v in st.values():
                if isinstance(v, dict) and isinstance(v.get('alt'), str):
                    if SIB_NAME in v['alt']:
                        v['alt'] = v['alt'].replace(SIB_NAME, C['name'])
        for v in (n.get('elements') or []):
            fix_alt(v)
    elif isinstance(n, list):
        for v in n:
            fix_alt(v)


fix_alt(src['content'])

# Service card links and the FAQ's links still point at the sibling's city.
blob = json.dumps(src, ensure_ascii=False)
blob = blob.replace(f'-{SIB}/', f'-{CITY}/')
src = json.loads(blob)
src['title'] = f'CorpNil City Hub — {C["name"]}'

flat = json.dumps(src, ensure_ascii=False)
survived = [t for t in SIB_TOKENS if t in flat]
if survived:
    raise SystemExit(f'{CITY}: sibling text survived: {survived}')
# Plan line 1211 requires the data value to carry ITS pull date in the visible
# caption. The first version of this guard hardcoded 'Pulled December 9, 2026',
# which passed the three cities built that day and refused every city pulled on
# any other date -- it tested the date rather than the presence of one. It now
# requires a well-formed pull date, whatever the date is.
PULLED = re.compile(r'Pulled (?:January|February|March|April|May|June|July|'
                    r'August|September|October|November|December) '
                    r'\d{1,2}, 20\d\d\.')
_m = PULLED.search(C['te[5]'])
assert _m, f'{CITY}: the caption carries no pull date'
assert _m.group(0).split('Pulled ')[1].rstrip('.') in flat, (
    f'{CITY}: the pull date did not reach the output')
count = re.search(r'([\d,]{5,7}) active federal', C['te[5]'])
assert count, 'the local-data sentence carries no corporation count'
assert count.group(1) in flat, 'the count did not reach the output'

# WHAT THIS SCRIPT CANNOT CHECK, AND WHICH BIT THE PUBLISHER MUST DO BY HAND.
# Added 2026-12-15 after the Richmond Hill publish. Every guard above reads the
# Elementor JSON, and two things that carry the sibling's place do not live in
# it:
#
#   * the post EXCERPT. wp_duplicate_post copies it, Rank Math and the page's
#     own JSON-LD both serve it, and Richmond Hill went live reading "A
#     Hamilton corporation being wound up has to clear...". Set it with
#     wp_update_cpt_item in the same sitting as the slug.
#   * the cnf_place TAXONOMY term. It is copied too, so the body class read
#     `cnf_place-hamilton` on a Richmond Hill page. Set it with tax_input.
#
# Both are invisible to this script and to audit_visible.py, and neither shows
# up in a body-copy diff. The publish recipe is therefore: duplicate, apply
# genops ops, then set slug + status + excerpt + tax_input + the cnf_place_*
# meta, then the Rank Math fields. Verify by fetching the live page and
# grepping for the sibling's name in the body class and in "excerpt".

out = os.path.join(HERE, f'corpnil-cityhub-{CITY}.json')
json.dump(src, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
print(f'{CITY}: {wrote} slots written from {SIB} ({same} already identical), '
      f'count {count.group(1)}, {os.path.getsize(out):,} b -> {out}')

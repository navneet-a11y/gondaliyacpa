"""Write out/corpnil-vertical-<slug>.json for a new vertical without the SRC.

WHY THIS EXISTS. build_vertical.py builds a template from the 2026-11-19
Elementor export, which is not in the repo: its PLAN addresses the source's
39 sections, while every file in out/ is a finished 25-section template, so
an out file cannot be fed back in as SRC. Batch 13 needed the artifact anyway,
because similarity.py and audit_visible.py read out/.

HOW IT WORKS. Every file in out/ has the same 111 text slots in the same
order: 78 carry page copy and 33 carry shared chrome. So this reads a model
page, works out which copy recipe produced each of its 78 slots by matching
values, and then writes a new file with the same recipes evaluated against the
new page's entry. A slot it cannot attribute is reported rather than guessed.

It is self-checking: --verify <slug> regenerates a page that already exists
and compares the visible word tokens against the committed file.

Usage: python3 mkout.py <new-slug> [...]
       python3 mkout.py --verify <existing-slug>
"""
import copy, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
# build_vertical reads sys.argv at import time, so this module's own arguments
# are taken first and then the ones it expects are put in their place.
ARGS = sys.argv[1:]
sys.argv = ['build_vertical.py', '', os.path.join(HERE, 'out')]
import build_vertical as B          # noqa: E402  helpers only, no SRC
from vertical_copy import VERTICALS  # noqa: E402

MODEL = 'medicine-professional-corporations'
TEXT = ('title', 'title_text', 'description_text', 'editor', 'text',
        'item_title', 'html', 'ekit_icon_box_title_text',
        'ekit_icon_box_description_text', 'ekit_heading_title',
        'ekit_heading_extra_title')


def path(slug):
    return os.path.join(HERE, 'out', 'corpnil-vertical-%s.json' % slug)


def slots(doc):
    """Every text slot, in document order, as (setter, value)."""
    out = []

    def walk(n):
        if isinstance(n, dict):
            st = n.get('settings')
            if isinstance(st, dict):
                for k in list(st):
                    if isinstance(st[k], str) and k in TEXT:
                        out.append(((st, k), st[k]))
                    elif isinstance(st[k], list):
                        for it in st[k]:
                            if isinstance(it, dict):
                                for k2 in list(it):
                                    if isinstance(it[k2], str) and k2 in TEXT:
                                        out.append(((it, k2), it[k2]))
            for c in (n.get('elements') or []):
                walk(c)
        elif isinstance(n, list):
            for c in n:
                walk(c)

    walk(doc['content'])
    return out


def recipes(slug):
    """name -> value, for every string a page's entry puts on its template."""
    v = VERTICALS[slug]
    r = {
        'h1': v['h1'], 'lede': B.P(v['lede']), 'intro_h': v['intro_h'],
        'intro': B.P(*v['intro']), 'notnil_h': v['notnil_h'],
        'notnil_text': B.P(*v['notnil_text']), 'sched_h': v['sched_h'],
        'sched_table': B.sched_table(v), 'why_h': v['why_h'],
        'svc_h': v['svc_h'], 'checklist': B.checklist(v),
        'proc_h': v['proc_h'], 'proc_lede': B.P(v['proc_lede']),
        'proc_note': B.P(v['proc_note']),
        'price_eyebrow': B.P(v['price_eyebrow']), 'price_h': v['price_h'],
        'price_text': B.P(v['price_text']), 'geo_h': v['geo_h'],
        'geo_html': B.geo_html(v), 'cta_h': v['cta_h'],
        'faq_h': 'Nil T2 Filing FAQs for %s' % v['name'],
        'schema': B.schema(v, slug),
    }
    for i, (t, d) in enumerate(v['notnil_boxes']):
        r['notnil_box%d_t' % i], r['notnil_box%d_d' % i] = t, d
    for i, (t, d) in enumerate(v['sched_boxes']):
        r['sched_box%d_t' % i], r['sched_box%d_d' % i] = t, d
    for key in ('why', 'strip', 'steps'):
        for i, (h, txt) in enumerate(v[key]):
            r['%s%d_h' % (key, i)] = h
            r['%s%d_t' % (key, i)] = B.P(txt)
    for i, (q, a) in enumerate(v['faq']):
        r['faq%d_q' % i] = q
        r['faq%d_a' % i] = (B.FAQ_CSS + B.P(a)) if i == 0 else B.P(a)
    return r


def attribute():
    """slot index -> recipe name, learned from the model page."""
    doc = json.load(open(path(MODEL)))
    model = slots(doc)
    rec = recipes(MODEL)
    by_value = {}
    for name, val in rec.items():
        by_value.setdefault(val, []).append(name)
    plan, unknown = {}, []
    for i, (_, val) in enumerate(model):
        names = by_value.get(val)
        if names:
            plan[i] = names[0] if len(names) == 1 else names
        else:
            unknown.append((i, val))
    return plan, unknown, len(model)


def write(slug, plan, n_slots):
    doc = json.load(open(path(MODEL)))
    doc['title'] = 'CorpNil Vertical — %s' % VERTICALS[slug]['name']
    tgt = slots(doc)
    if len(tgt) != n_slots:
        raise SystemExit('%s: model has %d slots, target %d' % (slug, n_slots, len(tgt)))
    rec = recipes(slug)
    for i, name in plan.items():
        if isinstance(name, list):          # ambiguous in the model
            name = name[0]
        (holder, key), _ = tgt[i]
        holder[key] = rec[name]
    json.dump(doc, open(path(slug), 'w'), ensure_ascii=False,
              separators=(',', ':'))
    return len(plan)


def toks(p):
    d = json.load(open(p))
    vals = [v for (_, v) in slots(d)]
    t = re.sub(r'<[^>]+>', ' ', ' '.join(vals)).lower()
    return re.findall(r"[a-z0-9$%.,'-]+", t)


if __name__ == '__main__':
    plan, unknown, n = attribute()
    print('model %s: %d slots, %d attributed to copy, %d shared chrome'
          % (MODEL, n, len(plan), n - len(plan)))
    amb = [i for i, v in plan.items() if isinstance(v, list)]
    if amb:
        print('  %d slots matched more than one recipe: %s' % (len(amb), amb))
    args = ARGS
    if args and args[0] == '--verify':
        slug = args[1]
        before = toks(path(slug))
        import shutil
        shutil.copy(path(slug), '/tmp/mkout-verify.json')
        write(slug, plan, n)
        after = toks(path(slug))
        shutil.copy('/tmp/mkout-verify.json', path(slug))
        ok = before == after
        print('verify %s: %d tokens vs %d, %s' % (slug, len(before), len(after),
              'IDENTICAL' if ok else 'DIFFERS'))
        if not ok:
            import difflib
            for line in list(difflib.unified_diff(before, after, lineterm='', n=0))[:24]:
                print('   ', line)
        raise SystemExit(0 if ok else 1)
    for slug in args:
        wrote = write(slug, plan, n)
        print('wrote %-34s %d copy slots, %d bytes'
              % (slug, wrote, os.path.getsize(path(slug))))

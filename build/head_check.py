"""Check the rendered <head> and JSON-LD of live pages against each other.

WHY THIS EXISTS. Three defects in December 2026 all had the same cause and none
of them was caught by a gate:

  2026-12-15  Richmond Hill published carrying Hamilton's post excerpt, which
              reaches Rank Math's meta description and the JSON-LD.
  2026-12-15  Manitoba page 3478 published without cnf_unique_data_block_json.
  2026-12-16  All five Family 1 batch 18 pages published with Rank Math's
              BreadcrumbList reading "Numbered Holding Corporations", the title
              of post 2682, which every F1 page is duplicated from.

The common cause is that wp_duplicate_post copies POST META, and the build
pipeline only ever reads and writes the Elementor layout. similarity.py,
strongcheck.py and audit_visible.py all read out/*.json, which is the layout
alone. mkout.py cannot see post meta either. So a field that lives in meta can
carry the source page's value onto a published page and every gate still passes.

WHY IT CHECKS RENDERED HTML AND NOT THE REST API. Rank Math's meta is not
exposed to unauthenticated REST: a public read of rank_math_breadcrumb_title
returns an empty string for all 79 F1 pages, including pages where an
authenticated read shows a real value. A checker built on public REST is blind
to the exact field that broke. The rendered page is not: it is also what Google
receives, so checking it tests the thing that actually matters.

WHAT IT CANNOT COVER. Meta that is never rendered - cnf_unique_data_block_json
is the example - does not appear in the HTML, so the Manitoba case above is out
of scope here. That one needs an authenticated pass. This script says so rather
than implying it has the whole problem covered.

THE CHECKS. Five of the six need no per-family knowledge, which is the point:
they compare the page against itself and against its siblings, so they keep
working for a family nobody has taught this script about.

  one-h1        exactly one <h1> on the page
  canonical     rel=canonical is this page's own URL
  bc-agree      Rank Math's BreadcrumbList and the builder's own name the same
                page: one final name must contain the other. This is the check
                that fails on the batch 18 defect, because "Numbered Holding
                Corporations" is not part of "Nil T2 Filing for Esthetics
                Corporations".
  bc-unique     no two pages in a group share a Rank Math breadcrumb name
  desc-unique   no two pages in a group share a meta description. This is the
                check that fails on the Richmond Hill defect.
  banned        head and JSON-LD carry no bare T183, no CRA wording outside
                "registered EFILE electronic filer", and no nine-digit run that
                could be an EFILE number or a GroupID (hard rule 5).

Usage:
    python3 build/head_check.py                 # every group in live-slugs.json
    python3 build/head_check.py nil_vertical    # one post type
    python3 build/head_check.py --slugs a,b,c   # named slugs, any type

Exits 1 on any failure, so it is a gate and not a report. Fetched pages are
cached under the scratchpad for the session so a rerun after a fix is cheap.
"""
import json, os, re, sys, hashlib, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://corpnilfilingfor300.ca'
MANIFEST = os.path.join(ROOT, 'docs/seo/live-slugs.json')
CACHE = os.environ.get('HEAD_CHECK_CACHE', '/tmp/claude-0/head-check-cache')

# Group name in live-slugs.json -> the URL prefix its slugs sit under.
PREFIX = {'root': '', 'answers': 'answers/', 'best': 'best/', 'blog': 'blog/',
          'compare': 'compare/', 'deadlines': 'deadlines/', 'guides': 'guides/',
          'pricing': 'pricing/', 'start': 'start/', 'tools': 'tools/',
          'reviews': 'reviews/', 'case-studies': 'case-studies/'}

BANNED = [
    (r'(?<!T183CORP)\bT183\b(?!CORP)', 'bare T183 (rule 2)'),
    (r'\bCRA[- ](?:authorized|authorised|approved|certified|partner|agent)\b', 'CRA wording (rule 1)'),
    (r'\bauthorized (?:CRA|Canada Revenue Agency) (?:filer|agent|partner)\b', 'CRA wording (rule 1)'),
    (r'\b\d{9}\b', 'nine-digit run, possible EFILE number or GroupID (rule 5)'),
]


def fetch(url):
    os.makedirs(CACHE, exist_ok=True)
    key = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + '.html')
    if os.path.exists(key):
        return open(key, encoding='utf-8', errors='replace').read()
    req = urllib.request.Request(url, headers={'User-Agent': 'corpnil-head-check'})
    try:
        body = urllib.request.urlopen(req, timeout=90).read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        body = '<!--HTTP %d-->' % e.code
    except Exception as e:
        body = '<!--ERR %s-->' % e
    open(key, 'w', encoding='utf-8').write(body)
    return body


def ldjson_blocks(html):
    return re.findall(r'<script[^>]*type=[\'"]application/ld\+json[\'"][^>]*>(.*?)</script>',
                      html, re.S | re.I)


def breadcrumb_tails(html):
    """Final item name of every BreadcrumbList on the page, in document order."""
    out = []
    for raw in ldjson_blocks(html):
        if 'BreadcrumbList' not in raw:
            continue
        try:
            data = json.loads(raw)
        except Exception:
            # Fall back to a regex when the block is not strict JSON.
            names = re.findall(r'"name"\s*:\s*"([^"]+)"', raw)
            if names:
                out.append(names[-1])
            continue
        for node in (data.get('@graph') or [data]):
            if isinstance(node, dict) and node.get('@type') == 'BreadcrumbList':
                items = node.get('itemListElement') or []
                if items:
                    last = items[-1]
                    nm = None
                    if isinstance(last, dict):
                        # Rank Math nests the label inside `item`; the builder's
                        # own graph puts it directly on the ListItem. Reading
                        # only one of the two shapes is how the first version of
                        # this script passed the decoy it was written for.
                        nm = last.get('name')
                        if not nm and isinstance(last.get('item'), dict):
                            nm = last['item'].get('name')
                    if nm:
                        out.append(nm)
    return out


def inspect(url):
    html = fetch(url)
    head = html.split('</head>')[0]
    m = re.search(r'<!--(HTTP \d+|ERR .*?)-->', html)
    return {
        'url': url,
        'error': m.group(1) if m else None,
        'h1': re.findall(r'<h1[\b >]', html) or re.findall(r'<h1', html),
        'h1_text': [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).strip()
                    for t in re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.S)],
        'canonical': (re.search(r'rel=["\']canonical["\'] href=["\']([^"\']+)', head) or [None, ''])[1],
        'desc': (re.search(r'<meta name=["\']description["\'] content=["\']([^"\']*)', head) or [None, ''])[1],
        'tails': breadcrumb_tails(html),
        'ld': ' '.join(ldjson_blocks(html)),
        'head': head,
    }


def norm(s):
    return re.sub(r'\s+', ' ', (s or '')).strip().lower()


def main():
    args = [a for a in sys.argv[1:]]
    man = json.load(open(MANIFEST))
    targets = []  # (group, slug, url)
    if args and args[0] == '--slugs':
        for s in args[1].split(','):
            targets.append(('(named)', s, '%s/%s/' % (SITE, s.strip('/'))))
    else:
        want = set(args)
        for group, v in man.items():
            if group.startswith('_') or not isinstance(v, (dict, list)):
                continue
            buckets = v.items() if isinstance(v, dict) else [(group, v)]
            for post_type, slugs in buckets:
                if not isinstance(slugs, list):
                    continue
                if want and post_type not in want and group not in want:
                    continue
                pre = PREFIX.get(group, group + '/')
                for s in slugs:
                    targets.append(('%s/%s' % (group, post_type), s,
                                    '%s/%s%s/' % (SITE, pre, s)))
    if not targets:
        print('no pages selected'); return 1

    print('head_check: %d pages' % len(targets))
    with ThreadPoolExecutor(max_workers=12) as ex:
        info = list(ex.map(lambda t: inspect(t[2]), targets))

    fails = []
    by_group = {}
    for (group, slug, url), d in zip(targets, info):
        by_group.setdefault(group, []).append((slug, d))

        if d['error']:
            fails.append((slug, 'fetch', d['error'])); continue
        if len(d['h1']) != 1:
            fails.append((slug, 'one-h1', '%d <h1> on the page' % len(d['h1'])))
        if d['canonical'] and norm(d['canonical']) != norm(url):
            fails.append((slug, 'canonical', 'points at %s' % d['canonical']))

        tails = d['tails']
        if len(tails) >= 2:
            a, b = norm(tails[0]), norm(tails[-1])
            if a not in b and b not in a:
                fails.append((slug, 'bc-agree',
                              'breadcrumbs disagree: %r vs %r' % (tails[0], tails[-1])))
        for pat, why in BANNED:
            hit = re.search(pat, d['head'] + ' ' + d['ld'])
            if hit:
                fails.append((slug, 'banned', '%s: %r' % (why, hit.group(0))))

    for group, rows in by_group.items():
        for field, label in (('desc', 'desc-unique'), (None, 'bc-unique')):
            seen = {}
            for slug, d in rows:
                if d['error']:
                    continue
                val = norm(d['desc']) if field else norm(d['tails'][0] if d['tails'] else '')
                if not val:
                    continue
                seen.setdefault(val, []).append(slug)
            for val, slugs in seen.items():
                if len(slugs) > 1:
                    fails.append((', '.join(sorted(slugs)[:4]), label,
                                  '%d pages share %r' % (len(slugs), val[:70])))

    if not fails:
        print('OK: %d pages, no head or JSON-LD inconsistency.' % len(targets))
        print('NOTE: meta that is never rendered (cnf_unique_data_block_json and '
              'the other cnf_* fields) is out of scope here and needs an '
              'authenticated pass.')
        return 0
    print('\n%d FAILURES\n' % len(fails))
    for slug, kind, detail in fails:
        print('  %-11s %-52s %s' % (kind, slug[:52], detail))
    return 1


if __name__ == '__main__':
    sys.exit(main())

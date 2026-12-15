#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerate docs/seo/live-slugs.json from the live REST API.

WHY THIS EXISTS
---------------
check_links.py validates every internal href in build/**/*.html against
docs/seo/live-slugs.json. That manifest is a snapshot, and a stale snapshot
makes the checker lie in the dangerous direction: a link to a page published
after the snapshot reads as BROKEN when it is live. A checker that cries wolf
gets ignored, and then a real break walks past it.

That exact failure has now happened three times:

  2026-12-11  the file carried not one of the 69 live Family 1 slugs, because
              nothing had ever added them.
  2026-12-14  no "best" group at all, although check_links.py maps that
              prefix, so all 19 Family 6 URLs were unresolvable; and
              "compare" was stale at 20 against 21 live, missing
              nil-t2-filing-vs-t2-short-filing, the 6(g)-mandatory link
              target on every F6 page.
  2026-12-15  "answers" stale at 46 against 47 live, missing
              does-an-inactive-corporation-have-to-file-a-t2, and
              t183corp-signing-explained missing from "root" -- both LIVE and
              both reported broken for weeks.

Each time the fix was hand-assembled for that one gap, which is why it came
back. This script replaces the hand-assembly: it pulls every group from the
REST API, so no group can be forgotten and no count can drift.

    python3 build/sync_live_slugs.py          # rewrite the manifest
    python3 build/sync_live_slugs.py --check  # exit 1 if it is stale

Run --check before any publish batch and the rewrite after one.
"""
import io
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = 'https://corpnilfilingfor300.ca'
MANIFEST = os.path.join(ROOT, 'docs', 'seo', 'live-slugs.json')

# manifest key -> the post types whose live slugs make up that group.
# A group's URL prefix comes from the CPT's own rewrite base, so one type maps
# to one group, except "root", which is every slug that sits at the site root.
GROUPS = {
    'tools':        ['nil_calculator'],
    'compare':      ['nil_comparison'],
    'answers':      ['nil_question'],
    'guides':       ['nil_guide'],
    'deadlines':    ['nil_deadline'],
    'pricing':      ['nil_cost'],
    'blog':         ['posts'],
    'start':        ['nil_first_filing'],
    'best':         ['nil_listicle'],
    'case-studies': ['nil_case_study'],
    'reviews':      ['nil_review_hub'],
    'root':         ['pages', 'nil_vertical', 'nil_city_hub',
                     'nil_service_place'],
}


def fetch(rest_base):
    """Every published slug of one post type, following pagination."""
    out, page = [], 1
    while True:
        url = ('%s/wp-json/wp/v2/%s?_fields=slug&status=publish'
               '&per_page=100&page=%d' % (SITE, rest_base, page))
        req = urllib.request.Request(url, headers={'User-Agent': 'link-manifest-sync'})
        with urllib.request.urlopen(req, timeout=60) as r:
            total_pages = int(r.headers.get('X-WP-TotalPages') or 1)
            batch = json.loads(r.read().decode('utf-8'))
        out.extend(d['slug'] for d in batch if d.get('slug'))
        if page >= total_pages:
            return out
        page += 1


def pull():
    live = {}
    for key, types in sorted(GROUPS.items()):
        slugs = []
        for t in types:
            got = fetch(t)
            slugs.extend(got)
            sys.stderr.write('  %-14s %-20s %4d\n' % (key, t, len(got)))
        live[key] = sorted(set(slugs))
    return live


def render(live, note, pulled):
    """Write the manifest byte-for-byte in its established format:
    one-space indent at the top level, two inside each array, sorted."""
    lines = ['{', ' "_note": %s,' % json.dumps(note),
             ' "_pulled": %s,' % json.dumps(pulled)]
    keys = [k for k in ('tools', 'best', 'compare', 'answers', 'guides',
                        'deadlines', 'pricing', 'blog', 'start',
                        'case-studies', 'reviews', 'root') if k in live]
    for i, k in enumerate(keys):
        lines.append(' %s: [' % json.dumps(k))
        for j, s in enumerate(live[k]):
            lines.append('  %s%s' % (json.dumps(s),
                                     ',' if j < len(live[k]) - 1 else ''))
        lines.append(' ]%s' % (',' if i < len(keys) - 1 else ''))
    lines.append('}')
    return '\n'.join(lines) + '\n'


def main():
    check = '--check' in sys.argv
    old = json.load(io.open(MANIFEST, encoding='utf-8'))
    sys.stderr.write('Pulling live slugs from %s\n' % SITE)
    live = pull()

    drift = []
    for k in sorted(set(list(live) + [x for x in old if not x.startswith('_')])):
        was, now = set(old.get(k) or []), set(live.get(k) or [])
        if was != now:
            drift.append((k, len(was), len(now),
                          sorted(now - was), sorted(was - now)))

    if not drift:
        print('live-slugs.json is current: %d groups, %d slugs.'
              % (len(live), sum(len(v) for v in live.values())))
        return 0

    for k, was, now, added, gone in drift:
        print('%s: %d -> %d' % (k, was, now))
        for s in added:
            print('    + %s  (live, was missing)' % s)
        for s in gone:
            print('    - %s  (in manifest, not live)' % s)

    if check:
        print('\nSTALE. Run without --check to rewrite.')
        return 1

    note = old.get('_note', '')
    pulled = os.environ.get('PULLED_NOTE', '')
    if not pulled:
        print('\nSet PULLED_NOTE to describe this pull.')
        return 1
    io.open(MANIFEST, 'w', encoding='utf-8').write(render(live, note, pulled))
    print('\nRewrote %s: %d groups, %d slugs.'
          % (MANIFEST, len(live), sum(len(v) for v in live.values())))
    return 0


if __name__ == '__main__':
    sys.exit(main())

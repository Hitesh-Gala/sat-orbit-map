# -*- coding: utf-8 -*-
"""Find satellites whose remarks have fallen behind the record.

Shiyan-33 is why this exists. It fired what is reported to be the first
space-based missile interceptor in October 2026, and the compendium still
described it with the generic Shiyan series blurb - "heterogeneous and poorly
documented" - because `compendium.json` is built from CelesTrak's SATCAT, which
carries catalogue facts and nothing else, and the prose lives in
`compendium_notes.py`, which is written by hand. Nothing in the pipeline reads
the news, so an event reaches the page only if a person puts it there.

That gap cannot be closed by hand across 2,334 satellites. This script closes
the loop instead: it asks the same news searches the site's own ticker uses
which satellites are being written about, and reports the ones carrying only
series prose. It does not write anything - deciding what a story means, and
whether a source is good enough to cite, is the part that has to stay human.

Three checks:

  keys   Every key in SATS must match a catalogue name exactly, or it silently
         does nothing. This is the trap CLAUDE.md warns about and it is the
         cheapest thing here, so it always runs.
  news   Headlines from the ticker's own feeds, matched against catalogue
         names. A named satellite with no individual note is a candidate.
  stale  Satellites the catalogue itself marks as interesting - RPO-classified,
         recently launched, or in a cover-name series - that have only series
         prose. A standing backlog rather than a bug.

Run:  python scripts/audit_compendium_notes.py            (keys + stale)
      python scripts/audit_compendium_notes.py --news     (adds the feed pull)
"""

import io
import json
import os
import re
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import compendium_notes as N  # noqa: E402

DATA = os.path.join(ROOT, 'data', 'compendium.json')
UA = 'NAZAR-atlas/1.0 (static site data check)'

# The ticker's own searches, narrowed to the satellites this page is about.
# `when:1y` matches news-core.js's backfill window - a note that is a year
# behind is exactly what this is looking for.
FEEDS = [
    ('China satellite', 'https://news.google.com/rss/search?q=china+satellite+'
     '(orbit+OR+manoeuvre+OR+maneuver+OR+intercept+OR+rendezvous)+when:1y&hl=en-US&gl=US&ceid=US:en'),
    ('Chinese military space', 'https://news.google.com/rss/search?q='
     '(Shijian+OR+Shiyan+OR+Yaogan+OR+%22TJS%22)+satellite+when:1y&hl=en-US&gl=US&ceid=US:en'),
    ('Counterspace', 'https://news.google.com/rss/search?q=china+'
     '(counterspace+OR+%22anti-satellite%22+OR+%22space+weapon%22+OR+%22proximity+operations%22)+when:1y'
     '&hl=en-US&gl=US&ceid=US:en'),
]


def load():
    d = json.load(io.open(DATA, encoding='utf-8'))
    return d['sats']


# --- keys -------------------------------------------------------------------

def check_keys(sats):
    """A SATS key that matches no catalogue name is dead prose."""
    names = set((s.get('n') or '').upper() for s in sats)
    dead = sorted(k for k in N.SATS if k.upper() not in names)
    print('== SATS keys ==')
    print('   %d keys, %d matched, %d matching nothing' %
          (len(N.SATS), len(N.SATS) - len(dead), len(dead)))
    for k in dead:
        print('   !! no catalogue row named %r - its note is never shown' % k)
    return dead


# --- news -------------------------------------------------------------------

def catalogue_patterns(sats):
    """Map a regex for each satellite's name onto the satellite.

    Headlines write "Shiyan-33" where the catalogue says "SHIYAN-33", and
    "SJ-25" where it says "SHIJIAN-25 (SJ-25)". Both forms are matched, and a
    bare series word is not: "Shijian" alone would match every story about any
    of them and tell us nothing about which one.
    """
    pats = []
    for s in sats:
        n = (s.get('n') or '').strip()
        if not n:
            continue
        forms = set()
        base = re.sub(r'\s*\(.*?\)\s*', ' ', n).strip()      # SHIYAN-33
        inner = re.findall(r'\((.*?)\)', n)                   # SJ-25
        for f in [base] + inner:
            f = f.strip()
            # Needs a number to be specific enough to be worth matching.
            if len(f) >= 4 and re.search(r'\d', f):
                forms.add(f)
        for f in forms:
            # "SHIYAN-33" should also catch "Shiyan 33" and "Shiyan-33A".
            rx = re.escape(f).replace(r'\-', r'[\s\-]?').replace(r'\ ', r'[\s\-]?')
            pats.append((re.compile(r'(?<![A-Za-z0-9])' + rx + r'(?![0-9])', re.I), s))
    return pats


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode('utf-8', 'replace')


def check_news(sats):
    pats = catalogue_patterns(sats)
    have = set(k.upper() for k in N.SATS)
    print('\n== news ==')
    titles = []
    for label, url in FEEDS:
        try:
            xml = fetch(url)
        except (urllib.error.URLError, OSError) as e:
            print('   %-22s unreachable (%s)' % (label, e))
            continue
        got = re.findall(r'<title>(.*?)</title>', xml, re.S)[1:]   # [0] is the feed
        got = [re.sub(r'<.*?>', '', t).strip() for t in got]
        titles.extend(got)
        print('   %-22s %d headlines' % (label, len(got)))
    if not titles:
        print('   no feed answered - nothing to check against')
        return []

    hits = {}
    for t in titles:
        for rx, s in pats:
            if rx.search(t):
                hits.setdefault(s['n'], {'sat': s, 'lines': set()})['lines'].add(t[:120])

    gaps = [h for n, h in hits.items() if n.upper() not in have]
    print('   %d catalogue satellites named in the news, %d of them with only '
          'series prose' % (len(hits), len(gaps)))
    for h in sorted(gaps, key=lambda x: x['sat']['n']):
        s = h['sat']
        print('\n   -- %s  (%s, %s, launched %s)' %
              (s['n'], s.get('f'), s.get('o'), s.get('l')))
        for line in sorted(h['lines'])[:4]:
            print('      %s' % line)
    return gaps


# --- stale ------------------------------------------------------------------

COVER = re.compile(r'^(TJS|SHIYAN|SHIJIAN|YAOGAN)', re.I)


def check_stale(sats):
    """The standing backlog: catalogue-flagged interest, series prose only."""
    have = set(k.upper() for k in N.SATS)
    def interesting(s):
        if (s.get('n') or '').upper() in have:
            return None
        n = s.get('n') or ''
        if s.get('f') == 'RPO' and (s.get('l') or '') >= '2025':
            return 'RPO, launched %s' % s.get('l')
        if COVER.match(n) and s.get('o') in ('GEO', 'IGSO', 'MOL', 'HEO'):
            return 'cover-name series in %s' % s.get('o')
        return None
    rows = [(s, why) for s in sats for why in [interesting(s)] if why]
    print('\n== standing backlog ==')
    print('   %d satellites the catalogue flags as individually interesting '
          'but which carry only series prose' % len(rows))
    for s, why in sorted(rows, key=lambda r: (r[0].get('l') or ''), reverse=True)[:25]:
        print('   %-26s %-28s %s' % (s['n'][:26], why, s.get('l')))
    if len(rows) > 25:
        print('   ... and %d more' % (len(rows) - 25))
    return rows


def main():
    sats = load()
    print('compendium: %d satellites, %d with an individual note\n'
          % (len(sats), len(N.SATS)))
    dead = check_keys(sats)
    if '--news' in sys.argv:
        check_news(sats)
    check_stale(sats)
    # A dead key is the only thing here that is unambiguously a mistake; the
    # backlog is a judgement call and must not fail a build.
    return 1 if dead else 0


if __name__ == '__main__':
    sys.exit(main())

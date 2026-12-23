# -*- coding: utf-8 -*-
"""Merge the December 2026 pass into data/indi-space.json.

Writes through a temp file and os.replace, because io.open(p,'w') truncates
on open and a crash mid-write would leave the roster destroyed.
"""
import io, os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from indispace_2027 import NEW, DEV26, PRED27, NO_NEWS, SECTOR_27, D, P

out = io.open(1, 'w', encoding='utf-8', closefd=False)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'data', 'indi-space.json')
data = json.load(io.open(p, encoding='utf-8'))
before = len(data)

# ---- 1. append the new companies, numbered on from the existing roster
have = {c['name'] for c in data}
added = []
for c in NEW:
    if c['name'] in have:
        out.write('  skip (already present): %s\n' % c['name'])
        continue
    data.append(dict(c))
    added.append(c['name'])

# Renumber the whole roster alphabetically so `num` stays meaningful and the
# "n / total" counter in the modal header is right. The page sorts by name
# anyway, so this matches what a reader sees.
data.sort(key=lambda c: c['name'].lower())
for i, c in enumerate(data, 1):
    c['num'] = str(i)

# ---- 2. the 2026 record and the 2027 outlook
hit26 = hit27 = fall26 = fall27 = 0
for c in data:
    n = c['name']
    if n in DEV26:
        c['dev2026'] = DEV26[n]; hit26 += 1
    else:
        c['dev2026'] = D([NO_NEWS]); fall26 += 1
    if n in PRED27:
        c['pred2027'] = PRED27[n]; hit27 += 1
    else:
        items, basis = SECTOR_27[c['cat']]
        c['pred2027'] = P(list(items), basis); fall27 += 1

# ---- 3. key order, so a diff of this file stays readable
ORDER = ['num', 'name', 'sector', 'cat', 'hook', 'snapshot', 'achievements',
         'bios', 'story', 'quote', 'dev2026', 'pred2027', 'clashes',
         'datawall', 'siteUpdate', 'fromDataWall', 'researchNote',
         'sources', 'website']
def ordered(c):
    o = {}
    for k in ORDER:
        if k in c: o[k] = c[k]
    for k in c:                       # anything not in ORDER keeps its place
        if k not in o: o[k] = c[k]
    return o
data = [ordered(c) for c in data]

blob = json.dumps(data, ensure_ascii=False, indent=1).encode('utf-8')
io.open(p + '.tmp', 'wb').write(blob)
os.replace(p + '.tmp', p)

out.write('\nroster %d -> %d (%d added)\n' % (before, len(data), len(added)))
out.write('2026 sections: %d researched, %d stated-absent\n' % (hit26, fall26))
out.write('2027 sections: %d company-specific, %d sector-level\n' % (hit27, fall27))
out.write('\nadded:\n')
for n in sorted(added): out.write('  %s\n' % n)
# Any DEV26/PRED27 key that matched nothing is a typo in the name - loud, not silent.
names = {c['name'] for c in data}
orphan = sorted((set(DEV26) | set(PRED27)) - names)
if orphan:
    out.write('\n*** KEYS MATCHING NO COMPANY (fix these) ***\n')
    for n in orphan: out.write('  %s\n' % n)
out.flush()

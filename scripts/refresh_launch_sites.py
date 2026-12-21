# -*- coding: utf-8 -*-
"""Refresh the atlas's launch-site figures against The Space Devs' Launch Library.

The `la` column was a set of hand estimates, some of them years stale and none
of them from one definition - Cape Canaveral read 950 against a catalogued
1,136, Jiuquan 200 against 306, Rocket Lab's LC-1 50 against 89.

Two things matter about how this is done.

**The mapping is explicit.** A fuzzy name match looked tempting and was tried;
it put Alcantara's count on Taiyuan and Kourou's on Satish Dhawan, because
"Space Centre" is a common substring. Every site is pinned to a Launch Library
location id by hand, and a site with no counterpart there keeps whatever it had
rather than being given a number from the nearest-looking row.

**The figure now means one thing.** The Launch Library's `total_launch_count`
is what *they* have catalogued for that location. For the orbital ranges that is
comprehensive and better than any estimate here. For the old suborbital ranges -
Kapustin Yar, White Sands, Woomera - it is far below the true historical total,
which runs to thousands of sounding rockets nobody keeps a tidy count of. The
old numbers were not that total either, so this is not a loss of accuracy; it is
the column finally having a definition, and the hover card names the source so
the figure can be checked.

Run: python scripts/refresh_launch_sites.py
"""
import io
import json
import os
import sys
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(REPO, 'data', 'launch-map.json')
API = 'https://ll.thespacedevs.com/2.2.0/location/?limit=100&format=json'
UA = 'NAZAR-atlas/1.0 (static site data refresh)'

# Atlas site name -> Launch Library location id. Checked one by one against the
# endpoint's own listing; `None` means the Launch Library has no counterpart and
# the site keeps its existing figure.
LL_ID = {
    'Cape Canaveral Space Force Station': 12,
    'Kennedy Space Center (LC-39)': 27,
    'Vandenberg Space Force Base': 11,
    'Wallops Flight Facility': 21,
    'Pacific Spaceport Complex - Alaska': 25,
    'Starbase (Boca Chica)': 143,
    'Blue Origin Launch Site One': 29,          # "Corn Ranch, Van Horn, TX"
    'Mojave Air & Space Port': None,            # air-launch origin, not a LL location
    'Spaceport America': 31,
    'Baikonur Cosmodrome': 15,
    'Plesetsk Cosmodrome': 6,
    'Vostochny Cosmodrome': 18,
    'Kapustin Yar': 30,
    'Yasny (Dombarovsky) Launch Base': 5,
    'Jiuquan Satellite Launch Center': 17,
    'Taiyuan Satellite Launch Center': 19,
    'Xichang Satellite Launch Center': 16,
    'Wenchang Space Launch Site': 8,
    'Haiyang Eastern Spaceport (Sea)': 185,
    'Satish Dhawan Space Centre (Sriharikota)': 14,
    'Thumba Equatorial Rocket Launching Station': None,   # sounding rockets only
    'Kulasekarapattinam Spaceport': 187,
    'Guiana Space Centre (Kourou)': 13,
    'Andoya Space': 161,
    'Esrange Space Center': 178,
    'SaxaVord Spaceport': 157,
    'Sutherland Spaceport': 159,
    'Tanegashima Space Center': 26,
    'Uchinoura Space Center': 24,
    'Naro Space Center': 9,
    'Sohae Satellite Launching Station': 7,
    'Rocket Lab LC-1, Mahia': 10,
    'Woomera Range Complex': 152,
    'Arnhem Space Centre': 160,
    'Bowen Orbital Spaceport': 181,
    'Whalers Way Orbital Launch Complex': 156,
    'Palmachim Airbase': 4,
    'Imam Khomeini Spaceport (Semnan)': 2,
    'Alcantara Launch Center': 150,
    'Luigi Broglio Space Centre (San Marco)': 151,
    'Hammaguir': 147,                           # "Interarmy Special Vehicles Test Centre"
    'Overberg Test Range': None,
    'Hokkaido Spaceport (Taiki)': 32,
    'Spaceport Kii (Kushimoto)': 166,
    'Shahrud Missile Test Site': 145,
    'Reagan Test Site (Kwajalein / Omelek)': 142,
    'Tonghae Satellite Launching Ground': 153,
    'El Arenosillo Test Centre': 163,
    'Koonibba Test Range': 164,
    'Pacific Missile Range Facility (Barking Sands)': 1,
    'Etlaq Spaceport': 186,
}

# Launch Library locations the atlas had no marker for at all.
MISSING = [
    {'n': 'Svobodny Cosmodrome', 't': 'launch', 'lat': 51.700, 'lon': 128.000,
     'cty': 'Russia', 'el': 300, 'ar': 410, 'la': None, 'est': '1996',
     'op': 'Russian Aerospace Forces (closed)',
     'nb': 'A missile division converted to a cosmodrome in the 1990s and shut in '
           '2007 after five launches. Vostochny was then built next to it, on the '
           'same argument that had justified Svobodny: somewhere to launch from '
           'that is not in another country.',
     'll': 146},
    {'n': 'White Sands Missile Range', 't': 'launch', 'lat': 32.381, 'lon': -106.476,
     'cty': 'United States', 'el': 1200, 'ar': 8300, 'la': None, 'est': '1945',
     'op': 'US Army',
     'nb': 'Where America learned rocketry, on captured V-2s from 1946. It still '
           'flies sounding rockets and missile tests, and the orbital count below '
           'is a tiny fraction of what has gone up from here.',
     'll': 155},
    {'n': 'Edwards Air Force Base', 't': 'launch', 'lat': 34.905, 'lon': -117.884,
     'cty': 'United States', 'el': 700, 'ar': 1200, 'la': None, 'est': '1933',
     'op': 'US Air Force',
     'nb': 'A dry lake bed that became the flight-test centre - X-15 to the edge of '
           'space, the Shuttle\u2019s landing strip for two decades, and the runway '
           'Pegasus air-launches still roll down. Nothing goes to orbit from the '
           'ground here, which is why the count is zero.',
     'll': 162},
    {'n': 'Sea Launch (Odyssey platform)', 't': 'launch', 'lat': 0.000, 'lon': -154.000,
     'cty': 'International waters (Pacific)', 'el': 0, 'ar': None, 'la': None,
     'est': '1999', 'op': 'Sea Launch AG, later S7 (dormant)',
     'nb': 'A converted oil rig that sailed to the equator to launch, where the '
           'Earth\u2019s rotation gives the most help and a geostationary payload '
           'needs no plane change. Forty launches to 2014. The marker is the usual '
           'launch point at 154\u00b0 W - the platform moved, so no fixed position '
           'is correct.',
     'll': 3},
]


def fetch():
    req = urllib.request.Request(API, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode('utf-8'))


def main():
    try:
        doc = fetch()
    except Exception as e:                      # noqa: BLE001 - any failure is the same
        print('Launch Library unreachable (%s) - nothing written.' % e)
        return 1

    by_id = {r['id']: r for r in doc.get('results', [])}
    print('Launch Library: %d of %d locations' % (len(by_id), doc.get('count', 0)))
    if len(by_id) < 40:
        print('thin response - refusing to rewrite the file on it.')
        return 1

    sites = json.load(io.open(P, encoding='utf-8'))
    by_name = {s['n']: s for s in sites}

    # --- sites the atlas was missing -------------------------------------
    added = []
    for m in MISSING:
        if m['n'] in by_name:
            continue
        rec = dict(m)
        rec.pop('ll')
        sites.append(rec)
        by_name[rec['n']] = rec
        LL_ID[rec['n']] = m['ll']
        added.append(rec['n'])

    # --- counts ----------------------------------------------------------
    changed, same, unmapped, missing_id = [], 0, [], []
    for s in sites:
        if s['t'] != 'launch':
            continue
        if s['n'] not in LL_ID:
            unmapped.append(s['n'])
            continue
        lid = LL_ID[s['n']]
        if lid is None:
            continue
        r = by_id.get(lid)
        if r is None:
            missing_id.append('%s (id %s)' % (s['n'], lid))
            continue
        new = r.get('total_launch_count')
        if new is None:
            continue
        old = s.get('la')
        if old != new:
            changed.append((s['n'], old, new))
            s['la'] = new
        else:
            same += 1
        # Fill a missing picture from the location's own map image. Pad-level
        # images already on a site are better framed, so they are left alone.
        if not s.get('img') and r.get('map_image'):
            s['img'] = r['map_image']
            s['imgCredit'] = 'The Space Devs \u00b7 Launch Library'

    io.open(P, 'w', encoding='utf-8', newline='\n').write(
        json.dumps(sites, ensure_ascii=False, indent=1))

    if added:
        print('\nsites added (%d): %s' % (len(added), ', '.join(added)))
    print('\ncounts updated: %d   unchanged: %d' % (len(changed), same))
    for n, o, w in sorted(changed, key=lambda x: -(x[2] or 0)):
        print('  %-46s %6s -> %6s' % (n[:46], o, w))
    if unmapped:
        print('\nNOT in the id map - add them there, do not guess: %s' % ', '.join(unmapped))
    if missing_id:
        print('\nmapped to an id the API no longer returns: %s' % ', '.join(missing_id))
    tot = sum(s.get('la') or 0 for s in sites if s['t'] == 'launch')
    print('\nlaunch sites: %d   catalogued launches across them: %s'
          % (sum(1 for s in sites if s['t'] == 'launch'), '{:,}'.format(tot)))
    return 0


if __name__ == '__main__':
    sys.exit(main())

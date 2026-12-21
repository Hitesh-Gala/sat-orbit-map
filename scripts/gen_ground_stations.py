# -*- coding: utf-8 -*-
"""Give the atlas a ground-station layer of its own.

The map already carried the antennas, but filed under `facility` beside JPL,
Marshall and the mission-control centres - so the thing that actually talks to
a satellite shared a colour and a legend entry with the places that build one.
This splits them: `ground` is an antenna site (telemetry, tracking, command, or
bulk data and imagery downlink), `facility` is what is left - research centres
and the control rooms that reach a satellite *through* a ground station rather
than directly.

Two jobs:

  1. Reclassify.  40 of the 46 `facility` markers are antenna sites and move to
     `ground`.  The six that stay are JPL, Marshall, Goddard, ESOC, the Xi'an
     Satellite Control Center and the Beijing Aerospace Control Center.

  2. Add.  ~55 stations the map was missing, with the per-site detail a hover
     card can carry: antennas (`ant`), frequency bands (`bd`), what the place
     does (`fn`) and what else sits on it (`co`).

Sourcing note.  China's layer is three separate networks that are easy to
conflate and are kept apart here: the PLA Aerospace Force's TT&C stations under
the Xi'an Satellite Control Center; the Chinese Academy of Sciences' remote
sensing receiving stations; and since about 2018 a commercial tier - Emposat and
its competitors - which is where Qitaihe, Jinghe and Zhongwei belong.  Several
commercial sites are published only as a county name, so the marker is the town
and the note says so rather than implying a surveyed antenna position.  The same
convention the GNSS layer already uses.
"""
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ground_station_notes import ENRICH

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(REPO, 'data', 'launch-map.json')

# ---------------------------------------------------------------- what a site does
TTC = ('TT&C station - the two-way link. Commands go up, telemetry on the '
       'spacecraft\u2019s health comes down, and the Doppler shift on the carrier '
       'is itself the measurement that keeps the orbit known.')
DEEP = ('Deep-space antenna - tracks spacecraft beyond Earth orbit, where the '
        'signal arrives a billion times weaker than from low orbit and the round '
        'trip is measured in minutes or hours.')
NEAR = ('Near-Earth tracking station - passes with satellites in low orbit, a few '
        'minutes at a time as they go over.')
POLAR = ('Polar teleport - a high-latitude site sees a sun-synchronous satellite on '
         'almost every one of its orbits, which no mid-latitude station can.')
DOWN = ('Data reception station - the imagery downlink. It does not fly the '
        'satellite; it catches the payload data, which is the part that is worth '
        'gigabits a pass rather than kilobits.')
GEO = ('Master control for a geostationary fleet - a satellite parked over one '
       'longitude is in view permanently, so one station can hold its station-'
       'keeping, attitude and payload configuration for its whole working life.')
COMM = ('Commercial TT&C station - sells passes by the minute to operators who do '
        'not own a network, which is most of them.')
LAUNCH = ('Launch-range tracking - catches the vehicle in the minutes after '
          'lift-off, when it is still climbing and not yet anyone\u2019s to command.')


def g(n, lat, lon, cty, op, fn, nb, el=None, est=None, co=None, ant=None, bd=None):
    d = {'n': n, 't': 'ground', 'lat': lat, 'lon': lon, 'cty': cty, 'el': el,
         'ar': None, 'la': None, 'est': est, 'op': op, 'nb': nb, 'fn': fn}
    if co:
        d['co'] = co
    if ant:
        d['ant'] = ant
    if bd:
        d['bd'] = bd
    return d


NEW = [

    # ==========================================================================
    # CHINA - state TT&C, under the Xi'an Satellite Control Center
    # ==========================================================================
    g('Sanya TT&C Station', 18.262, 109.512, 'China', 'PLA Aerospace Force / XSCC', TTC,
      'Hainan station brought into use in 2008, at the southern end of the network. '
      'It covers the first minutes of a Wenchang launch and the low-latitude passes '
      'the northern stations never see.', 20, '2008',
      'A Chinese Academy of Sciences remote-sensing receiving station and commercial '
      'Emposat antennas are elsewhere on the island.', '12 m class', 'S, X'),

    g('Lingshui TT&C Station', 18.506, 110.034, 'China', 'PLA Aerospace Force / XSCC', TTC,
      'The other Hainan station, in service since April 2008; a 40 m radome went up '
      'in 2012. Open sources associate it with the Shijian series, several of which '
      'are the satellites that manoeuvre near other objects.', 30, '2008',
      None, '40 m under radome', 'S, X'),

    g('Xiamen TT&C Station', 24.479, 118.090, 'China', 'PLA Aerospace Force / XSCC', TTC,
      'One of the six stations that made up the original 1980s network, with '
      'Changchun, Lingshui, Kashgar, Nanning and Weinan. The coastal siting covers '
      'the Taiwan Strait approaches and the southern launch corridor.', 30, '1970s'),

    g('Nanning TT&C Station', 22.817, 108.366, 'China', 'PLA Aerospace Force / XSCC', TTC,
      'Guangxi station, also one of the original six. It sits under the ground track '
      'of launches heading south-east out of Xichang.', 80, '1970s'),

    g('Changchun TT&C Station', 43.790, 125.443, 'China', 'PLA Aerospace Force / XSCC', TTC,
      'A 1968 station in Jilin, built around monopulse tracking radar. Some analysts '
      'place it with Jiamusi inside the deep-space network rather than the near-Earth '
      'one; the open sources hedge, and so does this note.', 220, '1968',
      'The Changchun Observatory\u2019s satellite laser-ranging station is nearby.'),

    g('Zhanyi TT&C Station', 25.601, 103.823, 'China', 'PLA Aerospace Force / XSCC', TTC,
      'Yunnan station at Qujing, inland and high - which is what a station wants for '
      'the Ka-band links that rain degrades at sea level.', 1900, None),

    g('Western Fujian (Minxi) TT&C Station', 25.084, 117.030, 'China',
      'PLA Aerospace Force / XSCC', TTC,
      'Known by its region rather than a town, in the hills near Longyan. The '
      'Chinese network names several stations this way, which makes them harder to '
      'place than the launch sites.', 350, None),

    g('Menghai TT&C Station', 21.962, 100.452, 'China', 'PLA Aerospace Force / XSCC', TTC,
      'The far south-west corner of the network, close to the Myanmar and Laos '
      'borders - the lowest-latitude mainland station China has.', 1200, None),

    g('Western Hunan TT&C Station', 28.314, 109.739, 'China',
      'PLA Aerospace Force / XSCC', TTC,
      'Another region-named station, in the mountains of western Hunan. Central '
      'siting fills the gap between the coastal stations and Weinan.', 500, None),

    # ---- China, overseas -----------------------------------------------------
    g('Swakopmund Tracking Station', -22.602, 14.634, 'Namibia',
      'CLTC (China) \u00b7 handed to Namibia 2026', TTC,
      'China\u2019s first overseas TT&C station, built in 2001, and for two decades '
      'the southern-hemisphere leg of crewed-mission coverage - a Shenzhou re-entry '
      'needs tracking from under the ground track, which from China is the South '
      'Atlantic. Satellite imagery reported a new antenna in January 2026, and in '
      'February 2026 China handed a receiving station near Windhoek to Namibia, the '
      'ambassador saying Namibia would own and operate it. Its dual-use character '
      'has been argued over for years; what is agreed is where it is and what it '
      'tracks.', 30, '2001',
      'The BeiDou tracking station marker nearby is the same facility in its '
      'navigation role; open sources give two slightly different positions for '
      'it, and this is the better-attested one.'),

    g('Karachi TT&C Station', 24.947, 67.133, 'Pakistan',
      'SUPARCO, with Chinese participation', TTC,
      'Listed by Chinese sources among the stations supporting crewed missions, '
      'alongside Swakopmund and the domestic network. Sources disagree on who '
      'operates it day to day - Pakistan\u2019s SUPARCO or a Chinese detachment - so '
      'the operator here is written as the arrangement, not as a fact.', 20, '1990s'),

    g('Espacio Lejano Station (Neuqu\u00e9n)', -38.192, -70.149, 'Argentina',
      'CLTC (China), under agreement with CONAE', DEEP,
      'China\u2019s only deep-space antenna outside its own territory, agreed in 2014 '
      'and inaugurated in October 2017 at a reported $50 million. Deep space needs '
      'three stations about 120\u00b0 apart so something is always in view; Jiamusi '
      'and Kashgar are the other two, and the Americas leg had to be abroad. '
      'Argentine critics have questioned how much sovereignty the country exercises '
      'over a site run by a PLA-linked unit.', 1200, '2017',
      'A BeiDou tracking station - the same site in its navigation role.',
      '35 m', 'S, X'),

    g('Amachuma Ground Station', -16.573, -68.202, 'Bolivia',
      'Bolivian Space Agency (ABE)', GEO,
      'Built by China alongside the T\u00fcpac Katari communications satellite it '
      'controls - the pattern China has repeated across the global south, where the '
      'satellite comes with the ground segment and the training to run it. The '
      'second site is at La Guardia, near Santa Cruz.', 4000, '2013'),

    # ---- China, remote sensing reception (CAS) --------------------------------
    g('Miyun Remote Sensing Station', 40.449, 116.862, 'China',
      'Aerospace Information Research Institute, CAS', DOWN,
      'The oldest of the Chinese Academy of Sciences receiving stations, north-east '
      'of Beijing, and the one that also carries the 50 m dish used for lunar '
      'missions. Miyun, Kashi and Sanya feed the Beijing headquarters over '
      'high-speed links; between them they claim reception over all of Chinese '
      'territory and most of Asia.', 150, '1986',
      None, '50 m, plus reception antennas'),

    g('China RS Satellite North Polar Station (Kiruna)', 67.877, 21.062, 'Sweden',
      'Aerospace Information Research Institute, CAS', POLAR,
      'China\u2019s first wholly-owned overseas ground station, opened in 2016 - '
      'notable less for the antenna than for the precedent. At 68\u00b0 N it sees a '
      'polar-orbiting satellite on nearly every revolution, which no station inside '
      'China can; data reaches Beijing in minutes rather than on the next pass '
      'over home territory.', 390, '2016',
      'ESA\u2019s ESTRACK Kiruna and the Swedish Space Corporation\u2019s Esrange are '
      'the same stretch of Lapland.'),

    g('Zhongshan Station (Antarctica)', -69.373, 76.377, 'Antarctica',
      'Chinese Arctic and Antarctic Administration', POLAR,
      'The southern half of China\u2019s polar reception pair. Together with Kiruna '
      'it catches both ends of a sun-synchronous orbit, which is the arrangement '
      'every polar-downlink operator converges on.', 15, '1989'),

    # ---- China, commercial ----------------------------------------------------
    g('Qitaihe Ground Station', 45.771, 130.990, 'China', 'Emposat', COMM,
      'Six TT&C systems on one site in Heilongjiang, from a 1.8 m gateway terminal '
      'to a 12 m X/Ka dish - the spread is the point, since a commercial station '
      'sells to whoever turns up and cannot choose its customers\u2019 bands. The '
      'marker is the town: the site is published as a county name, not a surveyed '
      'position.', 220, None, None,
      '6 systems: 1.8-12 m', 'UHF/VHF, C, X, Ka, Q/V'),

    g('Jinghe Ground Station', 44.608, 82.894, 'China', 'Emposat', COMM,
      'Four systems in northern Xinjiang - 2.5 m, two 7.3 m and a 12 m. Xinjiang and '
      'Heilongjiang are where the commercial operators cluster: far enough west and '
      'north to extend the pass window beyond what an eastern station gets, and '
      'cheap enough to build on. The marker is the town, not a surveyed antenna '
      'position.', 320, None, None,
      '4 systems: 2.5-12 m', 'UHF/VHF, S, X, C, Ka'),

    g('Zhongwei Ground Station', 37.514, 105.189, 'China', 'Emposat', COMM,
      'Seven systems in Ningxia, the largest single commercial site in the published '
      'survey - 1.8 m up to 13 m, across five bands. It sits beside the desert data-'
      'centre cluster the province has been building, which is not a coincidence: a '
      'downlink is only useful where the bits can be stored and moved.', 1230, None,
      None, '7 systems: 1.8-13 m', 'S, C, X, UHF/VHF'),

    g('Lincang Ground Station', 23.884, 100.088, 'China', 'Emposat', COMM,
      'A 13 m dish with Ka and Q/V gateway terminals in southern Yunnan, near the '
      'Myanmar border - the southern end of the commercial network, covering passes '
      'that never reach the northern sites.', 1450, None, None,
      '13 m, plus gateway terminals', 'S, X, Ka, Q/V'),

    g('Hebi Ground Station', 35.748, 114.297, 'China', 'Emposat', COMM,
      'Two large dishes, 12 m and 13 m, in Henan - central siting, which trades the '
      'long polar passes of the northern stations for coverage of the mid-latitude '
      'ground tracks most Chinese commercial satellites actually fly.', 100, None,
      None, '12 m and 13 m', 'S, X'),

    # ==========================================================================
    # UNITED STATES
    # ==========================================================================
    g('McMurdo Ground Station (MG1)', -77.849, 166.669, 'Antarctica', 'NASA / NSF', POLAR,
      'The southern anchor of NASA\u2019s polar downlink. A satellite in a '
      'sun-synchronous orbit passes within sight of McMurdo on almost every '
      'revolution, so a day\u2019s imagery comes down in hours rather than waiting '
      'for a pass over the continental United States.', 60, '1994',
      'McMurdo Station, the largest base in Antarctica.', '10 m', 'S, X'),

    g('Kaena Point Space Force Station', 21.573, -158.264, 'United States',
      'US Space Force (AFSCN)', TTC,
      'The Hawaii node of the Air Force Satellite Control Network, on the north-west '
      'tip of Oahu. AFSCN is the other large American TT&C network beside NASA\u2019s '
      '- eight sites, shared by hundreds of military spacecraft on a scheduling '
      'system rather than dedicated antennas.', 300, '1959',
      None, 'Multiple 14-20 m', 'S, X'),

    g('Diego Garcia Station', -7.310, 72.411, 'British Indian Ocean Territory',
      'US Space Force (AFSCN)', TTC,
      'The Indian Ocean AFSCN node, and the one that fills the longest gap in the '
      'network\u2019s coverage. It also hosts a GPS monitor station and a ground-based '
      'electro-optical deep-space surveillance site, so three different space '
      'missions share one atoll.', 3, '1963',
      'A GPS monitor station and the GEODSS deep-space telescopes.'),

    g('New Boston Space Force Station', 42.947, -71.628, 'United States',
      'US Space Force (AFSCN)', TTC,
      'The north-eastern AFSCN node, in New Hampshire. Inland and high-latitude, it '
      'takes the ascending passes of polar satellites heading up the Atlantic '
      'seaboard.', 150, '1959'),

    g('Pituffik (Thule) Tracking Station', 76.531, -68.703, 'Greenland',
      'US Space Force (AFSCN)', POLAR,
      'The highest-latitude AFSCN site, at 76\u00b0 N - far enough north that a polar '
      'satellite is in view on every single orbit. The base around it also runs the '
      'ballistic-missile early-warning radar, which is a different mission that '
      'happens to need the same remoteness.', 80, '1961',
      'The Upgraded Early Warning Radar and a Space Surveillance Network sensor.'),

    g('Guam Remote Ground Terminal', 13.584, 144.856, 'Guam (US)',
      'US Space Force (AFSCN)', TTC,
      'The western Pacific AFSCN node. Guam\u2019s longitude is what makes it '
      'valuable - it is the only American territory under the ground tracks that '
      'cross the Pacific between Hawaii and the Asian mainland.', 180, '1989'),

    g('USGS EROS Center', 43.736, -96.627, 'United States',
      'US Geological Survey', DOWN,
      'Where the Landsat archive lives, and where its data comes down - more than '
      'fifty years of continuous imagery of the land surface, the longest such '
      'record there is. In 2008 the archive was opened at no charge, which did more '
      'for Earth observation than any single satellite: scenes distributed went from '
      'about 25,000 a year to millions.', 500, '1973',
      None, '10-11 m', 'X'),

    g('NOAA Fairbanks Command & Data Acquisition Station', 64.973, -147.517,
      'United States', 'NOAA NESDIS', POLAR,
      'The station that brings down the American polar weather satellites - NOAA\u2019s '
      'own and the JPSS series - and commands them. Weather data is worthless late, '
      'so a high-latitude station that catches every orbit is not a convenience here '
      'but the requirement.', 290, '1960s',
      'The Alaska Satellite Facility, on the university campus nearby.',
      'Multiple 13 m', 'S, X, L'),

    # ---- commercial polar / teleport operators --------------------------------
    g('SSC Esrange Satellite Station', 67.884, 21.104, 'Sweden',
      'Swedish Space Corporation', POLAR,
      'A sounding-rocket range that grew a satellite station - among the busiest in '
      'Europe, and the European anchor of SSC\u2019s global network. In 2020 SSC said '
      'it would not renew its Chinese contracts, which is a reminder that a ground '
      'station is a political object as much as a technical one.', 330, '1966',
      'The Esrange launch range and ESA\u2019s Kiruna station nearby.'),

    g('SSC North Pole, Alaska', 64.803, -147.502, 'United States',
      'Swedish Space Corporation', POLAR,
      'Despite the name, a station in the town of North Pole outside Fairbanks. '
      'Alaska carries three separate polar downlink operations within 30 km of each '
      'other - NASA\u2019s, NOAA\u2019s and the commercial teleports - for the same '
      'reason: latitude.', 150, '2002'),

    g('SSC Punta Arenas', -52.939, -70.851, 'Chile',
      'Swedish Space Corporation', POLAR,
      'The southern tip of South America, and the closest a commercial station gets '
      'to the Antarctic circle without being on the ice. It takes the descending '
      'passes that Svalbard takes on the way up.', 30, '2019'),

    g('SSC South Point, Hawaii', 19.014, -155.664, 'United States',
      'Swedish Space Corporation', NEAR,
      'The southernmost point of the United States, used for launch support and '
      'routine passes across the central Pacific.', 20, '2016'),

    g('KSAT Troms\u00f8', 69.663, 18.940, 'Norway', 'Kongsberg Satellite Services', POLAR,
      'KSAT\u2019s home station and network operations centre. The company runs more '
      'antennas at high latitude than anyone - Svalbard at 78\u00b0 N, Troll in '
      'Antarctica, and a couple of dozen sites between - and sells passes to '
      'operators who would otherwise each have to build their own polar site.',
      40, '1968'),

    # ==========================================================================
    # INDIA
    # ==========================================================================
    g('Master Control Facility, Hassan', 13.012, 76.100, 'India', 'ISRO', GEO,
      'Where India\u2019s geostationary fleet is actually flown - INSAT and GSAT, from '
      'the moment the launcher lets go through the orbit-raising burns to station-'
      'keeping for the next fifteen years. A GEO satellite hangs over one longitude, '
      'so one station can hold it for its whole life; that is why the MCF exists '
      'separately from ISTRAC, which chases low-orbit satellites across the sky.',
      950, '1982', None, '11 m, 14 m and smaller', 'C, S, Ku'),

    g('Master Control Facility, Bhopal', 23.287, 77.345, 'India', 'ISRO', GEO,
      'The second master control facility, opened in 2005 to give Hassan a backup '
      'and to take half the growing fleet. Two sites 1,000 km apart also means a '
      'monsoon over one does not take the whole GEO fleet off the air.', 520, '2005'),

    g('NRSC Earth Station, Shadnagar', 17.028, 78.188, 'India',
      'National Remote Sensing Centre, ISRO', DOWN,
      'India\u2019s imagery downlink - Cartosat, Resourcesat, RISAT and Oceansat come '
      'down here, and so do foreign satellites whose operators buy reception. The '
      'data goes straight into the processing chain next door, which is the point of '
      'co-locating them: a scene can be ordered, received, corrected and delivered '
      'without the bits leaving the campus.', 580, '1979',
      'The NRSC data processing and archival centre.',
      'Multiple 7.5-10 m', 'S, X'),

    g('ISTRAC Sriharikota (SHAR)', 13.719, 80.230, 'India', 'ISRO', LAUNCH,
      'The tracking station on the launch range itself. It holds the vehicle through '
      'the first minutes of flight, when nothing else can see it, and hands over to '
      'the downrange stations as it goes out over the Bay of Bengal.', 15, '1971',
      'The Satish Dhawan Space Centre launch complexes.'),

    g('Bharati Station (Antarctica)', -69.407, 76.189, 'Antarctica',
      'NCPOR / ISRO', POLAR,
      'India\u2019s Antarctic research base, which since 2013 has also carried a '
      'ground station for polar-orbiting satellites. It gives ISRO the southern end '
      'of a sun-synchronous orbit without renting it - and it is about 20 km from '
      'China\u2019s Zhongshan station, which is on the same stretch of the Larsemann '
      'Hills for the same reason.', 35, '2012'),

    # ==========================================================================
    # EUROPE
    # ==========================================================================
    g('ESA Villafranca (VIL)', 40.443, -3.952, 'Spain', 'ESA', NEAR,
      'The station beside ESAC, ESA\u2019s science operations centre outside Madrid. '
      'It has worked the science missions - IUE, XMM-Newton, Integral - from a site '
      'where the people analysing the data are on the same campus as the antenna '
      'receiving it.', 660, '1975',
      'The European Space Astronomy Centre (ESAC).'),

    g('Maspalomas Station', 27.764, -15.634, 'Spain (Canary Islands)',
      'INTA, for ESA and others', NEAR,
      'A Canary Islands station since 1960, originally for NASA\u2019s Mercury and '
      'Apollo networks and still working - launch tracking across the Atlantic, '
      'routine passes, and Earth-observation reception for several agencies. The '
      'longitude is what has kept it in use for sixty-five years.', 205, '1960'),

    g('Matera Space Geodesy Centre', 40.649, 16.704, 'Italy',
      'Italian Space Agency (ASI)', DOWN,
      'Earth-observation reception and, unusually, a geodetic observatory in the same '
      'place - VLBI, satellite laser ranging and GNSS. Those are what fix the '
      'reference frame that every orbit and every map coordinate is quoted against, '
      'so this is a station that measures the ground as much as the sky.', 540, '1983'),

    g('Fucino Space Centre', 41.978, 13.601, 'Italy', 'Telespazio', GEO,
      'The largest civil teleport in the world for non-military use - over 170 '
      'antennas on a drained lake bed in the Abruzzo mountains, ringed by peaks that '
      'shield it from terrestrial interference. It flies commercial geostationary '
      'fleets, hosts one of the two Galileo control centres, and has been doing some '
      'version of this since 1963.', 680, '1963',
      'A Galileo Control Centre and the COSMO-SkyMed mission centre.',
      '170+ antennas, to 32 m', 'C, Ku, Ka, S, X'),

    g('DLR Weilheim Ground Station', 47.881, 11.085, 'Germany',
      'German Aerospace Center (DLR)', TTC,
      'Germany\u2019s main TT&C site, in Bavaria, working with the control centre at '
      'Oberpfaffenhofen 40 km away. It has flown German national missions and taken '
      'ESA passes since the 1960s.', 600, '1968',
      None, '30 m, 15 m and smaller', 'S, X'),

    g('DLR Neustrelitz', 53.330, 13.071, 'Germany',
      'German Aerospace Center (DLR)', DOWN,
      'The German national Earth-observation receiving station, in Mecklenburg - '
      'TerraSAR-X and TanDEM-X radar data come down here, along with Sentinel and '
      'other European missions, and are processed on site.', 70, '1991'),

    g('DLR O\u2019Higgins Station (Antarctica)', -63.321, -57.900, 'Antarctica',
      'German Aerospace Center (DLR)', POLAR,
      'A 9 m dish on the Antarctic Peninsula, at a Chilean base. It downlinks radar '
      'imagery and doubles as a VLBI station - a southern-hemisphere point in the '
      'global geodetic network, which has very few.', 20, '1991',
      'Chile\u2019s Bernardo O\u2019Higgins base.', '9 m', 'S, X'),

    g('CNES Aussaguel Station', 43.433, 1.498, 'France', 'CNES', TTC,
      'The French national TT&C station outside Toulouse, working to the Toulouse '
      'Space Centre. It anchors the 2GM network CNES runs for its own satellites and '
      'for the ones it flies on behalf of others.', 200, '1968',
      'The CNES Toulouse Space Centre control rooms are 20 km away.'),

    # ==========================================================================
    # AFRICA
    # ==========================================================================
    g('SANSA Hartebeesthoek', -25.887, 27.707, 'South Africa',
      'South African National Space Agency', TTC,
      'Africa\u2019s most-used ground station, and one almost every agency has '
      'rented - NASA, ESA, JAXA and the commercial operators. Southern Africa is the '
      'only landmass under a wide stretch of the launch corridors out of Kourou and '
      'Cape Canaveral, which makes it the place to catch a satellite on its first '
      'few orbits before anything is certain about it.', 1550, '1961',
      'The Hartebeesthoek Radio Astronomy Observatory\u2019s 26 m dish, and GPS and '
      'GLONASS monitoring stations.', 'Multiple, to 12 m', 'S, X'),

    g('Malindi Ground Station (BSC)', -2.996, 40.194, 'Kenya',
      'Italian Space Agency (ASI) / Sapienza University', TTC,
      'The ground station half of the Luigi Broglio Space Centre, and the longer-'
      'lived half: the sea platforms stopped launching in 1988, the antennas did not. '
      'Three degrees south of the equator, it is where ESA and ASI pick up launchers '
      'and low-inclination satellites that higher-latitude stations cannot reach.',
      10, '1966', 'The San Marco launch platforms, now disused.'),

    # ==========================================================================
    # AUSTRALIA / OCEANIA
    # ==========================================================================
    g('Mingenew Space Precinct', -29.194, 115.441, 'Australia',
      'Multiple operators (ATLAS, Capricorn, others)', NEAR,
      'A wheat-belt town that leased paddocks to ground-station operators and became '
      'a small teleport cluster. Western Australia keeps attracting these: a long '
      'sight line to the Indian Ocean, almost no radio interference, and a longitude '
      'with very little else on it.', 280, '2017'),

    g('Pine Gap (Joint Defence Facility)', -23.799, 133.737, 'Australia',
      'Australia / United States, jointly', TTC,
      'A satellite ground station outside Alice Springs, run jointly by Australia and '
      'the United States and publicly acknowledged as such since the 1980s. Open '
      'sources describe it as controlling and downlinking from geostationary signals-'
      'intelligence satellites and contributing to missile early warning. It is here '
      'because it is a ground station; what it does with what it receives is outside '
      'what this atlas can say.', 600, '1970'),

    # ==========================================================================
    # AMERICAS (non-US)
    # ==========================================================================
    g('INPE Cuiab\u00e1 Ground Station', -15.555, -56.070, 'Brazil',
      'INPE (Brazilian National Institute for Space Research)', DOWN,
      'Brazil\u2019s imagery downlink, near the geographic centre of South America - '
      'one station from this position covers most of the continent, including the '
      'whole Amazon basin. It receives the China-Brazil CBERS satellites, Landsat and '
      'others, and feeds the deforestation monitoring that Brazilian policy is argued '
      'over with.', 240, '1974',
      None, 'Multiple to 11 m', 'S, X, L'),

    g('Prince Albert Satellite Station', 53.213, -105.934, 'Canada',
      'Canada Centre for Remote Sensing / NRCan', DOWN,
      'Saskatchewan reception station, operating since 1972 - one of the oldest '
      'continuously running Earth-observation downlinks anywhere. It takes '
      'RADARSAT and the American civil satellites across the Canadian north.',
      430, '1972', 'Paired with the Gatineau station in Quebec.'),

    # ==========================================================================
    # ASIA (non-China, non-India)
    # ==========================================================================
    g('KARI Satellite Operations Centre, Daejeon', 36.390, 127.355, 'South Korea',
      'Korea Aerospace Research Institute', TTC,
      'Where South Korea flies its KOMPSAT imaging satellites and the Danuri lunar '
      'orbiter. A national programme that reached the Moon in 2022 still runs from a '
      'single main site, which is a reminder of how small a ground segment can be if '
      'the fleet is small.', 70, '1989'),

    g('MBRSC Ground Station, Dubai', 25.130, 55.383, 'United Arab Emirates',
      'Mohammed Bin Rashid Space Centre', TTC,
      'Flies the KhalifaSat and MBZ-Sat imaging satellites and supported the Emirates '
      'Mars Mission - the first interplanetary mission run from an Arab ground '
      'station. Built in a decade from nothing, mostly by engineers trained abroad on '
      'the first satellites.', 10, '2006'),

    # ==========================================================================
    # EUROPE AND EAST ASIA - the national segments the layer had no marker for
    #
    # Found by asking which space-active countries carried no `ground` marker at
    # all.  The United Kingdom was the clearest: it had a launch site, an agency,
    # GNSS antennas and an observatory, and not one station - while running a
    # military communications fleet from two of its own and hosting Europe's only
    # commercial deep-space dish.  Luxembourg, Turkey, Finland, the Netherlands
    # and Taiwan had nothing on the map of any kind.
    # ==========================================================================
    g('RAF Oakhanger', 51.112, -0.869, 'United Kingdom',
      'Babcock / UK Space Command', TTC,
      'The anchor station for Britain\u2019s Skynet military communications satellites, '
      'and one of the oldest sites of its kind still working - it has been flying '
      'Skynet since the first generation went up in 1969. The site is now split into '
      'separate designations, one of them a terminal run on behalf of NATO. Airbus '
      'held the service contract from 2003; Babcock took it over in 2024.', 135, '1967',
      None, 'Several, including a NATO terminal', 'SHF, UHF'),

    g('MOD Colerne', 51.439, -2.283, 'United Kingdom',
      'Babcock / UK Space Command', TTC,
      'The second Skynet station, and the prime support site for the Skynet 5 '
      'spacecraft - 5A over the Indian Ocean, 5B and 5C over the Atlantic - with '
      'Oakhanger working as the remote. Two stations several hundred kilometres '
      'apart is the point: a fleet that carries a nation\u2019s military traffic cannot '
      'be reachable from only one place.', 180, None,
      'Azimghur Barracks, a British Army site, shares the former airfield.'),

    g('Goonhilly Earth Station', 50.048, -5.182, 'United Kingdom',
      'Goonhilly Earth Station Ltd', DEEP,
      'The Cornish site that took the first live transatlantic television by satellite '
      'in 1962. Its GHY-6 dish, a 32 m antenna built in 1985, was rebuilt with ESA '
      'oversight and GBP 8.4m of public money into what is billed as the world\u2019s first '
      'commercially run deep-space station, in service since 2021. It has tracked '
      'Artemis I, Mars Express and the HAKUTO-R lunar lander, and worked alongside '
      'ESA\u2019s Kourou antenna for Chandrayaan-3.', 110, '1962',
      None, 'GHY-6, 32 m, plus a commercial teleport', 'S, X'),

    g('SES Satellite Operations Centre, Betzdorf', 49.694, 6.330, 'Luxembourg',
      'SES', GEO,
      'Flies one of the largest commercial fleets in orbit from the grounds of a '
      'country house, which is how SES began in 1985 with a single Astra satellite '
      'and an argument that a small state could hold an orbital slot. The operations '
      'centre is built to control up to a hundred spacecraft, and unusually it runs '
      'two different kinds at once - the geostationary Astra fleet and the O3b '
      'satellites in medium orbit, which never stop moving across the sky.', 280, '1985',
      None, 'A large antenna field', 'C, Ku, Ka'),

    g('T\u00fcrksat G\u00f6lba\u015f\u0131 Station', 39.790, 32.800, 'Turkey', 'T\u00fcrksat A.\u015e.', GEO,
      'Turkey\u2019s satellite control centre, south of Ankara, flying the T\u00fcrksat '
      'communications fleet along with a broadcast teleport, a communications '
      'monitoring centre and a cryptography centre on the same ground. Capacity was '
      'the constraint for years - the site could work no more than three satellites '
      'at a time - and a backup able to take over control was built at Kahramankazan, '
      'far enough away to survive whatever closes the main site.', 980, '1994',
      None, None, 'C, Ku'),

    g('Sodankyl\u00e4 Satellite Station', 67.368, 26.633, 'Finland',
      'Finnish Meteorological Institute - Arctic Space Centre', POLAR,
      'Finland\u2019s national satellite data centre, 100 km north of the Arctic Circle, '
      'where a polar-orbiting satellite comes into view on almost every pass. Two '
      '7.3 m high-rate systems and a 3.7 m dish added in 2021 pull down weather and '
      'Earth-observation data, and the site hosts one of the Copernicus Sentinel '
      'collaborative ground stations. It also sells passes commercially, which is how '
      'a national met service ends up in the ground-segment business.', 180, None,
      None, '2 \u00d7 7.3 m, 1 \u00d7 3.7 m', 'S, X'),

    g('Burum Earth Station', 53.272, 6.228, 'Netherlands', 'Inmarsat / Viasat', GEO,
      'A land earth station in Friesland that has carried Inmarsat traffic for more '
      'than thirty years. Its work is distress and safety: the station is part of the '
      'chain behind the maritime and aeronautical safety services that around 160,000 '
      'ships and 13,000 aircraft depend on, which is a different kind of ground '
      'station from one that flies a spacecraft - here the satellite is the telephone '
      'exchange and the station is the switchboard.', 2, None,
      None, 'A large antenna field', 'L, C'),

    g('TASA Satellite Operations Control Centre, Hsinchu', 24.785, 121.003, 'Taiwan',
      'Taiwan Space Agency (TASA)', GEO,
      'Taiwan\u2019s satellite operations centre, at the agency\u2019s headquarters in the '
      'Hsinchu science park. It has flown the FORMOSAT series since the 1990s, and '
      'runs the FORMOSAT-7 constellation on XPSOC, a multi-satellite control system '
      'written in Taiwan rather than bought in - a deliberate choice for a space '
      'programme that cannot take continuity of foreign supply for granted. The '
      'agency was the National Space Organization (NSPO) until it was renamed '
      'in 2023.', 30, '1991',
      'The Taiwan Space Agency\u2019s headquarters.'),

    g('Chungli Ground Station', 24.968, 121.195, 'Taiwan',
      'Taiwan Space Agency (TASA)', TTC,
      'The domestic antenna that talks to Taiwan\u2019s satellites, worked alongside '
      'overseas passes bought from the polar networks - FORMOSAT-5 was first heard '
      'from Svalbard and then acquired here. A single home station is a real limit on '
      'how often a low-orbiting satellite can be reached, which is why even a '
      'self-reliant programme rents time at high latitudes.', 150, None),
]

# Antenna sites that were filed under `facility`. Everything in the atlas with
# `t == 'facility'` moves to `ground` EXCEPT these six - the research centres and
# the control rooms, which reach a satellite through a station rather than being
# one.
KEEP_FACILITY = {
    'Jet Propulsion Laboratory',
    'Marshall Space Flight Center',
    'Goddard Space Flight Center',
    'ESA ESOC (Mission Control)',
    "Xi'an Satellite Control Center",
    'Beijing Aerospace Control Center',
}


def main():
    sites = json.load(io.open(P, encoding='utf-8'))
    before = len(sites)

    moved = []
    for s in sites:
        if s.get('t') == 'facility' and s['n'] not in KEEP_FACILITY:
            s['t'] = 'ground'
            moved.append(s['n'])

    mine = dict((s['n'], s) for s in NEW)
    added, refreshed = [], []
    for i, s in enumerate(sites):
        if s['n'] in mine:
            # Keep the position this file already settled on (it may have been
            # nudged off a neighbour), take every other field from the table.
            lat = s['lat']
            sites[i] = dict(mine[s['n']])
            sites[i]['lat'] = lat
            refreshed.append(s['n'])
    added = [s for s in NEW if s['n'] not in set(x['n'] for x in sites)]
    sites.extend(added)

    # The 40 markers reclassified out of `facility` arrived with a one-line
    # note each, which is far thinner than the layer's new half. Fill them in
    # from the notes module. A key that matches nothing is reported rather
    # than passing silently, since a renamed marker would otherwise just stop
    # being enriched without saying so.
    by_name = dict((x['n'], x) for x in sites)
    enriched, unmatched = 0, []
    for name, fields in ENRICH.items():
        t = by_name.get(name)
        if t is None:
            unmatched.append(name)
            continue
        t.update(fields)
        enriched += 1

    # Nudge a NEW marker that lands on top of an existing one so both can be
    # hovered - the same 2 km convention the GNSS layer uses for shared sites.
    # Only the additions move: shifting the markers already in the file would
    # walk them a little further every time this script is re-run.
    seen = {}
    for s in sites:
        if s in added:
            continue
        seen.setdefault((round(s['lat'], 2), round(s['lon'], 2)), 0)
    nudged = 0
    for s in added:
        key = (round(s['lat'], 2), round(s['lon'], 2))
        while key in seen:
            s['lat'] = round(s['lat'] + 0.02, 4)
            key = (round(s['lat'], 2), round(s['lon'], 2))
            nudged += 1
        seen[key] = 0

    io.open(P, 'w', encoding='utf-8', newline='\n').write(
        json.dumps(sites, ensure_ascii=False, indent=1))

    kinds = {}
    for s in sites:
        kinds[s['t']] = kinds.get(s['t'], 0) + 1
    print('reclassified facility -> ground : %d' % len(moved))
    print('new ground stations added       : %d' % len(added))
    if refreshed:
        print('existing entries refreshed      : %d' % len(refreshed))
    print('fuller notes applied            : %d' % enriched)
    if unmatched:
        print('!! ENRICH keys matching nothing : %s' % ', '.join(unmatched))
    print('nudged off a shared position    : %d' % nudged)
    print('markers %d -> %d' % (before, len(sites)))
    for k in sorted(kinds, key=lambda x: -kinds[x]):
        print('  %-12s %d' % (k, kinds[k]))


if __name__ == '__main__':
    main()

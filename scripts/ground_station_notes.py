# -*- coding: utf-8 -*-
"""Fuller notes for the ground stations the atlas already carried.

`gen_ground_stations.py` writes the 55 stations that were added. These are the
40 that were reclassified out of `facility` and arrived with a one-line note
each - "ESA's Arctic station at Salmijarvi", "Coastal station covering the
eastern approaches" - which is thinner than the layer's new half and leaves the
hover card saying almost nothing.

Keyed by the exact marker name in `data/launch-map.json`. A key that does not
match silently does nothing, so check it against the file. Each value may set
`nb` (the note), `ant` (antennas) and `bd` (frequency bands); anything omitted
is left as it was.

Antenna figures are the published dish diameters. Where a complex has several,
the largest is named first, because that is the one that decides what the site
can hear.
"""

ENRICH = {

    # ---- NASA Deep Space Network ----------------------------------------
    'Goldstone Deep Space Complex': {
        'nb': 'The DSN\u2019s American leg, in the Mojave. DSS-14 - the 70 m "Mars '
              'antenna" - is one of three dishes that size on Earth, and between '
              'them Goldstone, Madrid and Canberra are the only way anything '
              'beyond Mars is heard at all. Voyager 1, 25 billion km out and '
              'transmitting at about 20 watts, arrives here as a signal around a '
              'billionth of a billionth of a watt.',
        'ant': '70 m (DSS-14), three 34 m beam-waveguide',
        'bd': 'S, X, Ka',
    },
    'Canberra Deep Space Complex': {
        'nb': 'The southern leg at Tidbinbilla, and the one the other two cannot '
              'cover for: spacecraft well below the ecliptic are visible from here '
              'and nowhere else in the network, which is why Voyager 2 depends on '
              'it alone. DSS-43 is the largest steerable dish in the southern '
              'hemisphere, and it carried the Apollo 11 moonwalk television to the '
              'world.',
        'ant': '70 m (DSS-43), three 34 m beam-waveguide',
        'bd': 'S, X, Ka',
    },
    'Madrid Deep Space Complex': {
        'nb': 'The European leg, at Robledo de Chavela outside Madrid. The three '
              'complexes sit roughly 120\u00b0 apart in longitude so that a '
              'spacecraft is always above the horizon at one of them - the Earth '
              'turning under a mission is the problem the whole network is shaped '
              'to solve. ESA\u2019s own deep-space dish at Cebreros is 20 km away.',
        'ant': '70 m (DSS-63), three 34 m beam-waveguide',
        'bd': 'S, X, Ka',
    },

    # ---- ESA ESTRACK ------------------------------------------------------
    'ESTRACK - New Norcia (DSA 1)': {
        'nb': 'ESA\u2019s first deep-space dish, built for Rosetta and opened in '
              '2002 beside a Benedictine monastery in Western Australia. It '
              'tracked Rosetta for the ten years it took to reach a comet, '
              'including the two and a half years the spacecraft spent in '
              'hibernation with nothing to hear.',
        'ant': '35 m, plus a 4.5 m',
        'bd': 'S, X, Ka',
    },
    'ESTRACK - Cebreros (DSA 2)': {
        'nb': 'The European leg of ESA\u2019s ring, built for Venus Express and now '
              'working the planetary missions and BepiColombo. NASA\u2019s Madrid '
              'complex is 20 km away - the two agencies cross-support each other, '
              'so a mission in trouble can be picked up by whichever network has '
              'it in view.',
        'ant': '35 m',
        'bd': 'S, X, Ka',
    },
    'ESTRACK - Malargue (DSA 3)': {
        'nb': 'The Americas leg in Mendoza province, completing ESA\u2019s '
              '120\u00b0 spacing in 2012 and giving Europe deep-space coverage '
              'independent of NASA for the first time. The Andes shield it from '
              'the radio noise of the populated side of the continent.',
        'ant': '35 m',
        'bd': 'S, X, Ka',
    },
    'ESTRACK - Kourou': {
        'nb': 'Catches launchers in the minutes after lift-off from the pads next '
              'door - the window when a vehicle is already flying and not yet '
              'anyone\u2019s to command. It also works routine passes for ESA '
              'missions across the Atlantic.',
        'ant': '15 m',
        'bd': 'S, X',
    },
    'ESTRACK - Redu': {
        'nb': 'ESA\u2019s satellite checkout station in the Ardennes, and where '
              'Galileo satellites are tested in orbit before they are declared fit '
              'to navigate with. A valley site, chosen for the shielding the '
              'surrounding hills give against terrestrial interference.',
        'ant': '15 m, plus smaller',
        'bd': 'S, Ku, Ka',
    },
    'ESTRACK - Santa Maria': {
        'nb': 'An Azores station roughly under the Ariane ground track, used for '
              'launch tracking across the Atlantic and as a Galileo sensor '
              'station. Mid-ocean longitudes are scarce, which is what makes a '
              'small island station worth building.',
        'ant': '5.5 m',
        'bd': 'S',
    },
    'ESTRACK - Kiruna': {
        'nb': 'ESA\u2019s Arctic station at Salmij\u00e4rvi, inside the Arctic '
              'Circle. At 68\u00b0 N it sees a polar-orbiting satellite on nearly '
              'every revolution; this stretch of Lapland now carries ESA\u2019s '
              'station, the Swedish Space Corporation\u2019s Esrange, a Galileo '
              'sensor station and China\u2019s first wholly-owned overseas station, '
              'all for the same reason.',
        'ant': '15 m, plus 13 m',
        'bd': 'S, X',
    },
    'ESTRACK - Perth': {
        'nb': 'Western Australian station for launch and early-orbit work - the '
              'hours after separation when a satellite has not yet proved it can '
              'point itself or open its arrays, and someone has to be listening '
              'wherever it happens to be.',
        'ant': '15 m, plus 4.5 m',
        'bd': 'S, X',
    },

    # ---- Russia -----------------------------------------------------------
    'Bear Lakes (Medvezhi Ozera)': {
        'nb': 'A 64 m dish outside Moscow, built in 1979 and shared between '
              'spacecraft tracking and radio astronomy. It was part of the network '
              'that flew the Venera landings to Venus, and it still works '
              'planetary missions and VLBI.',
        'ant': '64 m (TNA-1500)',
        'bd': 'S, X',
    },
    'Ussuriysk Deep Space Station': {
        'nb': 'The far-eastern 70 m antenna near Vladivostok, built for the '
              'planetary programme. Russia\u2019s deep-space dishes are few and '
              'far apart, so this one carries the longitudes European stations '
              'cannot reach.',
        'ant': '70 m (RT-70 class)',
        'bd': 'S, X',
    },
    'Kalyazin Radio Astronomy Observatory': {
        'nb': 'A 64 m dish on the Volga, shared between astronomy and spacecraft '
              'tracking - a dual use that is common in Russia and in China, where '
              'the radio telescopes and the tracking network overlap more than '
              'they do in the American or European systems.',
        'ant': '64 m (TNA-1500)',
        'bd': 'S, X',
    },

    # ---- China ------------------------------------------------------------
    'Jiamusi Deep Space Station': {
        'nb': 'China\u2019s 66 m dish in Heilongjiang, in service since 2012 and '
              'the largest in its deep-space network. With Kashgar and Espacio '
              'Lejano in Argentina it makes the three-station ring every '
              'deep-space programme needs, and it has worked the Chang\u2019e '
              'lunar missions and Tianwen-1 at Mars.',
        'ant': '66 m',
        'bd': 'S, X',
    },
    'Kashi Deep Space Station': {
        'nb': 'The western leg in Xinjiang. It opened in 2007 with an 18 m dish, '
              'gained a 35 m in 2012, and in late 2020 became an array of four '
              '35 m antennas working together - about the collecting area of a '
              'single 66 m dish, assembled from parts that are far easier to '
              'build. Commercial operators have since clustered their own '
              'antennas around Kashgar for the same longitude.',
        'ant': 'Four 35 m in an array, plus 18 m',
        'bd': 'S, X',
    },
    'Weinan Tracking Station': {
        'nb': 'One of the domestic stations ringing the Chinese launch corridors, '
              'in Shaanxi. It is also where the whole system started: the Satellite '
              'Survey Department was founded here in 1967 and tracked Dong Fang '
              'Hong 1 in 1970, moving to Xi\u2019an in 1987 and leaving the '
              'station behind.',
        'ant': '18 m class',
        'bd': 'S',
    },
    'Qingdao Tracking Station': {
        'nb': 'Coastal station in Shandong covering the eastern approaches, and '
              'one of the stations that handles crewed Shenzhou flights. The '
              'Chinese network is built along the launch corridors rather than '
              'spread evenly, so the coastal sites carry the ascent and the '
              'inland ones carry the rest.',
        'ant': '18 m class',
        'bd': 'S',
    },

    # ---- India ------------------------------------------------------------
    'ISTRAC (ISRO Telemetry & Tracking)': {
        'nb': 'The Bengaluru hub of ISRO\u2019s tracking network, and the room the '
              'low-orbit fleet is actually flown from. ISTRAC runs the stations at '
              'Lucknow, Port Blair, Thiruvananthapuram, Sriharikota and the '
              'overseas sites in Mauritius, Brunei, Biak and Antarctica - a '
              'network assembled a station at a time as the programme needed each '
              'piece of sky.',
    },
    'Indian Deep Space Network (Byalalu)': {
        'nb': 'The 32 m and 18 m dishes outside Bengaluru, built for Chandrayaan-1 '
              'and used since for Mangalyaan, Chandrayaan-2 and -3, and Aditya-L1. '
              'Before 2008 India had no deep-space capability at all and rented '
              'passes; the 32 m was built in about two years because the lunar '
              'mission could not fly without it.',
        'ant': '32 m and 18 m',
        'bd': 'S, X',
    },
    'ISTRAC - Lucknow': {
        'nb': 'Northern tracking station for launch and routine passes. It takes a '
              'PSLV a few minutes after the Sriharikota stations lose it, as the '
              'vehicle climbs away up the subcontinent.',
    },
    'ISTRAC - Port Blair': {
        'nb': 'Andaman station, watching launches head out over the Bay of Bengal. '
              'A PSLV flying south-east from Sriharikota is over open water within '
              'minutes, and the islands are the only land under that track.',
    },
    'ISTRAC - Thiruvananthapuram': {
        'nb': 'Southern station beside the sounding-rocket range at Thumba, where '
              'the Indian programme began in 1963 with rocket parts carried to the '
              'pad on a bicycle. The range still flies; the tracking station is the '
              'modern layer on the same site.',
    },
    'ISTRAC - Brunei': {
        'nb': 'Overseas station covering the eastern launch corridor - the stretch '
              'of a geostationary transfer orbit that crosses South-East Asia, '
              'where India has no territory of its own to put an antenna on.',
    },
    'ISTRAC - Biak': {
        'nb': 'Equatorial Pacific station in Indonesia, used for early-orbit '
              'tracking. Sitting almost on the equator, it sees the low-inclination '
              'transfer orbits that matter most in the hours after a GSLV launch.',
    },
    'ISTRAC - Mauritius': {
        'nb': 'Indian Ocean station, and the one that matters most for PSLV ascent '
              'coverage: a polar launch from Sriharikota heads south over the '
              'ocean, and Mauritius is the only ground India can use under that '
              'part of the track.',
    },

    # ---- Japan ------------------------------------------------------------
    'Usuda Deep Space Center': {
        'nb': 'The 64 m dish in the Nagano mountains that brought Hayabusa\u2019s '
              'telemetry home - a mission that limped back from asteroid Itokawa '
              'with most of its systems failed, and was tracked through it from '
              'here. Opened in 1984 for the Halley\u2019s Comet probes.',
        'ant': '64 m',
        'bd': 'S, X',
    },
    'Misasa Deep Space Station': {
        'nb': 'The 54 m dish built beside Usuda to replace its ageing antenna, in '
              'service from 2021 and adding Ka-band, which Usuda never had. A '
              'wider band means more data per pass, which is what a mission at '
              'Mars distance is always short of.',
        'ant': '54 m',
        'bd': 'S, X, Ka',
    },
    'Katsuura Tracking Station': {
        'nb': 'Pacific-coast station in Chiba for launch and early orbit, and the '
              'first to acquire a vehicle climbing away from Tanegashima.',
    },
    'Masuda Tracking Station': {
        'nb': 'On Tanegashima itself, watching launches leave the pad a few '
              'kilometres away - the closest antenna to a Japanese launch, and the '
              'one that holds the vehicle before anything else can see it.',
    },
    'Okinawa Tracking Station': {
        'nb': 'The southern station, extending Japanese launch coverage down the '
              'Ryukyu chain. It shares the site with a QZSS tracking station, since '
              'the navigation system needs the same southern longitudes.',
    },

    # ---- United States, near-Earth ---------------------------------------
    'White Sands Complex': {
        'nb': 'How the ISS and Hubble talk to the ground almost continuously. The '
              'Tracking and Data Relay satellites in geostationary orbit relay '
              'their traffic, and White Sands is where it lands - which is why a '
              'spacewalk can be watched live instead of in the ten-minute bursts a '
              'ground station network would allow.',
        'ant': 'Multiple 19 m',
        'bd': 'S, Ku, Ka',
    },
    'Wallops Ground Station': {
        'nb': 'A Near Earth Network station beside the Virginia launch range, '
              'taking both the launches that leave from here and routine passes '
              'from science satellites. NOAA\u2019s own command and data '
              'acquisition station shares the site.',
        'ant': 'Multiple to 11 m',
        'bd': 'S, X',
    },
    'Alaska Satellite Facility': {
        'nb': 'The Fairbanks antennas that take most of America\u2019s '
              'polar-orbiting science downlinks, on the University of Alaska '
              'campus. It is also the archive for synthetic-aperture radar data, '
              'so the imagery is both received and distributed from here. NOAA and '
              'two commercial teleports are within 30 km, all for the latitude.',
        'ant': 'Multiple 11 m',
        'bd': 'S, X',
    },

    # ---- commercial teleports --------------------------------------------
    'KSAT Svalbard (SvalSat)': {
        'nb': 'The busiest polar teleport in the world, on a plateau above '
              'Longyearbyen at 78\u00b0 N - far enough north that a sun-synchronous '
              'satellite can be met on every single orbit, which no other '
              'commercial site manages. More than a hundred antennas now, and a '
              'fibre link to the mainland laid specifically to carry what they '
              'receive.',
        'ant': '100+ antennas, to 13 m',
        'bd': 'S, X, Ka',
    },
    'KSAT Troll (TrollSat)': {
        'nb': 'The southern half of the polar pair, at Norway\u2019s Antarctic '
              'base. Between Troll and Svalbard, KSAT can meet a polar satellite at '
              'both ends of every orbit - roughly a pass every 45 minutes, against '
              'the four or five a day a mid-latitude station would give.',
        'ant': '7.3 m and smaller',
        'bd': 'S, X',
    },
    'SSC Santiago Station': {
        'nb': 'A South American teleport used by many operators, on the Santiago '
              'university campus. It has worked launches and routine passes since '
              'the 1960s, when it was part of NASA\u2019s network, and is now sold '
              'commercially.',
    },
    'SSC Dongara (Western Australia)': {
        'nb': 'An Australian teleport serving launch and routine passes, in the '
              'quiet radio environment of the mid-west coast. In 2020 the Swedish '
              'Space Corporation said it would not renew its Chinese contracts '
              'here or elsewhere - a reminder that a ground station is a political '
              'object as much as a technical one.',
    },
    'SSC Inuvik': {
        'nb': 'An Arctic Canadian station for polar-orbiting missions, above the '
              'tree line in the Northwest Territories. Canada, Alaska, Svalbard and '
              'northern Scandinavia are the only places on Earth where a commercial '
              'operator can buy this latitude.',
    },
    'Awarua Ground Station': {
        'nb': 'A teleport at the southern tip of New Zealand - far enough south to '
              'catch descending passes early, and close enough to Rocket Lab\u2019s '
              'Mahia pads to take a vehicle on its first orbit. Built on a wartime '
              'radio site.',
    },
}

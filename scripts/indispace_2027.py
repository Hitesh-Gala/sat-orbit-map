# -*- coding: utf-8 -*-
"""The December 2026 pass over the Indi-Space roster.

Three jobs, and they are deliberately separate kinds of claim:

  NEW    - companies the page did not carry.  The roster was 105, built from
           the *People Behind India's Private Space Industry* volume and the
           IIC-10 DataWall deck.  Neither reaches the companies that were
           founded or became visible after those were compiled, and neither
           covers the launch-adjacent tier at all.

  DEV26  - what actually happened to a company in 2026.  A record, with links.

  PRED27 - what 2027 is likely to hold.  INFERENCE, and the page says so in
           the section itself rather than leaving a reader to work it out.
           Every entry carries `basis`: the stated plan, contract or pattern
           it is reasoning from.  A forecast with no stated ground is the one
           thing that must not appear here.

Sourcing.  The starting point was a go-to-market spreadsheet compiled by a
space-policy analyst at Invariant AI and shared with the site owner.  It is a
private commercial document and is treated here as a LEAD, never as a citation:
nothing from it reaches the page unless it is independently confirmed in public
reporting, and the link that reaches the page is the public one.  Its private
contents - named decision makers, outreach status, pitch notes, who knows whom
- are not reproduced anywhere on the site and must not be.  Two of its central
claims were checked first and both held: Vikram-1 reached orbit on 18-Jul-2026
and PSLV-C62 failed on 12-Jan-2026, taking the startup payloads with it.

Convention.  Dates are DD-MMM-YYYY, like the rest of the site.  Where sources
disagree the figure is attributed to the outlet rather than asserted, and where
a company's own claim is the only source it is said to be the company's own.
"""

CAT = {'eo': 'eo', 'launch': 'launch', 'sat': 'sat', 'rf': 'rf',
       'heavy': 'heavy', 'ssa': 'ssa'}


def S(n, url, text):
    return {'n': str(n), 'url': url, 'text': text}


def C(name, sector, cat, hook, snapshot, achievements, story, sources,
      website=None, note=None, quote=None, bios=None):
    """One company card, in the shape the page already renders."""
    return {
        'name': name, 'sector': sector, 'cat': cat, 'hook': hook,
        'snapshot': snapshot, 'achievements': achievements,
        'bios': bios or [], 'story': story, 'sources': sources,
        'quote': quote or {}, 'website': website or '',
        'researchNote': note or (
            'Added in the December 2026 pass. Funding figures vary between '
            'databases and dates should be carried with any figure quoted.'),
    }


NEW = [

# ---------------------------------------------------------------- launch tier
C('EtherealX', 'Fully reusable medium-lift launch vehicles and rocket propulsion',
  'launch',
  'The only Indian company aiming straight at a reusable medium-lift rocket rather than working up from a small one.',
  {'Founded': '2022', 'Headquarters': 'Bengaluru, Karnataka',
   'Founders': 'Manu J. Nair, Vamsi Krishna Chitturi and Prashanth Sharma',
   'Current Leaders': 'Manu J. Nair, Co-founder and CEO',
   'Funding': 'Series A of about USD 20.5M announced Jan-2026, co-led by TDK Ventures and BIG Capital, with Accel, Prosus, YourNest, BlueHill Capital, Campus Fund and Riceberg Ventures. Reported total about USD 25.5M.',
   'Vehicle': 'Razor Crest Mk-1',
   'Engines': 'Stallion, a 1.2 MN gas-generator booster engine; Pegasus, an 80 kN upper-stage engine'},
  ['Raised one of the largest Series A rounds in Indian launch, at a reported valuation near USD 80M.',
   'Published a design for up to 24.8 t to low orbit expendable and about 8 t fully reusable, which would be far beyond anything else Indian industry has attempted.',
   'Building a 150-acre manufacturing campus in Andhra Pradesh, with a test site in Tamil Nadu.',
   'States a target cost of USD 500 to USD 1,000 per kilogram.'],
  ['Indian private launch has mostly been built from the bottom: a sounding rocket, then a small satellite launcher, then something bigger. EtherealX skipped that ladder. Its first vehicle is a medium-lift rocket designed from the outset to come back, which is a harder problem than reaching orbit and a much harder one to finance before anything has flown.',
   'That is the company\u2019s risk in one sentence. Nothing has flown. The Series A bought it the campus and the engine programme, and the demonstration flight has moved to 2027. Until a Stallion runs on a test stand in public, the performance figures are a design, not a capability - which is true of every rocket before its first flight, and is why the funding round rather than the vehicle is what can be reported as fact today.'],
  [S(1, 'https://entrackr.com/snippets/spacetech-startup-ethereal-exploration-guild-raises-205-mn-in-series-a-round-11003897', 'Entrackr - the USD 20.5M Series A'),
   S(2, 'https://www.bwdisrupt.com/article/etherealx-raises-20-5-mn-in-series-a-to-build-fully-reusable-medium-lift-rocket-589685', 'BW Disrupt - vehicle class and investors'),
   S(3, 'https://tdk-ventures.com/portfolio/mobility/etherealx/', 'TDK Ventures - investor portfolio page')],
  'https://etherealx.space/',
  'Valuation and total-funding figures differ between outlets (about USD 80M valuation, USD 25.5M total). Performance figures are the company\u2019s published design, not demonstrated.'),

C('Omspace Rocket and Exploration', 'Small satellite launch vehicles and sounding rockets',
  'launch',
  'Flew a sounding rocket under an IN-SPACe authorisation in March 2026, which is further than most of the small-launcher field has got.',
  {'Founded': '2020', 'Headquarters': 'Ahmedabad, Gujarat',
   'Founders': 'Dr Ravindra Raj Binod Mistri and Maulik Mota',
   'Current Leaders': 'Dr Ravindra Raj Binod Mistri, Founder and CEO',
   'Vehicle': 'Infinity One small satellite launcher',
   'Status': 'Sounding rocket flown 14-Mar-2026; first commercial launch targeted Jan-2028'},
  ['Flew a sounding rocket on 14-Mar-2026 with an IN-SPACe authorisation in hand.',
   'Targets a first commercial launch in Jan-2028 for the Infinity One small launcher.',
   'One of a small number of Indian launch companies outside the Hyderabad-Chennai-Bengaluru cluster.'],
  ['A sounding rocket is not an orbital launcher, and the gap between the two is most of the engineering. But it is a real flight with a real authorisation, which separates Omspace from the larger group of Indian launch startups whose vehicles exist as renderings and engine tests. The company is in Ahmedabad, away from the three cities where almost all of this industry sits.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - the authorising body for private launches')],
  'https://omspace.in/',
  'Funding has not been disclosed in any source found. The Jan-2028 commercial date is the company\u2019s own.'),

C('Astrobase Space Technologies', 'Full-flow staged-combustion methane engines and a partially reusable launcher',
  'launch',
  'Chasing a full-flow staged-combustion engine, a cycle only SpaceX has ever flown.',
  {'Founded': '2024', 'Headquarters': 'Bengaluru, Karnataka',
   'Founders': 'Neeraj Khandelwal and Ankita Chandra',
   'Current Leaders': 'Neeraj Khandelwal, Co-founder',
   'Funding': 'Seed reported between USD 7M and USD 10M',
   'Engine cycle': 'Full-flow staged combustion, methane and oxygen'},
  ['Picked the full-flow staged-combustion cycle, which only SpaceX\u2019s Raptor has flown and which several national programmes abandoned.',
   'Raised a seed round reported between USD 7M and USD 10M.',
   'Designing a partially reusable launch vehicle around the engine.'],
  ['Full-flow staged combustion sends both propellants through their own preburners, so the whole flow reaches the chamber as gas and no turbine ever sees the other fluid. It is the most efficient cycle anyone has built and it is brutally hard: the Soviet RD-270 never flew, the US Integrated Powerhead Demonstrator stayed a demonstrator, and Raptor took a decade and a company with a working rocket behind it.',
   'That a four-person-era Indian startup has chosen it is either the most ambitious engineering bet in the country\u2019s private sector or a very long way from a flight. First flight is more than two years out on the company\u2019s own account, and there is no public test-stand footage to judge it by.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space authorisations')],
  None,
  'Early stage. Funding is reported as a range and no test campaign has been published. The engine cycle is the company\u2019s stated choice, not a demonstrated capability.'),

C('Astrophel Aerospace', 'Semi-cryogenic engines, turbopumps and a reusable launch vehicle',
  'launch',
  'Building turbopumps, which is the part of a rocket engine that Indian industry has historically found hardest to source.',
  {'Founded': '2022', 'Headquarters': 'Pune, Maharashtra',
   'Founders': 'Suyash Bafna and Immanuel Louis',
   'Current Leaders': 'Suyash Bafna, Co-founder and CEO',
   'Focus': 'Semi-cryogenic engines, turbopumps, reusable vehicle'},
  ['Working on semi-cryogenic engines and their turbopumps rather than buying them in.',
   'Targets a reusable vehicle, with no flight test authorised at the time of writing.'],
  ['The turbopump is the component that decides whether a liquid engine is a national capability or an import. India\u2019s own semi-cryogenic programme took the better part of two decades, and the private companies that followed have mostly started with pressure-fed engines to avoid the problem. Astrophel went at the pump.',
   'The round is small and the company is early. What would change its standing is a published pump test at representative speed and pressure - the public evidence that separates a turbomachinery programme from a drawing of one.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - authorisations for private test flights')],
  None,
  'Early, with a small raise. No flight test has been authorised and no pump test published in sources found.'),

C('Abyom SpaceTech and Defence', 'Reusable launch vehicles and rocket engines',
  'launch',
  'A reusable-launch programme with an engine in development and no dated flight.',
  {'Founded': '2021', 'Headquarters': 'Hyderabad, Telangana (operations), with roots in Uttar Pradesh',
   'Founders': 'Jainul Abedin', 'Current Leaders': 'Jainul Abedin, Founder and CEO',
   'Focus': 'Reusable engine and vehicle development'},
  ['Developing a reusable engine and vehicle.',
   'Named among the private launch companies IN-SPACe engages with, though no flight has been authorised.'],
  ['Abyom belongs to the part of the Indian launch field where ambition has outrun the evidence: a reusable vehicle is the stated goal, an engine is in development, and no hop test has been scheduled. That is not a criticism so much as a description of where most of this sector is. The milestone that would move it is a dated hop test, which is also the milestone the company has not set.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - the authorising body')],
  None,
  'No dated flight. Funding not found in public sources.'),

C('SpaceFields', 'Solid-propellant propulsion, including aerospike motors',
  'launch',
  'Solid propulsion, including an aerospike - a nozzle shape that stays efficient all the way up and that almost nobody has flown.',
  {'Founded': '2021', 'Headquarters': 'Bengaluru, Karnataka',
   'Founders': 'Apurwa Masook and team', 'Current Leaders': 'Apurwa Masook, Co-founder',
   'Funding': 'Pre-Series A of about USD 5M (Sep-2025)',
   'Focus': 'Solid-propellant motors, aerospike nozzle'},
  ['Raised a pre-Series A of about USD 5M in Sep-2025.',
   'Working on an aerospike motor alongside conventional solid propulsion.'],
  ['A conventional bell nozzle is tuned for one altitude and is wrong everywhere else; an aerospike lets the atmosphere itself shape the outer edge of the exhaust, so it stays near-optimal from sea level to vacuum. The idea is sixty years old and the flight record is almost empty - the X-33 that was to carry one was cancelled before it flew.',
   'SpaceFields sells solid motors as its working business and carries the aerospike as the research line. That is the right order: the motors can earn revenue from launch companies and defence while the harder thing matures.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space authorisations')],
  None,
  'No export or flight has been announced. The aerospike is a development programme, not a product.'),

C('Bharath Space Vehicle', 'Two-stage small satellite launch vehicle (concept stage)',
  'launch',
  'A two-stage small launcher at concept stage, in Surat.',
  {'Founded': 'Mid-2020s', 'Headquarters': 'Surat, Gujarat',
   'Founders': 'Dr N. Vedachalam and co-founders',
   'Current Leaders': 'Dr N. Vedachalam, Co-founder',
   'Status': 'Concept stage'},
  ['Working on a two-stage small satellite launcher at concept stage.'],
  ['Included for completeness rather than for traction. The company is at concept stage with no announced funding, and the honest thing to record is that there is little to record. India now has enough declared small-launch companies that the interesting question is which of them reach a static fire, and this one has not yet announced that it is trying to.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space authorisations')],
  None,
  'Concept stage. No funding announced and no hardware published in sources found.'),

C('Cosmicport', 'Reusable methane-oxygen engines and a small launch vehicle',
  'launch',
  'Methane-oxygen reusable engines, from Thoothukudi - next to the new Kulasekarapattinam spaceport.',
  {'Founded': '2023', 'Headquarters': 'Thoothukudi, Tamil Nadu',
   'Founders': 'Naveen TS Velayudham and co-founders',
   'Current Leaders': 'Naveen TS Velayudham, Co-founder',
   'Focus': 'Reusable methane-oxygen engine, small launcher'},
  ['Developing a reusable methane-oxygen engine and a small launcher.',
   'Based in Thoothukudi, the district that also holds ISRO\u2019s new Kulasekarapattinam small-launch spaceport.'],
  ['Methane is the propellant the reusable era settled on: it burns clean enough that an engine can fly again without being stripped, and it can in principle be made off-world. Nearly every new launch company of the 2020s picked it, which means Cosmicport is making a conventional choice in a crowded field rather than a contrarian one.',
   'Its geography is the more interesting fact. Kulasekarapattinam, a few tens of kilometres away, is being built specifically for small launchers on southward polar trajectories. A launch company that grows up next to the pad it would use is a pattern worth watching in a country whose space industry has so far clustered around three inland cities.'],
  [S(1, 'https://www.isro.gov.in/', 'ISRO - the Kulasekarapattinam small-launch spaceport')],
  None,
  'Early stage. No flight test scheduled and no funding figure found.'),
]


NEW += [

# ------------------------------------------------- servicing, refuelling, ISAM
C('OrbitAID Aerospace', 'In-orbit refuelling, docking interfaces and satellite life extension',
  'sat',
  'Lost its first refuelling demonstrator on PSLV-C62 and rebuilt the mission around two smaller satellites.',
  {'Founded': '2021', 'Headquarters': 'Chennai, Tamil Nadu',
   'Founders': 'Sakthikumar R and co-founders',
   'Current Leaders': 'Sakthikumar R, Co-founder and CEO',
   'Funding': 'Pre-seed of USD 1.5M (Jan-2025, Unicorn India Ventures). A larger raise of about USD 15M was discussed publicly in early 2026; no close has been found.',
   'Key technology': 'SIDRP docking and refuelling port; ARCAS docking mechanism'},
  ['AayulSAT, its first refuelling demonstrator, was lost when PSLV-C62 failed on 12-Jan-2026.',
   'Rebuilt the plan around a smaller satellite on SSLV and a two-satellite docking pair, reported as AayulSAT-1A and the AayulSAT-2A/2B twins.',
   'Says the SIDRP port reached TRL 7 after a zero-gravity flight test in Florida - the company\u2019s own assessment.',
   'Reported in Nov-2026 to have operators lined up for a commercial mission by the end of 2027.'],
  ['Refuelling a satellite requires solving two problems at once: flying one spacecraft to another precisely enough to touch it, and then moving propellant across a joint that was never designed to be opened in vacuum. OrbitAID built its answer to the second - a port it calls SIDRP - and intended to fly it in January 2026.',
   'PSLV-C62 failed in its third stage and the demonstrator was lost with fifteen other payloads. What the company did next is the part worth recording: rather than rebuild the same satellite, it split the mission, putting a fuel-transfer test on a small SSLV flight and moving the docking demonstration to a pair of roughly 70 kg satellites. Reported dates for that docking have moved repeatedly - Dec-2026 in one account, Feb-2027 in another - which is ordinary for a first rendezvous mission and is why no single date should be quoted as settled.'],
  [S(1, 'https://en.wikipedia.org/wiki/PSLV-C62', 'Wikipedia - PSLV-C62 and the payloads lost'),
   S(2, 'https://thedeeptech.in/article/orbitaid-lines-up-an-sslv-flight-and-a-2027-docking-mission-to-prove-satellites-can-be-refuelled-in-orbit', 'The DeepTech - the SSLV flight and the 2027 docking mission'),
   S(3, 'https://orbitaid.com/newsroom/orbitaid-s-ayulsat', 'OrbitAID newsroom - AayulSAT')],
  'https://orbitaid.com/',
  'Reported docking dates conflict between outlets (Dec-2026 and Feb-2027). The TRL 7 rating is the company\u2019s own. The satellite name appears as both AayulSAT and AyulSAT, and one source places the company in Bengaluru rather than Chennai.'),

C('Vellon Space', 'Microgravity research and in-orbit manufacturing platforms',
  'sat',
  'Acquired by a foreign parent, which leaves an open question about what the Indian entity still builds.',
  {'Founded': '2022', 'Headquarters': 'Bengaluru, Karnataka',
   'Founders': 'Ajay Kumar', 'Current Leaders': 'Ajay Kumar, Founder',
   'Status': 'Acquired by Helogen Corporation',
   'Focus': 'Microgravity research platforms, in-orbit manufacturing'},
  ['Built microgravity research platforms aimed at pharmaceutical and materials work in orbit.',
   'Acquired by Helogen Corporation, which makes it one of the first Indian space startups to exit by acquisition to a foreign parent.'],
  ['An acquisition is a real outcome and India\u2019s space sector has had very few, so Vellon matters as a data point whatever happens next. What is genuinely unclear is the shape of what remains: whether the Bengaluru entity still designs and builds flight hardware, or whether the acquisition took the team and the intellectual property and left a sales presence.',
   'The page records the uncertainty rather than resolving it, because the sources do not. It is the sort of question that a single clear statement from either company would settle.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None,
  'Whether the Indian entity still builds flight hardware after the Helogen acquisition could not be confirmed. Treat its current capability as unestablished.'),

C('Astradyn Systems', 'Spacecraft autonomy software for rendezvous and docking',
  'ssa',
  'Perception and navigation software for spacecraft that have to find each other.',
  {'Founded': 'Mid-2020s', 'Headquarters': 'India (city not confirmed)',
   'Founders': 'Not confirmed in public sources',
   'Focus': 'Perception and navigation for rendezvous and docking',
   'First output': 'An open-source fiducial marker system'},
  ['Working on perception and navigation software for rendezvous and docking.',
   'Its first published output is an open-source marker system - the visual targets a chasing spacecraft locks onto.'],
  ['India now has at least four companies planning to dock one spacecraft with another - OrbitAID, InspeCity, Aule Space and Cosmoserve among them - and all of them need the same thing: software that can tell, from a camera, exactly where the other object is and how it is tumbling. Astradyn is building that layer rather than a spacecraft.',
   'Releasing the marker system as open source is a sensible opening move for a software company with no flight heritage: it puts the hardest-to-fake part of the work in public where customers can evaluate it. There is no hardware and no mission, which is the point - the company is positioned as a supplier to the others on this page.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None,
  'Very early. Founders, city and funding could not be confirmed in public sources.'),

# ------------------------------------------------------- payloads and sensing
C('EON Space Labs', 'Miniature optical and infrared Earth-observation payloads',
  'eo',
  'Its MIRA telescope flew twice in 2026 - once into the sea with PSLV-C62, once successfully on a Transporter.',
  {'Founded': '2021', 'Headquarters': 'Hyderabad, Telangana',
   'Founders': 'Not confirmed in public sources',
   'Focus': 'Miniature optical and infrared payloads for small satellites',
   'Flight record': 'Payload lost on PSLV-C62 (12-Jan-2026); MIRA telescope flew on TakeMe2Space MOI-1A (01-Oct-2026)'},
  ['Lost a payload in the PSLV-C62 failure on 12-Jan-2026.',
   'Flew its MIRA telescope as a hosted payload on TakeMe2Space\u2019s MOI-1A, launched 01-Oct-2026 - a successful flight nine months after the failure.',
   'Builds payloads rather than satellites, so its instruments fly on other companies\u2019 platforms.'],
  ['EON\u2019s 2026 is a compact illustration of how the hosted-payload model distributes risk. A payload maker does not carry the licence, the bus or the launch contract; it builds an instrument and puts it on somebody else\u2019s spacecraft. When PSLV-C62 failed in January it lost hardware but not a programme, and by October a second instrument was in orbit on an Indian platform that had itself been rebuilt after the same failure.',
   'The model has a ceiling: the host satellite holds the licences and the customer relationship, so the payload maker captures a thin slice of the mission. It also has a floor, which is that two launch failures in a row would not end the company.'],
  [S(1, 'https://en.wikipedia.org/wiki/PSLV-C62', 'Wikipedia - PSLV-C62 and the payloads lost')],
  None,
  'Founders and funding could not be confirmed. Host satellites hold the mission licences, so EON\u2019s regulatory footprint is limited to export control.'),

C('LuminASIC', 'Visible, SWIR and LWIR image sensors and readout integrated circuits',
  'eo',
  'Designs the sensor chips themselves - the layer below everyone else on this page.',
  {'Founded': 'Mid-2020s', 'Headquarters': 'New Delhi',
   'Founders': 'Not listed publicly', 'Current Leaders': 'No CEO listed publicly',
   'Customers named': 'ISRO and DRDO',
   'Focus': 'Visible, short-wave and long-wave infrared sensors and readout chips'},
  ['Designs visible, SWIR and LWIR image sensors and the readout chips that go with them.',
   'Names ISRO and DRDO as customers.',
   'Fabricates through a foreign foundry, which puts its exposure in export control rather than spectrum or launch licensing.'],
  ['Almost every Earth-observation company in India buys its detector. LuminASIC designs one. That is a different business with a different risk: no launch to fail, no constellation to fund, but a dependence on foundry access that no amount of Indian capital can substitute for, because the processes for infrared readout chips exist in a handful of fabs worldwide.',
   'An infrared sensor design sent to a foreign foundry is a controlled technology moving across a border, which is the company\u2019s real regulatory exposure and an unusual one for this sector.'],
  [S(1, 'https://www.isro.gov.in/', 'ISRO - named as a customer')],
  None,
  'No CEO is listed publicly and funding could not be found. Customer relationships are as stated by the company.'),

C('Augsense Lab', 'Rydberg-atom quantum RF receivers for ground, airborne and space use',
  'rf',
  'A quantum RF receiver - an atom-based antenna that is not an antenna.',
  {'Founded': 'Mid-2020s', 'Headquarters': 'Kerala (city not confirmed)',
   'Founders': 'Kannan Kesavapillai and Sudheer Krishnankutty Nair',
   'Current Leaders': 'Kannan Kesavapillai, CEO; Sudheer Krishnankutty Nair, COO',
   'Partnership': 'MoU with LocationMind (Japan)',
   'Focus': 'Rydberg-atom RF sensing'},
  ['Developing a Rydberg-atom radio-frequency receiver for ground, airborne and satellite use.',
   'Signed an MoU with LocationMind of Japan.',
   'States a satellite payload as an aim, with no mission or date announced.'],
  ['A Rydberg receiver replaces the metal antenna with a vapour of atoms excited into enormous, loosely bound states that respond to passing radio fields. Because the atoms set the scale, one cell can in principle cover a frequency range no conventional antenna can, and the sensitivity is bounded by physics rather than by the receiver\u2019s own noise.',
   'It is genuinely promising and genuinely unproven in orbit. Augsense states a satellite payload as an aim; there is no manifest and no date. The Japanese MoU is the most concrete thing on the record.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None,
  'A payload is a stated aim with no mission or date. Funding could not be found.'),

C('QNu Labs', 'Quantum key distribution, including a satellite QKD payload',
  'rf',
  'Quantum-safe keys from orbit, which is the one application where satellites beat fibre outright.',
  {'Founded': '2016', 'Headquarters': 'Bengaluru, Karnataka',
   'Founders': 'Sunil Gupta, Mark Mathias, Srinivasa Rao Aluri and Dr Anil Prabhakar',
   'Focus': 'Quantum key distribution and quantum-safe cryptography',
   'Space work': 'Satellite QKD payload in development'},
  ['Established in quantum-safe cryptography on the ground, with a satellite QKD payload in development.',
   'One of the few Indian companies working on the space segment of quantum communications.'],
  ['Quantum key distribution over fibre runs out at a few hundred kilometres, because the single photons that carry the key cannot be amplified without destroying the property that makes them secure. A satellite sidesteps the problem by sending them through vacuum - which is why China flew Micius and why the technology is treated as strategic rather than commercial.',
   'QNu\u2019s ground business is real and selling; the space payload is a development programme with no flight scheduled. Those two facts should be held apart when the company is described.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  'https://www.qnulabs.com/',
  'The satellite payload is in development with no flight scheduled. The ground business is separate and established.'),

C('Astrogate Labs', 'Optical inter-satellite communication terminals',
  'rf',
  'Laser links between satellites, targeted for flight in 2027.',
  {'Founded': '2017', 'Headquarters': 'Bengaluru, Karnataka',
   'Founders': 'Nitish Singh and Tanveer Ahmed',
   'Focus': 'Free-space optical terminals for satellite-to-satellite links',
   'Target': 'Inter-satellite terminal flight in 2027'},
  ['Developing optical terminals for satellite-to-satellite links.',
   'Targets an inter-satellite terminal flight in 2027.',
   'A component supplier rather than an operator, so it carries export exposure rather than spectrum filings.'],
  ['Every large constellation now being built - Starlink, Kuiper, Guowang, IRIS\u00b2 - routes traffic between its own satellites on laser links rather than bouncing everything off the ground. The terminals are a genuine bottleneck, and a handful of companies worldwide make them.',
   'Astrogate is India\u2019s entry in that market. A terminal is easier to sell than a satellite, because the customer is another space company rather than a government, and harder to prove, because nobody buys an optical terminal that has not worked in orbit. The 2027 flight is therefore the whole company in one event.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  'https://astrogatelabs.com/',
  'The 2027 flight target is the company\u2019s own. No RF spectrum filing applies to an optical terminal, so its regulatory exposure is export control.'),

C('Olee Space', 'Free-space optical communication terminals, defence first',
  'rf',
  'Optical links aimed at defence customers before space ones.',
  {'Founded': 'Mid-2020s', 'Headquarters': 'Pune, Maharashtra',
   'Founders': 'James Solomon and Suman Hiremath',
   'Current Leaders': 'James Solomon and Suman Hiremath, Co-founders',
   'Focus': 'Free-space optical links; defence market first'},
  ['Building free-space optical communication links, with defence as the first market.',
   'No space terminal flown.'],
  ['Taking the defence market first is a deliberate order of business: a terrestrial or airborne optical link earns revenue years before a space-qualified one, and the hard parts - pointing, acquisition, tracking through atmosphere - are shared. The risk is that the two product lines diverge enough that the defence revenue never funds the space terminal.',
   'Nothing has flown, and the company has not announced a flight.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None,
  'No space flight scheduled. Funding could not be found in public sources.'),
]


NEW += [

# --------------------------------------------------- satellites and platforms
C('Aadyah Aerospace', 'Space and defence subsystems, actuators and electro-mechanical assemblies',
  'heavy',
  'Raised a Series A partly to buy an American company, which almost nothing else in this sector has tried.',
  {'Founded': '2016', 'Headquarters': 'Bengaluru, Karnataka',
   'Funding': 'Series A of Rs 31.5 crore (Jun-2026, Helios Holdings)',
   'Revenue': 'Rs 14.12 crore reported for FY25',
   'Focus': 'Subsystems, actuators and electro-mechanical assemblies for space and defence',
   'Customers reported in': 'Europe, the United States, Israel, Singapore and Australia'},
  ['Raised Rs 31.5 crore in a Series A led by Helios Holdings in Jun-2026.',
   'Reported FY25 revenue of Rs 14.12 crore - a real trading business rather than a pre-revenue startup.',
   'The round was stated to be partly for acquiring a US company.',
   'Reports customers across Europe, the United States, Israel, Singapore and Australia.'],
  ['Most of the Indian space sector raises money to build a first product. Aadyah raised money partly to buy a company abroad, which is a different stage of business and an unusual one here. It already sells - the FY25 revenue figure is small but real - and it sells across five foreign markets.',
   'Subsystems and actuators are unglamorous and they are where a supply chain is actually constrained. A satellite programme stalls for want of a reaction wheel or a deployment mechanism far more often than for want of a vision.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None,
  'The US acquisition was stated as a use of funds; no completed transaction has been confirmed in sources found.'),

C('NIBE Space', 'Earth-observation satellites, as the space arm of a listed defence manufacturer',
  'eo',
  'The space arm of a listed defence manufacturer, which contracted its first satellite from Thales Alenia Space.',
  {'Founded': '2024', 'Headquarters': 'Pune, Maharashtra',
   'Parent': 'NIBE Limited, a listed defence manufacturer',
   'Current Leaders': 'Ganesh Nibe, Chairman and Managing Director, NIBE Limited',
   'First satellite': 'One optical satellite contracted from Thales Alenia Space (Feb-2025)'},
  ['Contracted an optical Earth-observation satellite from Thales Alenia Space in Feb-2025.',
   'Backed by a listed parent, which changes its financing profile against the venture-funded field.',
   'No launch date announced.'],
  ['NIBE represents a route into space that the startup narrative tends to miss: an established listed manufacturer buying a satellite from a European prime rather than building one. The capability transfer is real but it is a procurement, not an indigenous build, and the distinction matters when the sector\u2019s progress is being counted.',
   'Thales Alenia Space has been unusually active in India through 2026, also partnering with Dhruva Space. A turnkey deal usually leaves the supplier carrying much of the regulatory load, which is why NIBE\u2019s own filings footprint may stay small even once the satellite flies.'],
  [S(1, 'https://www.thalesaleniaspace.com/', 'Thales Alenia Space - the contracted supplier')],
  'https://www.nibe.in/',
  'No launch date announced. The satellite is contracted from a foreign prime rather than built in India.'),

C('Grahaa Space', 'Earth-observation video nanosatellites',
  'eo',
  'Flew on Vikram-1, India\u2019s first private orbital launch.',
  {'Founded': '2021', 'Headquarters': 'Bengaluru, Karnataka',
   'Funding': 'Seeking about USD 2.5M; no closed institutional round found',
   'Focus': 'Video-capable Earth-observation nanosatellites',
   'Flight record': 'SOLARAS flew on Vikram-1 (18-Jul-2026)'},
  ['SOLARAS flew on Vikram-1 on 18-Jul-2026 - a payload on India\u2019s first successful private orbital launch.',
   'Signed a multi-launch MoU with Innospace of South Korea on 21-Apr-2026.',
   'Still seeking its first institutional round at the time of writing.'],
  ['Being on the first successful Indian private orbital flight is a credential no amount of funding buys, and Grahaa has it. The satellite was a technology demonstration flying alongside Skyroot\u2019s own SCOPE and payloads from Cosmoserve and Germany\u2019s DCubed, into roughly 450 km at 60 degrees.',
   'The commercial position is less settled: an unfunded company with a flown demonstrator and a launch MoU with a Korean provider. Video from orbit is a harder sell than still imagery, because the data rates are punishing and the applications are narrower than the demonstrations suggest.'],
  [S(1, 'https://www.space.com/space-exploration/launches-spacecraft/skyroot-aerospace-india-first-private-orbital-launch-vikram-1', 'Space.com - Vikram-1 and its payloads'),
   S(2, 'https://www.satellitetoday.com/launch/2026/07/20/skyroot-aerospace-makes-history-for-india-with-first-launch-success/', 'Via Satellite - the Vikram-1 launch')],
  None,
  'No closed institutional round found. The Innospace agreement is an MoU, not a firm launch contract.'),

C('Red Balloon Aerospace', 'Stratospheric balloons and airships as a near-space test platform',
  'heavy',
  'Not orbital at all - and that is the business, because testing in the stratosphere is cheap.',
  {'Founded': '2021', 'Headquarters': 'Vijayawada, Andhra Pradesh',
   'Funding': 'No priced round found; reported to be preparing a seed round',
   'Focus': 'Stratospheric balloons and airships',
   'Flight record': 'Mission SANA flew 27-May-2026'},
  ['Flew Mission SANA on 27-May-2026.',
   'Reports more than eight missions committed by other space-technology firms.',
   'Offers a route to near-space flight heritage without a launch contract.'],
  ['A stratospheric balloon reaches 30-odd kilometres, where the pressure, the cold and much of the radiation environment resemble space closely enough to shake out a payload before it is committed to a rocket. The flight costs a fraction of a launch slot and can be repeated next month if something fails.',
   'For a sector where a single launch failure in January 2026 destroyed sixteen satellites, a cheap rehearsal platform is a more useful business than it sounds. The eight committed missions, if they fly, would make Red Balloon a quiet piece of infrastructure under several of the other companies on this page.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None,
  'No priced funding round found. The committed-mission count is the company\u2019s own.'),

C('QOSMIC', 'Optical ground stations for laser downlinks',
  'rf',
  'The ground half of the laser-communications problem, which is where the weather lives.',
  {'Founded': '2023', 'Headquarters': 'Bengaluru, Karnataka',
   'Funding': 'Seed of about USD 3.33M (Jun-2026)',
   'Focus': 'Optical ground stations',
   'Target': 'Flight planned for Q2 2027'},
  ['Raised a seed round of about USD 3.33M in Jun-2026.',
   'Building optical ground stations for laser downlinks.',
   'Plans a flight element in Q2 2027.'],
  ['A laser downlink carries far more data than radio and needs no spectrum licence, which is why every high-rate Earth-observation constellation is interested. The catch is cloud: an optical ground station is useless under overcast, so the network has to be geographically spread and sized for the weather rather than for the traffic.',
   'QOSMIC is building that ground side. It is a less crowded position than the terminal business Astrogate and Olee are in, and it pairs naturally with them - though a ground-station network is a capital business, not a product one.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None,
  'The Q2 2027 flight target is the company\u2019s own.'),

C('N Space Tech', 'Radios, cubesat modules and small-satellite subsystems',
  'sat',
  'Flew a UHF payload on POEM and holds its own IN-SPACe authorisation.',
  {'Founded': '2019', 'Headquarters': 'Hyderabad, Telangana',
   'Founders': 'Divya Kothamasu', 'Current Leaders': 'Divya Kothamasu, Founder',
   'Focus': 'Radios and cubesat modules',
   'Flight record': 'UHF payload flown on POEM-4'},
  ['Flew a UHF payload on POEM-4, the orbital platform ISRO makes from a spent PSLV fourth stage.',
   'Holds an IN-SPACe authorisation in its own name - uncommon for a company of its size.',
   'One of the few women-founded companies in the Indian upstream sector.'],
  ['POEM turns the PSLV\u2019s spent fourth stage into a short-lived orbital platform, which has become the cheapest way for a small Indian company to get something into space and say it worked. N Space Tech used it for a UHF payload.',
   'Holding its own authorisation rather than flying under someone else\u2019s is the detail that distinguishes it from a pure component supplier: it means the company has been through the regulatory process itself, which is a capability in a country where that process is only a few years old.'],
  [S(1, 'https://www.isro.gov.in/', 'ISRO - the POEM orbital platform')],
  None,
  'Small company; the next mission has not been announced.'),

C('Paras Defence and Space Technologies', 'Space optics and electro-optical systems (listed)',
  'heavy',
  'Makes the optics inside imaging payloads, and exports them to Israel.',
  {'Founded': '2009', 'Headquarters': 'Navi Mumbai, Maharashtra',
   'Listed': 'Yes, on Indian exchanges',
   'Current Leaders': 'Munjal Sharad Shah, Managing Director',
   'Focus': 'Optics for space imaging payloads, defence electro-optics',
   'Export': 'Order to Israel running Feb-2026 to Nov-2026'},
  ['A listed company supplying optics for space imaging payloads.',
   'Ran an export order to Israel from Feb-2026 to Nov-2026.',
   'One of the few Indian firms making large space-grade optics rather than buying them.'],
  ['The mirror or lens assembly is often the single most expensive and least substitutable item in an imaging satellite, and the number of places in the world that can polish one to the required figure is small. Paras is India\u2019s listed entrant in that trade.',
   'Its space work sits inside a larger defence electro-optics business, which is both its stability and the reason its space revenue is hard to isolate from published accounts.'],
  [S(1, 'https://www.parasdefence.com/', 'Paras Defence - company site')],
  'https://www.parasdefence.com/',
  'Space optics sit inside a larger defence business and are not separately reported. Export order details are as announced.'),

C('Saankhya Labs', 'Satellite communication terminals, software-defined radios and chipsets',
  'rf',
  'Now inside Tejas Networks, which puts a Tata group balance sheet behind satellite terminals.',
  {'Founded': '2007', 'Headquarters': 'Bengaluru, Karnataka',
   'Parent': 'Tejas Networks (Tata group)',
   'Current Leaders': 'Arnob Roy, Managing Director and CEO, Tejas Networks',
   'Focus': 'S-band vessel-tracking terminals, locomotive terminals, satellite phones on ISRO capacity'},
  ['Acquired into Tejas Networks, a listed Tata group company.',
   'Builds S-band vessel-tracking terminals, a locomotive terminal and a satellite phone operating on ISRO capacity.',
   'One of very few Indian companies designing its own radio chipsets rather than integrating others\u2019.'],
  ['Saankhya spent years as an independent chipset company before the Tejas acquisition, and the chipset design capability is the part that is genuinely scarce. Terminals on ISRO capacity - vessel tracking, locomotives, satellite telephony - are a domestic market created largely by regulation and public procurement.',
   'The Tata ownership changes what the company can attempt. Direct-to-device, where an ordinary handset talks to a satellite, is the obvious adjacency and the one where chipset design matters most.'],
  [S(1, 'https://www.tejasnetworks.com/', 'Tejas Networks - parent company')],
  'https://www.saankhyalabs.com/',
  'Now a subsidiary; its space revenue is not separately reported by the listed parent.'),

C('Siliconia Technologies', 'AESA radar, phased arrays and satellite communication antennas',
  'rf',
  'Phased arrays for defence, with an IN-SPACe MoU and no space hardware yet.',
  {'Founded': '2019', 'Headquarters': 'Pune, Maharashtra',
   'Focus': 'AESA radar, phased arrays, satcom antennas',
   'Record': 'Two iDEX wins; MoU with IN-SPACe'},
  ['Won two iDEX defence innovation awards.',
   'Signed an MoU with IN-SPACe.',
   'No space mission, export deal or foreign customer found in public sources.'],
  ['An electronically steered array points a beam without moving, which is what a satellite terminal on a moving vehicle needs and what a ground station tracking a low-orbit satellite would rather have than a dish. The technology transfers directly from the defence radar work Siliconia already does.',
   'The honest state of it is that the space side is an intention backed by an MoU. The iDEX wins are real and are defence awards.'],
  [S(1, 'https://idex.gov.in/', 'iDEX - the defence innovation scheme')],
  None,
  'No space mission, export deal or foreign customer found. The IN-SPACe MoU is not an authorisation.'),

C('Omnipresent Robot Technologies', 'Space robotics software and a planned SAR satellite',
  'ssa',
  'Robotics software with a defence-funded SAR satellite attached.',
  {'Founded': '2012', 'Headquarters': 'Noida, Uttar Pradesh',
   'Focus': 'Space robotics software; OmniSAR3D satellite',
   'Record': 'Several iDEX awards and an ADITI 1.0 challenge win'},
  ['Holds several iDEX awards and an ADITI 1.0 challenge win.',
   'Developing OmniSAR3D, a SAR satellite, under a defence innovation award.',
   'Worked on rover navigation software in the Indian lunar context.'],
  ['Omnipresent came to space from robotics rather than from aerospace, and its software lineage shows in what it builds: navigation and autonomy rather than structures and propulsion. The defence innovation route - iDEX, ADITI - is a distinct funding path from venture capital and comes with a customer attached.',
   'OmniSAR3D has an award behind it but no launch date or provider found, which is the usual position for a defence-funded satellite at this stage.'],
  [S(1, 'https://idex.gov.in/', 'iDEX - the defence innovation scheme')],
  'https://www.omnipresentrobottech.com/',
  'No launch date or provider found for OmniSAR3D. Funding outside the defence awards could not be established.'),

C('Orbix Global', 'Risk analytics and underwriting support for space insurance',
  'ssa',
  'Scores satellites for insurers, in a year when an Indian launch failure destroyed sixteen of them.',
  {'Founded': 'Mid-2020s', 'Headquarters': 'Tamil Nadu (city to confirm)',
   'Founders': 'Madhankumar Chockalingam',
   'Current Leaders': 'Madhankumar Chockalingam, Founder and CEO',
   'Focus': 'Risk scoring for satellite insurers and operators'},
  ['Builds risk scoring for satellites, sold to insurers and operators.',
   'Occupies a niche with almost no Indian competition.'],
  ['Space insurance is a small global market having a difficult decade, and the PSLV-C62 failure in January 2026 is exactly the kind of event that reprices it. Every Indian operator that now needs third-party liability cover and launch insurance is a potential customer for somebody who can quantify the risk.',
   'This is a downstream, analytical business rather than a hardware one, which is why it has been absent from most surveys of the Indian space sector - and why the sector\u2019s own insurers have mostly been foreign.'],
  [S(1, 'https://en.wikipedia.org/wiki/PSLV-C62', 'Wikipedia - the PSLV-C62 failure')],
  None,
  'Early stage. Funding and customer names could not be confirmed.'),

C('Maargin', 'Low-Earth-orbit communications constellation',
  'rf',
  'A declared communications constellation with no demonstration mission published.',
  {'Founded': 'Mid-2020s', 'Headquarters': 'Bengaluru, Karnataka',
   'Backers named on its site': 'Point One Capital and Social Alpha',
   'Focus': 'LEO communications constellation',
   'Status': 'Registered with IN-SPACe per its own site'},
  ['Says it is registered with IN-SPACe.',
   'Names Point One Capital and Social Alpha as backers; amounts not disclosed.',
   'No demonstration mission or launch date published.'],
  ['A communications constellation is the most capital-hungry thing in this industry and the one where a first demonstration satellite matters most, because spectrum rights are won and kept by bringing a system into use. Maargin has declared the ambition and published neither a demonstrator nor a date.',
   'The entry is here for completeness and because the company is registered. It should be read as a declared intention.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - registration and authorisation')],
  None,
  'No demonstration mission or launch date published; funding amounts not disclosed. Registration with IN-SPACe is not an authorisation to operate.'),

C('Vihaan SpaceTech', 'Small launch vehicles, Hall-effect thrusters and bi-propellant engines',
  'launch',
  'Runs a joint laboratory with a Ukrainian aviation institute, which is an unusual partner for an Indian startup.',
  {'Founded': 'Mid-2020s', 'Headquarters': 'Nagpur, Maharashtra',
   'Focus': 'Microsatellite launcher, sounding rocket, Hall-effect thrusters, bi-propellant engines',
   'Partnership': 'Joint laboratory with Kharkiv Aviation Institute, Ukraine'},
  ['Lists a microsatellite launcher, a sounding rocket, Hall-effect thrusters and bi-propellant engines.',
   'Operates a joint laboratory with the Kharkiv Aviation Institute in Ukraine.',
   'No evidence found of funding, a test campaign or a launch date.'],
  ['The Ukrainian connection is the notable fact. Kharkiv Aviation Institute sits inside a rocket-engineering tradition - Yuzhnoye and Yuzhmash are in Dnipro - that produced some of the most capable launch vehicles ever built, and whose expertise has been dispersed by war. An Indian startup running a joint laboratory there is a real transfer channel, and a fragile one.',
   'Against that, the company has published nothing to show for it: no funding, no test campaign, no date. The product list is broad in a way that usually indicates a company earlier than its catalogue suggests.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None,
  'No evidence of funding, a test campaign or a launch date was found. The product list is as published by the company.'),

C('Caliche', 'Industrial biotechnology, with a space-biology payload programme',
  'sat',
  'A petroleum biotechnology company with a microbes-in-orbit project attached.',
  {'Founded': '2016', 'Headquarters': 'Noida, Uttar Pradesh',
   'Current Leaders': 'Amit Priyadarshan, CEO; Ankit Kumar, VP Strategy and New Ventures',
   'Core business': 'Industrial and petroleum biotechnology',
   'Space project': 'Project BeyonEa, under an MoU with IN-SPACe; shows Blue Origin as a partner'},
  ['Core business is industrial biotechnology, not space.',
   'Project BeyonEa aims to send microbes to orbit under an MoU with IN-SPACe.',
   'Shows Blue Origin as a partner.',
   'No launch provider or date confirmed.'],
  ['Caliche is on this page as an example of a pattern rather than as a space company: an established business in another industry taking one payload ambition into orbit. Microbial behaviour in microgravity is a legitimate research area with industrial applications in the company\u2019s own field.',
   'One payload ambition with an MoU and a named partner is some way short of a programme, and the page should not imply otherwise.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - MoU partner')],
  None,
  'A single payload ambition with no launch provider or date confirmed. The core business is not space.'),
]


# Companies that are real and registered but about which very little is public.
# They are carried because a roster that silently drops them implies they do not
# exist, and because the thinness is itself the finding - several are named in
# government or industry lists and have published almost nothing since.
NEW += [

C('InterCosmos', 'Space technology (segment not publicly specified)',
  'sat',
  'Seed-funded by an angel fund in 2026, with plans stated for North America and Europe by 2027.',
  {'Headquarters': 'Not recorded in public sources',
   'Funding': 'IAN Angel Fund seed (Apr-2026)',
   'Stated plans': 'North America and Europe by 2027'},
  ['Took an IAN Angel Fund seed investment in Apr-2026.',
   'States plans for North America and Europe by 2027.'],
  ['The funding event is on the record and almost nothing else is. A company that raises an angel round and announces international expansion before publishing what it builds is not unusual at this stage, but it does mean the entry here is a placeholder with a date attached rather than a profile.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None,
  'Segment, city and product could not be established from public sources. Carried for the funding record only.'),

C('Constellation Aerospace', 'Space technology (segment not publicly specified)',
  'sat', 'Named in the Indian space-sector census; little else is public.',
  {'Headquarters': 'Bengaluru, Karnataka'},
  ['Appears in Indian space-sector company censuses.'],
  ['Carried so the roster matches the census it was built from. No funding, product or mission could be confirmed in public sources, and the entry should be read as a name with a city rather than a profile.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None, 'Almost nothing is public. Carried for completeness of the census.'),

C('Orbtrix', 'Space technology (segment not publicly specified)',
  'sat', 'Named in the Indian space-sector census; little else is public.',
  {'Headquarters': 'Bengaluru, Karnataka'},
  ['Appears in Indian space-sector company censuses.'],
  ['As with several names in the long tail of the Indian sector, the company is listed and has published little. Recording the gap is more useful than omitting the name, because the next research pass then knows where to look.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None, 'Almost nothing is public. Carried for completeness of the census.'),

C('OXG Space', 'Space technology (segment not publicly specified)',
  'sat', 'An early company named in sector lists, with no published product.',
  {'Headquarters': 'Not confirmed'},
  ['Named in Indian space-sector prospect and census lists.'],
  ['Carried as a name. Nothing about its product, funding or stage could be confirmed from public sources at the time of writing.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None, 'Almost nothing is public. Carried for completeness of the census.'),

C('SpectraGaze Systems', 'Spectral sensing (segment not fully specified publicly)',
  'eo', 'An early sensing company named in sector lists.',
  {'Headquarters': 'Not confirmed'},
  ['Named in Indian space-sector prospect lists. The name indicates spectral sensing work.'],
  ['The name suggests spectral imaging or sensing, and that inference is as far as the public record supports. No product, funding or mission could be confirmed.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - Indian private space sector')],
  None, 'Segment inferred from the company name only. Nothing else could be confirmed.'),

C('Inorbit Space Telecommunications', 'Satellite communications',
  'rf',
  'Named by the government among authorised space startups, with no activity found since.',
  {'Headquarters': 'Not found in public sources',
   'Status': 'Named among 18 authorised startups in a government statement'},
  ['Named by the government among 18 authorised space startups.',
   'No subsequent activity could be found in public sources.'],
  ['Appearing on a government list of authorised startups is a real fact and a usefully specific one: it means the company went through IN-SPACe. What it does not establish is whether anything followed. This is the clearest case on the page of a company that is formally in the sector and effectively invisible in it.'],
  [S(1, 'https://www.inspace.gov.in/', 'IN-SPACe - the authorisation list')],
  None,
  'Named in a government authorisation list; no activity, product or location found since.'),
]


# Two cards drafted above turned out to duplicate entries the roster already
# carried under fuller legal names - EtherealX sits on the page as "EtherealX
# (Ethereal Exploration Guild)" and Cosmicport as "Cosmicport Space
# Technology". The research is not wasted: their 2026 facts go into those
# existing dossiers through DEV26 below, which is where the user asked for new
# developments to land anyway. Dropping them here rather than deleting the
# drafts keeps the reasoning visible to the next pass.
ALREADY_ON_PAGE = {'EtherealX', 'Cosmicport'}
NEW = [c for c in NEW if c['name'] not in ALREADY_ON_PAGE]


def D(items, src=None, note=None):
    d = {'items': items}
    if src: d['src'] = src
    if note: d['note'] = note
    return d


def P(items, basis):
    return {'items': items, 'basis': basis}


# Links used repeatedly, so the same event is cited the same way everywhere.
L_VIKRAM = {'url': 'https://www.space.com/space-exploration/launches-spacecraft/skyroot-aerospace-india-first-private-orbital-launch-vikram-1',
            'text': 'Space.com - Vikram-1 reaches orbit'}
L_VIKRAM2 = {'url': 'https://www.satellitetoday.com/launch/2026/07/20/skyroot-aerospace-makes-history-for-india-with-first-launch-success/',
             'text': 'Via Satellite - Skyroot\u2019s first success'}
L_C62 = {'url': 'https://en.wikipedia.org/wiki/PSLV-C62', 'text': 'Wikipedia - PSLV-C62'}
L_C62B = {'url': 'https://theprint.in/science/pslv-c62-indian-start-ups-isro/2826212/',
          'text': 'ThePrint - what the startups said after PSLV-C62'}
L_C62C = {'url': 'https://www.thespacereview.com/article/5140/1',
          'text': 'The Space Review - the PSLV-C62 setback'}


# =========================================================================
# 2026 - what actually happened. Keys are the exact `name` on the page.
# =========================================================================

DEV26 = {

# ------------------------------------------------------------ the launch year
'Skyroot Aerospace': D([
  'Reached orbit on 18-Jul-2026 with Vikram-1 on Mission Aagaman from Sriharikota - the first privately developed Indian rocket to do so, and on its first attempt.',
  'Deployed payloads at roughly 450 km and 60 degrees inclination: its own SCOPE satellite plus demonstrators from Grahaa Space, Cosmoserve and Germany\u2019s DCubed.',
  'Made India the third country, after the United States and China, with a privately developed orbital launch capability.',
  'Signed three Vikram launches with HEX20 on 06-Aug-2026, less than three weeks after the first flight.',
  'Holds a launch agreement with LatConnect60 of Australia for an Earth-observation satellite.'],
  [L_VIKRAM, L_VIKRAM2,
   {'url': 'https://aviationweek.com/space/launch-vehicles-propulsion/skyroot-aerospace-achieves-indias-first-private-orbital-launch',
    'text': 'Aviation Week - the launch and its orbit'}],
  'Altitude figures differ slightly between outlets: about 450 km in most accounts, about 453 km in Aviation Week.'),

'Agnikul Cosmos Pvt. Ltd.': D([
  'Did not reach orbit in 2026. The first orbital flight of Agnibaan was still ahead, with public guidance pointing at Q4 2026 or the first half of 2027.',
  'Signed an MoU with ICEYE on 01-Jul-2026, giving the Finnish SAR operator an Indian launch option.',
  'Holds an agreement with Safran on the propulsion side.',
  'Spent the year as the clear number two in Indian private launch after Skyroot crossed the orbital line first.'],
  [L_VIKRAM2],
  'Agnikul\u2019s own flight dates have moved repeatedly since 2023; the Q4 2026 / H1 2027 window is guidance, not a scheduled launch.'),

'EtherealX (Ethereal Exploration Guild)': D([
  'Closed a Series A of about USD 20.5M, announced Jan-2026, co-led by TDK Ventures and BIG Capital with Accel, Prosus, YourNest, BlueHill Capital, Campus Fund and Riceberg Ventures. Reported total funding about USD 25.5M at a valuation near USD 80M.',
  'Moved its Razor Crest Mk-1 demonstration flight to 2027.',
  'Progressed a 150-acre manufacturing campus in Andhra Pradesh, reported as due to be operational by mid-2026, alongside a Tamil Nadu test site.',
  'Published performance targets of up to 24.8 t to low orbit expendable, about 8 t fully reusable, at USD 500 to USD 1,000 per kilogram.'],
  [{'url': 'https://entrackr.com/snippets/spacetech-startup-ethereal-exploration-guild-raises-205-mn-in-series-a-round-11003897',
    'text': 'Entrackr - the Series A'},
   {'url': 'https://www.bwdisrupt.com/article/etherealx-raises-20-5-mn-in-series-a-to-build-fully-reusable-medium-lift-rocket-589685',
    'text': 'BW Disrupt - vehicle class and investors'}],
  'Nothing has flown. Valuation and total-funding figures vary between outlets.'),

'Cosmoserve Space': D([
  'Flew Mission Embrace on Vikram-1 on 18-Jul-2026 - aboard India\u2019s first successful private orbital launch.',
  'The mission is recorded as a partial success: the rocket delivered the payload, and the payload did not meet all of its own objectives.'],
  [L_VIKRAM, L_VIKRAM2],
  'The partial-success characterisation covers the payload, not the launch. The launch itself succeeded.'),

'Cosmicport Space Technology': D([
  'Continued development of a reusable methane-oxygen engine and a small launcher, with no test campaign published during the year.',
  'Remained based in Thoothukudi, the district that also holds ISRO\u2019s Kulasekarapattinam small-launch spaceport.'],
  None,
  'No funding round, static fire or flight date was announced during 2026.'),

# ------------------------------------------------- the PSLV-C62 failure cohort
'Dhruva Space': D([
  'Lost five payloads when PSLV-C62 failed on 12-Jan-2026, including Polar Access-1 - the heaviest single loss of any Indian company on that flight.',
  'Raised about USD 4.2M from IAN Alpha in Jan-2026, in the same month as the failure.',
  'Became the first investment made by the SIDBI Antariksh fund in Jul-2026.',
  'Returned to flight with LEAP-2 on Transporter-18 on 02-Oct-2026, which also carried SatLeo Labs\u2019 TAPAS-1.',
  'Partnered with ICEYE on 17-Jun-2026 and with Thales Alenia Space during the year.',
  'Agreed with Infostellar of Japan to bring its 3.8 m S/X-band antenna in Hyderabad onto the StellarStation network, subject to Indian government licences.'],
  [L_C62, L_C62C, L_C62B],
  'The Infostellar arrangement was reported as pending Indian government licences; treat it as announced rather than operating.'),

'TM2 Space': D([
  'Trades as TakeMe2Space. Lost a payload in the PSLV-C62 failure on 12-Jan-2026.',
  'Raised a seed round of about USD 5M on 08-Jan-2026, four days before the failure.',
  'Flew MOI-1A on Transporter-18 on 01-Oct-2026, carrying EON Space Labs\u2019 MIRA telescope as a hosted payload - a return to flight within the same year.',
  'Positions itself around orbital compute and hosted payloads rather than selling satellites.'],
  [L_C62, L_C62C],
  'The company appears in sources as both TakeMe2Space and TM2 Space.'),

'Satleo Labs': D([
  'Flew TAPAS-1 as a payload on Dhruva Space\u2019s LEAP-2, launched on Transporter-18 on 02-Oct-2026.',
  'Works in thermal Earth observation, a band with few Indian competitors.'],
  None,
  'TAPAS-1 flew as a hosted payload, so Dhruva held the mission licences.'),

# ------------------------------------------- Earth observation and geospatial
'GalaxEye Space Solutions Pvt. Ltd.': D([
  'Launched Mission Drishti on a Falcon 9 on 03-May-2026, carrying its combined SAR and optical payload.',
  'Continued to be the only Indian company flying radar and optical sensing fused on one satellite.'],
  None,
  'On-orbit performance of the fused payload has not been independently assessed in sources found.'),

'Pixxel': D([
  'Operated the Firefly hyperspectral constellation through its first full year, having completed the six-satellite generation during 2025.',
  'Continued to be the most internationally visible Indian Earth-observation company, with a US subsidiary and customers across agriculture, mining and environmental monitoring.'],
  None,
  'No major new funding round or launch was confirmed for 2026 in sources found; the year was one of operations rather than milestones.'),

'SatSure Analytics India Pvt. Ltd. / KaleidEO': D([
  'Advanced KaleidEO, its optical satellite subsidiary, towards flight after announcing the programme in earlier years.',
  'Continued to run the analytics business that funds the hardware side - the unusual direction of travel in this sector, where most companies build the satellite first and look for the application later.'],
  None,
  'A KaleidEO launch date was not confirmed in public sources during 2026.'),

'PierSight Space': D([
  'Continued development of its maritime surveillance constellation combining SAR and AIS on one small satellite.',
  'No launch of the operational constellation was confirmed during the year.'],
  None,
  'Constellation launch dates were not confirmed in sources found for 2026.'),

'SISIR RADAR': D([
  'Closed a Series A of about USD 7M in Dec-2025, carrying into 2026 as the funding behind its L-band and P-band SAR work.',
  'Remained one of the few organisations anywhere working on airborne and spaceborne P-band radar, which penetrates foliage and dry soil where shorter wavelengths cannot.'],
  None,
  'The round closed in Dec-2025; it is recorded here because it is the capital the company spent 2026 on.'),

'SkyServe': D([
  'Continued to sell edge computing for satellites - running analysis on the spacecraft so only the answer is downlinked rather than the whole image.',
  'No new funding round or flight was confirmed in public sources during the year.'],
  None,
  'A software company\u2019s milestones are harder to date from public sources than a satellite operator\u2019s.'),

'Suhora Technologies': D([
  'Continued multi-sensor Earth-observation analytics, combining radar and optical sources it does not own.',
  'No new funding round was confirmed in public sources during 2026.'],
  None, None),

# ------------------------------------------------ satellites, platforms, AIT
'Bellatrix Aerospace': D([
  'Flew Harbinger on Transporter-16 on 30-Mar-2026.',
  'Raised a pre-Series B of about USD 20M during the year.',
  'Worked with TelePIX of South Korea on a very-low-Earth-orbit satellite.',
  'Continued to combine electric and chemical propulsion with its own orbital transfer vehicle work, which is a wider product range than most propulsion startups attempt.'],
  None, None),

'InspeCity': D([
  'Raised about Rs 100 crore in Aug-2026 - one of the larger Indian space rounds of the year.',
  'Continued work on in-orbit servicing, life extension and the propulsion that servicing requires.'],
  None,
  'A servicing demonstration mission date was not confirmed in public sources.'),

'Hex20 Labs India': D([
  'Flew KOYO on Transporter-17 on 14-Jul-2026.',
  'Signed three Vikram-1 launches with Skyroot on 06-Aug-2026, less than three weeks after Vikram-1\u2019s first flight - among the earliest commercial bookings on an Indian private rocket.'],
  [L_VIKRAM2], None),

'XDLINX Space Labs': D([
  'Continued satellite platform and payload work, which in 2026 included building for foreign customers as well as Indian ones.',
  'No new funding round was confirmed in public sources during the year.'],
  None, None),

'Azista BST Aerospace Pvt. Ltd.': D([
  'Continued as the Indo-German joint venture between Azista and Berlin Space Technologies, building satellites at volume in Ahmedabad.',
  'No new launch or funding round was confirmed in sources found for 2026.'],
  None, None),

'Ananth Technologies Pvt. Ltd.': D([
  'Progressed what is described as India\u2019s first privately owned Ka-band geostationary communications satellite, with service expected around 2028.',
  'Continued as one of the largest private AIT and satellite-integration contractors to ISRO.'],
  None,
  'The 2028 service date is the company\u2019s own and is three years out.'),

'Manastu Space Technologies': D([
  'Continued developing green hydrogen-peroxide propulsion as an alternative to hydrazine, which is toxic and increasingly restricted.',
  'No new funding round or flight was confirmed in public sources during the year.'],
  None, None),

'Aule Space': D([
  'Contracted propulsion from Dawn Aerospace of New Zealand on 09-Sep-2026.',
  'Continued work on orbital platforms and the rendezvous capability that servicing requires.'],
  None, None),

'Sanyark Space Technologies': D([
  'Continued development through 2026 without a confirmed flight or priced funding round in public sources.'],
  None, None),

'DREAM Aerospace': D([
  'Continued propulsion development through 2026.',
  'No flight test or funding round was confirmed in public sources during the year.'],
  None, None),

'Serendipity Space': D([
  'Continued development through 2026 without a confirmed flight in public sources.'],
  None, None),

'Xovian Aerospace Pvt. Ltd.': D([
  'Continued small-satellite work through 2026.',
  'No funding round or launch was confirmed in public sources during the year.'],
  None, None),

'Inbound Aerospace': D([
  'Continued work on re-entry and in-orbit manufacturing platforms, a segment with almost no Indian competition.',
  'No flight was confirmed in public sources during the year.'],
  None, None),

'Aidin Technologies Pvt Ltd': D([
  'Continued development through 2026.',
  'No funding round or flight was confirmed in public sources during the year.'],
  None, None),

'Astrome Technologies Pvt. Ltd.': D([
  'Continued its millimetre-wave backhaul and satellite terminal work.',
  'No new funding round was confirmed in public sources during 2026.'],
  None, None),

'ULOOK Technologies Private Ltd': D([
  'Raised about Rs 19 crore in Nov-2025, which is the capital it carried into 2026.'],
  None,
  'The round closed in Nov-2025, just before the period this section covers.'),

'Digantara Research and Technologies': D([
  'Continued to operate as India\u2019s most developed space-situational-awareness company, in a year when a domestic launch failure and a crowded low orbit made the case for tracking louder.'],
  None,
  'No specific 2026 milestone was confirmed in sources found.'),

'Centum Electronics Ltd.': D([
  'Won an export order of about USD 3.22M on 01-Sep-2026.',
  'Continued as a space and defence electronics supplier to both Indian and foreign primes.'],
  None, None),

'Avantel Ltd.': D([
  'Continued its partnership with Safran, alongside RF and satcom work for Indian defence and space customers.'],
  None, None),

'Astra Microwave Products Ltd.': D([
  'Continued RF and microwave payload supply to Indian space and defence programmes.'],
  None,
  'No specific 2026 milestone was confirmed in sources found.'),

'Larsen & Toubro': D([
  'Co-led the industry consortium to build PSLV, with the first industry-built vehicle expected around Mar-2027.',
  'Continued as one of the two anchor private manufacturers of Indian launch-vehicle hardware.'],
  None,
  'The Mar-2027 date is programme guidance and has moved before.'),

'VyomIC': D([
  'Continued work towards a navigation constellation described at 125 to 150 satellites.'],
  None,
  'A constellation of that size is a very large undertaking for a company at this stage; the figure is the company\u2019s own.'),

'Orbitt Space': D([
  'Continued development through 2026 without a confirmed flight or funding round in public sources.'],
  None, None),

'Kawa Space': D([
  'Continued Earth-observation and satellite-software work through 2026.'],
  None, None),

'Trishul Space': D([
  'Continued development through 2026 without a confirmed flight in public sources.'],
  None, None),

'Thrustworks Dynetics': D([
  'Continued propulsion development through 2026.'],
  None, None),

'Space Kidz India': D([
  'Continued its student-satellite and space-education programmes through 2026.'],
  None, None),
}


# The newly added companies. Their cards already carry the detail; these are
# the 2026 events specifically.
DEV26.update({

'OrbitAID Aerospace': D([
  'Lost AayulSAT, its first refuelling demonstrator, when PSLV-C62 failed on 12-Jan-2026.',
  'Restructured the programme rather than rebuilding the same satellite: a fuel-transfer test on an SSLV flight, then a docking demonstration using two roughly 70 kg satellites reported as AayulSAT-2A and 2B.',
  'Reported in Nov-2026 to be targeting a commercial refuelling mission for two operators by the end of 2027.'],
  [L_C62, {'url': 'https://thedeeptech.in/article/orbitaid-lines-up-an-sslv-flight-and-a-2027-docking-mission-to-prove-satellites-can-be-refuelled-in-orbit',
           'text': 'The DeepTech - the SSLV flight and the docking mission'}],
  'Reported docking dates conflict: Dec-2026 in a Business Standard account, Feb-2027 in an earlier DTNext report. Neither had happened at the time of writing.'),

'EON Space Labs': D([
  'Lost a payload in the PSLV-C62 failure on 12-Jan-2026.',
  'Flew the MIRA telescope on TakeMe2Space\u2019s MOI-1A, launched 01-Oct-2026 - back in orbit within the same year as the failure.'],
  [L_C62], None),

'Grahaa Space': D([
  'Flew SOLARAS on Vikram-1 on 18-Jul-2026, as a payload on India\u2019s first successful private orbital launch.',
  'Signed a multi-launch MoU with Innospace of South Korea on 21-Apr-2026.',
  'Was still seeking a first institutional round of about USD 2.5M at the end of the year.'],
  [L_VIKRAM, L_VIKRAM2],
  'The Innospace agreement is an MoU rather than a firm launch contract.'),

'Aadyah Aerospace': D([
  'Raised Rs 31.5 crore in a Series A led by Helios Holdings in Jun-2026, stated to be partly for acquiring a US company.',
  'Reported FY25 revenue of Rs 14.12 crore.',
  'Continued supplying subsystems and actuators to customers in Europe, the United States, Israel, Singapore and Australia.'],
  None,
  'No completed US acquisition has been confirmed; it was stated as a use of funds.'),

'Red Balloon Aerospace': D([
  'Flew Mission SANA on 27-May-2026.',
  'Reported more than eight missions committed by other space-technology firms.'],
  None, 'The committed-mission count is the company\u2019s own.'),

'QOSMIC': D([
  'Raised a seed round of about USD 3.33M in Jun-2026.',
  'Continued building optical ground stations, with a flight element planned for Q2 2027.'],
  None, None),

'InterCosmos': D([
  'Took an IAN Angel Fund seed investment in Apr-2026.',
  'Stated plans for North America and Europe by 2027.'],
  None, 'The funding event is essentially the whole public record for this company.'),

'Omspace Rocket and Exploration': D([
  'Flew a sounding rocket on 14-Mar-2026 under an IN-SPACe authorisation.',
  'Held a first commercial launch target of Jan-2028 for the Infinity One small launcher.'],
  None, None),

'Paras Defence and Space Technologies': D([
  'Ran an export order to Israel from Feb-2026 to Nov-2026.',
  'Continued supplying optics for space imaging payloads from its Navi Mumbai works.'],
  None, None),

'Astrobase Space Technologies': D([
  'Raised a seed round reported between USD 7M and USD 10M.',
  'Continued development of a full-flow staged-combustion methane engine, with no public test-stand campaign.'],
  None, 'The funding figure is reported as a range across sources.'),

'Astrogate Labs': D([
  'Continued development of optical inter-satellite terminals towards a stated 2027 flight.'],
  None, None),

'NIBE Space': D([
  'Continued towards flight with the optical satellite contracted from Thales Alenia Space in Feb-2025.',
  'Benefited from an unusually active year for Thales Alenia Space in India, which also partnered with Dhruva Space.'],
  None, 'No launch date was announced during the year.'),

'Vellon Space': D([
  'Was acquired by Helogen Corporation - one of the first exits by acquisition in the Indian space sector.'],
  None,
  'What the Indian entity still builds after the acquisition could not be established.'),

'Augsense Lab': D([
  'Signed an MoU with LocationMind of Japan.',
  'Continued Rydberg-atom RF receiver development, with a satellite payload stated as an aim.'],
  None, None),

'Omnipresent Robot Technologies': D([
  'Continued OmniSAR3D development under a defence innovation award.'],
  None, 'No launch date or provider has been announced for OmniSAR3D.'),

'Saankhya Labs': D([
  'Continued inside Tejas Networks, supplying S-band vessel-tracking terminals, a locomotive terminal and satellite telephony on ISRO capacity.'],
  None, 'Space revenue is not separately reported by the listed parent.'),
})


# =========================================================================
# 2027 - inference. Every entry states what it reasons from.
# =========================================================================

PRED27 = {

'Skyroot Aerospace': P([
  'A second Vikram-1 flight is the thing to watch. One success proves the design can work; a cadence proves the company is a launch provider. The HEX20 contract alone implies at least three more flights.',
  'Vikram-2, at up to 1,000 kg, has a stated 2027 first flight. First flights of second vehicles usually slip, and this one would be the heaviest privately built Indian rocket.',
  'Expect the commercial manifest to fill faster than the vehicle can fly it. Skyroot is now the only Indian private provider with a flown orbital rocket, and Agnikul has not yet reached orbit.',
  'A failure on flight two would hurt disproportionately, because the first success is currently carrying the credibility of the whole Indian private launch sector.'],
  'The 18-Jul-2026 orbital success, the three-launch HEX20 contract of 06-Aug-2026, the LatConnect60 agreement, and Skyroot\u2019s own stated 2027 target for Vikram-2.'),

'Agnikul Cosmos Pvt. Ltd.': P([
  'The orbital debut of Agnibaan is the single event that matters, and guidance already spans Q4 2026 to H1 2027. A 2027 flight is the reasonable expectation.',
  'Reaching orbit second rather than first changes the commercial story but not the engineering one: a single-piece 3D-printed engine remains a genuinely distinctive capability.',
  'The ICEYE MoU converts into a real launch contract only after an orbital success. Until then it is an option.',
  'If the flight slips past 2027, the gap to Skyroot becomes hard to close on the current funding.'],
  'Public guidance of Q4 2026 or H1 2027 for the first orbital flight, the ICEYE MoU of 01-Jul-2026, the Safran propulsion agreement, and the company\u2019s repeated past schedule slips.'),

'EtherealX (Ethereal Exploration Guild)': P([
  'The demonstration flight is stated for 2027 and should be treated as the year\u2019s test of the whole thesis. Nothing has flown yet.',
  'Expect engine test-stand milestones before any flight. A public Stallion hot fire would be the first hard evidence that the 1.2 MN figure is real.',
  'A second round is likely during 2027 if the campus and engine milestones land, because a medium-lift reusable vehicle cannot be reached on USD 25.5M.',
  'Of the dates published in this sector, a fully reusable medium-lift first flight in 2027 is among the least likely to hold.'],
  'The Jan-2026 Series A of about USD 20.5M, the stated 2027 demonstration flight, the Andhra Pradesh campus timeline, and the general pattern that first flights of new vehicle classes slip.'),

'OrbitAID Aerospace': P([
  'A docking attempt is likely in 2027. The dates on record - Dec-2026 and Feb-2027 - bracket it, and first rendezvous missions almost always take the later end.',
  'Fuel transfer in orbit, if the SSLV flight and then the AayulSAT-2A/2B pair both work, would be an Indian first and a genuine international credential.',
  'The stated end-2027 commercial mission for two operators is the ambitious part. Going from a first docking to a paid refuelling inside the same year would be fast by any country\u2019s standard.',
  'A second PSLV or SSLV failure would be close to existential, given the company already lost one demonstrator that way.'],
  'The loss of AayulSAT on PSLV-C62, the restructured SSLV and AayulSAT-2A/2B plan, reported docking dates of Dec-2026 and Feb-2027, and the Nov-2026 report of operators lined up for end-2027.'),

'Dhruva Space': P([
  'Having absorbed the heaviest single loss on PSLV-C62 and flown again within nine months, Dhruva enters 2027 as the most resilient company in the cohort. Expect further LEAP missions.',
  'The Infostellar arrangement should either clear its Indian licences and turn the Hyderabad antenna into revenue, or quietly lapse. Which one happens is a useful signal about how fast Indian ground-segment licensing moves.',
  'The ICEYE and Thales Alenia relationships point towards Dhruva acting as the Indian integration partner for foreign operators, which is a different and steadier business than selling its own satellites.',
  'A Series B is plausible, given the IAN Alpha round and the SIDBI Antariksh investment were both relatively small.'],
  'Five payloads lost on PSLV-C62, the LEAP-2 return to flight on 02-Oct-2026, the USD 4.2M IAN Alpha round, the Jul-2026 SIDBI Antariksh investment, and the ICEYE, Thales Alenia and Infostellar agreements.'),

'TM2 Space': P([
  'Having flown MOI-1A within the same year as losing a payload, expect a follow-on mission in 2027 and more hosted payloads from other Indian companies.',
  'The orbital-compute positioning will be tested by whether anyone pays for it. Running workloads in orbit is a real idea with a thin customer list.',
  'A Series A is likely, given the seed closed in Jan-2026 and a satellite has since flown.'],
  'The USD 5M seed of 08-Jan-2026, the PSLV-C62 payload loss, and the successful MOI-1A flight of 01-Oct-2026 carrying EON\u2019s MIRA telescope.'),

'Bellatrix Aerospace': P([
  'With Harbinger flown and a pre-Series B raised, 2027 should bring the orbital transfer vehicle work closer to a demonstrated last-mile delivery service.',
  'The TelePIX very-low-Earth-orbit collaboration is the more interesting thread: VLEO needs continuous propulsion to stay up, which is exactly what Bellatrix makes.',
  'Expect propulsion sales to other Indian satellite builders to grow faster than its own missions, because the domestic customer list is now large enough to sustain a supplier.'],
  'The Harbinger flight on Transporter-16 of 30-Mar-2026, the roughly USD 20M pre-Series B, and the TelePIX VLEO collaboration.'),

'InspeCity': P([
  'The Rs 100 crore raise should produce a dated servicing demonstration. Without one, the funding outpaces the evidence.',
  'India now has at least four companies planning rendezvous and docking. Consolidation or clear differentiation is more likely than all four flying.',
  'Life extension for Indian geostationary satellites is the obvious first market, because the customer is ISRO and the need is real.'],
  'The Rs 100 crore raise of Aug-2026 and the company\u2019s stated focus on in-orbit servicing and life extension.'),

'GalaxEye Space Solutions Pvt. Ltd.': P([
  'With Mission Drishti flown, 2027 is about whether fused radar-and-optical imagery sells. The technical claim is now demonstrated; the commercial one is not.',
  'Expect defence and border-monitoring interest to lead, because an all-weather sensor that also sees colour is most valuable where cloud and darkness are adversarial conditions rather than inconveniences.',
  'A follow-on satellite is likely, since a single spacecraft cannot offer revisit rates a customer can plan around.'],
  'The 03-May-2026 Falcon 9 launch of Mission Drishti and the company\u2019s combined SAR-optical payload design.'),

'Hex20 Labs India': P([
  'Three booked Vikram-1 launches make HEX20 the most committed customer of Indian private launch. Expect at least one of those to fly in 2027.',
  'Being early on a new rocket is a real risk: the three contracts are also three chances to lose a satellite on a vehicle with one flight of heritage.',
  'The KOYO flight gives it something most of this sector lacks - a spacecraft that has worked in orbit.'],
  'The KOYO flight on Transporter-17 of 14-Jul-2026 and the three-launch Skyroot agreement of 06-Aug-2026.'),

'Grahaa Space': P([
  'Flight heritage from Vikram-1 should make the institutional round easier to close than it has been. The company ended 2026 still seeking about USD 2.5M.',
  'The Innospace MoU may convert into a firm contract, which would give it launch options on two continents.',
  'Video from orbit remains the harder sell. Expect the product to narrow towards specific monitoring applications rather than general-purpose imagery.'],
  'The SOLARAS payload on Vikram-1 of 18-Jul-2026, the Innospace MoU of 21-Apr-2026, and the company\u2019s unclosed funding round.'),

'EON Space Labs': P([
  'The hosted-payload model should keep producing flights, because it does not require EON to raise satellite-scale capital.',
  'Expect more instruments on Indian platforms - TakeMe2Space, Dhruva and others now fly often enough to be a standing route to orbit.',
  'The ceiling is the business model: a payload maker captures a thin slice of a mission it does not control.'],
  'A payload lost on PSLV-C62 and the MIRA telescope flown on MOI-1A on 01-Oct-2026, both within the same year.'),

'Aadyah Aerospace': P([
  'A completed US acquisition is the thing to watch. It was stated as a use of funds in Jun-2026 and has not been confirmed.',
  'Revenue should grow from the Rs 14.12 crore FY25 base, given the existing customer spread across five foreign markets.',
  'Subsystem suppliers benefit from everyone else\u2019s launches regardless of whose rocket works, which makes this a steadier position than most on the page.'],
  'The Rs 31.5 crore Series A of Jun-2026 stated as partly for a US acquisition, FY25 revenue of Rs 14.12 crore, and existing customers in five foreign markets.'),

'Astrogate Labs': P([
  'The stated 2027 inter-satellite terminal flight is the whole company in one event. No operator buys an optical terminal without orbital heritage.',
  'If it flies and works, Astrogate becomes a supplier to a global market with very few vendors. If it slips, the window narrows, because every large constellation is specifying terminals now.'],
  'The company\u2019s own stated 2027 flight target and the fact that every major constellation now being built uses optical inter-satellite links.'),

'QOSMIC': P([
  'The Q2 2027 flight element should either happen or move. Either way the ground-station network is the capital-hungry part and will need more than the USD 3.33M seed.',
  'Expect partnerships with the optical-terminal makers - Astrogate and Olee - because neither side\u2019s product is useful without the other\u2019s.'],
  'The USD 3.33M seed of Jun-2026 and the company\u2019s stated Q2 2027 flight plan.'),

'SatSure Analytics India Pvt. Ltd. / KaleidEO': P([
  'A KaleidEO launch is the obvious 2027 milestone and has not been dated publicly.',
  'The analytics-funds-hardware model is unusual and should hold up: it means the satellite programme is not wholly dependent on the next round.',
  'Expect the agricultural and financial-services customer base to stay the revenue engine while the satellites are built.'],
  'The KaleidEO optical satellite programme and SatSure\u2019s existing analytics revenue base.'),

'Larsen & Toubro': P([
  'The first industry-built PSLV is expected around Mar-2027. If it flies, it is the most consequential Indian space event of the year after any private orbital launch - a national workhorse rocket built by industry rather than the agency.',
  'Two PSLV failures in a row, C61 in 2025 and C62 in 2026, make the handover politically harder and technically more scrutinised.'],
  'The industry PSLV consortium programme guidance of about Mar-2027, and the C61 and C62 failures.'),

'Ananth Technologies Pvt. Ltd.': P([
  'The Ka-band geostationary satellite is on a stated 2028 service date, so 2027 should show manufacturing and licensing progress rather than a launch.',
  'India\u2019s first privately owned GEO communications satellite would be a regulatory first as much as a technical one, and the orbital slot and spectrum filings are the part to watch.'],
  'The company\u2019s stated 2028 service date for a privately owned Ka-band GEO satellite.'),

'Paras Defence and Space Technologies': P([
  'Expect further export orders. The Israel order ran Feb-2026 to Nov-2026 and the optics business is the scarce capability.',
  'As more Indian companies build imaging satellites, a domestic optics supplier becomes harder to route around - the alternative is a long lead time from Europe or the United States.'],
  'The Israel export order of Feb-2026 to Nov-2026 and the small number of suppliers worldwide able to make space-grade optics.'),

'NIBE Space': P([
  'The Thales Alenia satellite should move towards launch. No date has been announced, which is itself the notable fact three years after contract.',
  'Watch whether NIBE moves from buying a satellite to building one. A listed parent has the balance sheet for it; whether it has the appetite is the question.'],
  'The Feb-2025 Thales Alenia Space contract, the absence of a launch date, and the listed parent\u2019s financing capacity.'),

'Omspace Rocket and Exploration': P([
  'The Jan-2028 commercial launch target means 2027 should be a year of vehicle testing, not flights.',
  'Having already flown a sounding rocket under authorisation puts Omspace ahead of most declared Indian small-launch companies, which have flown nothing.'],
  'The sounding-rocket flight of 14-Mar-2026 and the company\u2019s stated Jan-2028 first commercial launch.'),

'Astrobase Space Technologies': P([
  'A published full-flow staged-combustion test would be the milestone. Without one, the engine remains a stated design choice.',
  'Expect the seed round to prove insufficient. No company has reached a working full-flow engine on single-digit millions.'],
  'The reported USD 7M to USD 10M seed, the stated full-flow staged-combustion cycle, and the development history of every previous engine of that type.'),

'Vellon Space': P([
  'The open question is whether the Bengaluru entity still designs flight hardware after the Helogen acquisition. A clear statement either way would settle it.',
  'As one of the sector\u2019s first acquisitions, the terms matter to every other founder on this page - it is the first real data point on what an Indian space company is worth to a foreign buyer.'],
  'The Helogen Corporation acquisition and the absence of any public statement on what the Indian entity now does.'),

'Red Balloon Aerospace': P([
  'If the eight committed missions fly, Red Balloon becomes quiet infrastructure under several other companies on this page.',
  'A seed round is likely, since the company was reported to be preparing one and now has a flown mission.',
  'The PSLV-C62 failure strengthens the case for cheap rehearsal flights, which is the company\u2019s whole argument.'],
  'Mission SANA of 27-May-2026, the reported eight committed missions, and the reported seed preparation.'),

'Digantara Research and Technologies': P([
  'A crowded low orbit and a domestic launch failure both argue for more space-situational-awareness demand, and Digantara is the most developed Indian company in that segment.',
  'Expect defence interest to lead commercial interest, as it has everywhere else this market exists.'],
  'Digantara\u2019s established position in Indian SSA and the general growth in tracked objects and conjunction events.'),

'Manastu Space Technologies': P([
  'Regulatory pressure on hydrazine continues to build, which is the tailwind behind green propulsion generally.',
  'A flight demonstration is the missing credential. Propulsion is not bought on test-stand data alone.'],
  'The company\u2019s green hydrogen-peroxide propulsion focus and the tightening international restrictions on hydrazine.'),

'VyomIC': P([
  'A 125 to 150 satellite navigation constellation is not fundable at this company\u2019s stage. Expect the plan to narrow, or a first demonstrator to be the real 2027 goal.',
  'India\u2019s NavIC expansion creates genuine demand for navigation payload work, which is a more reachable business than an independent constellation.'],
  'The company\u2019s own stated constellation size of 125 to 150 satellites, set against its current stage and the cost of any navigation constellation.'),

'Saankhya Labs': P([
  'Direct-to-device is the obvious adjacency, and chipset design is the capability that makes it possible. A Tata balance sheet makes it attemptable.',
  'Expect the domestic terminal business - vessels, locomotives, satellite telephony on ISRO capacity - to stay regulation-driven and therefore relatively predictable.'],
  'The company\u2019s own radio chipset design capability, its existing ISRO-capacity terminal products, and Tejas Networks\u2019 ownership.'),

'Cosmoserve Space': P([
  'Having flown on Vikram-1 with a partial payload result, the obvious next step is a refly of the same objectives.',
  'Being on the first successful Indian private orbital launch is a credential that will open doors regardless of the payload outcome.'],
  'Mission Embrace on Vikram-1 of 18-Jul-2026 and its recorded partial success.'),

'Satleo Labs': P([
  'Thermal infrared has few Indian competitors and clear applications in power, water and urban heat. Expect a dedicated satellite rather than more hosted payloads if funding allows.',
  'TAPAS-1 flying as a payload on Dhruva\u2019s LEAP-2 suggests a continuing reliance on other companies\u2019 platforms in the near term.'],
  'The TAPAS-1 payload on LEAP-2, launched 02-Oct-2026, and the thinness of Indian competition in thermal EO.'),

'SISIR RADAR': P([
  'P-band SAR is a genuinely rare capability and the Series A gives it runway. A flight or airborne demonstration is the credential to watch.',
  'Foliage-penetrating radar has obvious defence applications, which is both the market and the export-control constraint.'],
  'The USD 7M Series A of Dec-2025 and the company\u2019s L-band and P-band focus.'),

'Centum Electronics Ltd.': P([
  'Export orders should continue. The Sep-2026 order was modest in size but the customer relationships behind it are the asset.',
  'As an established supplier it benefits from the whole sector\u2019s activity without carrying any single mission\u2019s risk.'],
  'The USD 3.22M export order of 01-Sep-2026 and the company\u2019s existing position with Indian and foreign primes.'),

'Augsense Lab': P([
  'A Rydberg receiver in orbit would be a world first of sorts. It is also years of work from where the company is, and no mission is manifested.',
  'The LocationMind MoU is the near-term substance; expect ground or airborne applications before any space payload.'],
  'The LocationMind MoU, the stated satellite-payload aim, and the absence of any manifest or date.'),

'QNu Labs': P([
  'Satellite QKD is strategic rather than commercial, so the customer is likely to be governmental. Expect progress to be announced rather than sold.',
  'The established ground business should continue to fund the space programme, which is the right way round.'],
  'The company\u2019s existing quantum-safe cryptography revenue and its satellite QKD payload in development, with no flight scheduled.'),

'Caliche': P([
  'Project BeyonEa needs a launch provider and a date before it is a programme. Neither exists publicly.',
  'The core biotechnology business is unaffected either way, which makes this a low-stakes experiment for the company and a low-confidence entry on this page.'],
  'The IN-SPACe MoU and named Blue Origin partnership, against the absence of a launch provider or date.'),

'Vihaan SpaceTech': P([
  'The Kharkiv Aviation Institute laboratory is the asset worth watching, and the most fragile. War determines whether it continues.',
  'Expect the published product list - launcher, sounding rocket, Hall thrusters, bi-propellant engines - to narrow. No company at this stage delivers four product lines.'],
  'The joint laboratory with Kharkiv Aviation Institute, the breadth of the published product list, and the absence of any funding or test campaign.'),
}


# =========================================================================
# The long tail.
#
# Roughly half the roster came from a printed volume and a conference
# DataWall, and a good number of those companies - geospatial consultancies,
# agri-analytics firms, single-product hardware shops - generate no press
# coverage at all.  Writing a confident 2026 record for them would be
# invention, and dropping the section would read as an oversight.
#
# So the fallback says exactly what is true: nothing could be verified.  And
# rather than fabricate a company-specific forecast, the outlook gives a
# SECTOR-level read, labelled as one.  A sector read is a real and useful
# thing to say about a company whose own record is thin; a made-up
# company-specific prediction is not.
# =========================================================================

NO_NEWS = (
    'No 2026 development could be verified from public reporting. That is a '
    'statement about what is published rather than about whether the company '
    'is working: much of this sector trades steadily without ever appearing '
    'in the press, and several of these firms sell to a handful of customers '
    'who do not announce their suppliers.')

SECTOR_27 = {
 'launch': ([
   'The field splits in 2027. Skyroot has flown and Agnikul is close; everyone else has to show a static fire or a hop to stay credible, and several will not.',
   'Expect consolidation or quiet attrition among the declared small-launch companies. India has far more of them than it has demand for.',
   'Two consecutive PSLV failures raise the value of any alternative route to orbit, including small launchers that would otherwise be uncompetitive.'],
   'A sector-level read, not a company-specific forecast - the public record for this company is too thin to support one. It reasons from Vikram-1 reaching orbit on 18-Jul-2026, Agnikul\u2019s pending debut, and the PSLV-C61 and C62 failures.'),
 'eo': ([
   'Indian Earth observation now has more satellites than customers. 2027 should be the year the distinction between operators with paying users and operators with imagery becomes visible.',
   'Geospatial analytics firms that do not own satellites are better placed than they look: data is getting cheaper and the margin is moving to the application layer.',
   'Expect government and defence procurement to remain the anchor demand, with agriculture and insurance the plausible commercial second.'],
   'A sector-level read, not a company-specific forecast - the public record for this company is too thin to support one. It reasons from the number of Indian EO constellations now funded against the size of the domestic commercial market.'),
 'sat': ([
   'Satellite builders and subsystem suppliers benefit from every launch regardless of whose rocket flies, which makes 2027 structurally favourable for them.',
   'The PSLV-C62 failure will push operators towards spreading missions across providers, which helps anyone selling platforms rather than launches.',
   'Expect the servicing and in-orbit manufacturing companies to need dated demonstration missions, because funding has moved ahead of flight evidence across that segment.'],
   'A sector-level read, not a company-specific forecast - the public record for this company is too thin to support one. It reasons from the growth in Indian satellite missions and the loss of sixteen satellites on PSLV-C62.'),
 'rf': ([
   'Optical inter-satellite links and direct-to-device are the two growth lines, and both now have Indian entrants.',
   'Component and terminal suppliers carry export-control exposure rather than spectrum exposure, which is a quieter risk and a harder one to resolve quickly.',
   'Expect domestic demand from NavIC expansion and defence satcom to stay the reliable floor under this segment.'],
   'A sector-level read, not a company-specific forecast - the public record for this company is too thin to support one. It reasons from the shift of large constellations to laser links and from Indian defence and NavIC procurement.'),
 'heavy': ([
   'The industry-built PSLV expected around Mar-2027 is the segment\u2019s defining event: it would move a national launch vehicle from agency to industry.',
   'Established engineering firms are the steadiest part of this sector, because their space work sits inside larger order books that do not depend on any one mission.',
   'Expect supply-chain capacity rather than demand to be the constraint, as it has been since the sector opened.'],
   'A sector-level read, not a company-specific forecast - the public record for this company is too thin to support one. It reasons from the industry PSLV programme guidance of about Mar-2027 and the structure of these firms\u2019 order books.'),
 'ssa': ([
   'More objects, more conjunctions and a domestic launch failure all argue for growth in tracking and risk analytics through 2027.',
   'Defence demand will lead commercial demand, as it has in every other market where space-situational awareness exists as a business.',
   'Expect Indian operators to start buying conjunction services rather than relying solely on free American data, which is the shift this segment needs.'],
   'A sector-level read, not a company-specific forecast - the public record for this company is too thin to support one. It reasons from the growth in tracked objects and from the PSLV-C62 debris and loss event.'),
}


# Second pass: companies that had a 2026 record above but were falling through
# to the sector-level outlook. A company with enough public record to say what
# it did deserves better than a sector read.
PRED27.update({

'Pixxel': P([
  'With the Firefly generation complete, 2027 is about utilisation rather than launches: how much of the constellation\u2019s capacity is actually sold.',
  'Expect the next generation to be announced. Hyperspectral sensors improve quickly and a six-satellite fleet ages fast against competitors.',
  'The US subsidiary positions Pixxel for American government contracts, which is where most hyperspectral money is. That is also where the competition is hardest.',
  'A large round or a strategic investor is plausible, because constellation replacement cannot be funded from imagery revenue at this scale.'],
  'The completed six-satellite Firefly generation, the US subsidiary, and the replacement economics of any imaging constellation.'),

'PierSight Space': P([
  'The operational constellation needs to start launching. Maritime surveillance is a revisit-rate business and a handful of satellites cannot offer one.',
  'Combining SAR and AIS on one small satellite is the differentiator: it lets the same spacecraft see a vessel and hear whether it is declaring itself, which is how dark-fleet detection works.',
  'Expect Indian coastal and naval interest to lead, given the length of the coastline and the volume of traffic through the Arabian Sea.'],
  'The company\u2019s combined SAR and AIS payload design and the absence of a launched operational constellation.'),

'SkyServe': P([
  'Edge compute on satellites becomes more valuable as constellations grow and downlink stays scarce. The argument gets stronger each year without the company having to do anything.',
  'Expect partnerships with satellite builders rather than its own spacecraft - the software has to ride on somebody\u2019s hardware.',
  'A software company in this sector is hard to value publicly, which is why its milestones are so thinly reported.'],
  'The company\u2019s on-orbit edge-computing product and the structural scarcity of downlink bandwidth as constellations grow.'),

'XDLINX Space Labs': P([
  'Platform builders serving foreign customers are the quiet beneficiaries of India\u2019s cost position. Expect that export orientation to continue.',
  'A funding round is plausible given the absence of one in 2026 and the capital intensity of satellite manufacturing.'],
  'The company\u2019s satellite platform and payload work for both Indian and foreign customers.'),

'Azista BST Aerospace Pvt. Ltd.': P([
  'The Indo-German joint venture structure gives it European design heritage and Indian manufacturing cost, which is the combination the whole sector keeps trying to assemble.',
  'Expect volume manufacturing to be the pitch rather than any single mission, since that is what the Berlin Space Technologies relationship is for.'],
  'The Azista and Berlin Space Technologies joint venture structure and its Ahmedabad manufacturing base.'),

'Astrome Technologies Pvt. Ltd.': P([
  'Millimetre-wave backhaul has a terrestrial market that does not depend on anything reaching orbit, which is a useful hedge.',
  'The satellite ambition needs funding that has not been announced. Expect the terrestrial product to carry the company through 2027.'],
  'The company\u2019s dual terrestrial and satellite product lines and the absence of a 2026 funding round.'),

'Aule Space': P([
  'The Dawn Aerospace propulsion contract means the platform work can proceed without solving propulsion in-house - a sensible narrowing for a young company.',
  'Rendezvous capability puts Aule in the same crowded Indian servicing field as OrbitAID, InspeCity and Cosmoserve. Differentiation matters more than capability here.'],
  'The Dawn Aerospace propulsion contract of 09-Sep-2026 and the company\u2019s platform and rendezvous focus.'),

'Suhora Technologies': P([
  'Analytics firms that buy rather than build imagery get cheaper inputs every year. That is a structurally improving position.',
  'Expect the value to sit in the applications - flood, subsidence, infrastructure monitoring - rather than in the data handling.'],
  'The company\u2019s multi-sensor analytics model, which uses radar and optical sources it does not own.'),

'Inbound Aerospace': P([
  'Re-entry and in-orbit manufacturing has almost no Indian competition, which is either a moat or a sign the market is not there yet.',
  'A first flight is the milestone. Re-entry capability cannot be demonstrated any other way.'],
  'The company\u2019s re-entry and in-orbit manufacturing focus and the absence of any flight.'),

'ULOOK Technologies Private Ltd': P([
  'The Rs 19 crore raised in Nov-2025 should start showing as product during 2027, or the question of what it bought becomes fair.'],
  'The Rs 19 crore round of Nov-2025 and the absence of a confirmed 2026 milestone.'),

'Avantel Ltd.': P([
  'The Safran partnership is the thread to watch; foreign primes partnering Indian RF suppliers is how capability actually transfers.',
  'Defence satcom demand should stay the reliable base.'],
  'The Safran partnership and the company\u2019s established defence RF and satcom business.'),

'Astra Microwave Products Ltd.': P([
  'An established RF supplier benefits from NavIC expansion and defence satcom procurement without carrying mission risk.',
  'Expect steady order-book growth rather than any single announcement.'],
  'The company\u2019s established position supplying RF and microwave payloads to Indian space and defence programmes.'),

'Tata Advanced Systems Ltd.': P([
  'Satellite assembly at industrial scale is the capability India most visibly lacks, and a Tata-scale integrator is the plausible answer to it.',
  'Expect the defence and government order book to lead, as it does across this company\u2019s other lines.'],
  'The company\u2019s satellite integration and aerospace manufacturing capacity and its defence customer base.'),

'MTAR Technologies Ltd.': P([
  'Launch-vehicle hardware demand rises with every new Indian rocket programme, private and public, and MTAR supplies across them.',
  'The industry PSLV programme expected around Mar-2027 should be visible in its order book before it is visible on a pad.'],
  'The company\u2019s precision launch-vehicle hardware business and the industry PSLV programme timeline.'),

'Walchandnagar Industries Ltd.': P([
  'Solid-motor segment work for Indian launch vehicles is a long-standing business that grows with launch cadence rather than with any new product.'],
  'The company\u2019s established launch-vehicle propulsion hardware work.'),

'Data Patterns (India) Ltd.': P([
  'Space electronics and avionics sit inside a defence business with a strong order book, which makes this one of the steadier positions on the page.'],
  'The company\u2019s space electronics and avionics lines within a larger defence business.'),

'Alpha Design Technologies Pvt. Ltd.': P([
  'Satellite AIT work for ISRO continues regardless of which private rockets fly, which insulates it from the launch sector\u2019s volatility.'],
  'The company\u2019s satellite assembly, integration and testing work for ISRO.'),

'Sanyark Space Technologies': P([
  'A confirmed flight or a priced round is what 2027 needs to produce. Neither appeared in 2026.'],
  'The absence of any confirmed flight or priced funding round through 2026.'),

'DREAM Aerospace': P([
  'A published hot-fire test is the credential this company needs. Propulsion development without public test data is hard to assess from outside.'],
  'Continued propulsion development with no flight test or funding round confirmed in 2026.'),

'Serendipity Space': P([
  'A first mission or a funding announcement would move this entry from a name to a profile. Neither has happened.'],
  'The absence of any confirmed flight or funding through 2026.'),

'Xovian Aerospace Pvt. Ltd.': P([
  'Small-satellite builders now have a domestic launch option that works, which lowers one barrier. Funding remains the other.'],
  'The company\u2019s small-satellite work and the absence of a 2026 funding round or launch.'),

'Aidin Technologies Pvt Ltd': P([
  'Nothing in the 2026 record indicates direction. A funding round or a first product announcement is what would change that.'],
  'The absence of any confirmed 2026 development.'),

'Orbitt Space': P([
  'Needs a dated milestone. The company has been in sector listings for some time without a confirmed flight or round.'],
  'The absence of any confirmed flight or funding round through 2026.'),

'Kawa Space': P([
  'Earth-observation software without owned satellites is a reasonable position as imagery gets cheaper, but it needs named customers to be assessable.'],
  'The company\u2019s Earth-observation and satellite-software focus and the thinness of its public record.'),

'Trishul Space': P([
  'A first test or a funding announcement is what 2027 needs to produce.'],
  'The absence of any confirmed development through 2026.'),

'Thrustworks Dynetics': P([
  'Propulsion suppliers benefit from the number of Indian launch and satellite programmes now active, but a published test campaign is the entry ticket.'],
  'Continued propulsion development with nothing confirmed publicly in 2026.'),

'Space Kidz India': P([
  'Student satellite programmes continue and are now easier to fly, with POEM, Indian private launchers and rideshares all available.',
  'Its real output is people rather than spacecraft, which is not measurable in a year.'],
  'The organisation\u2019s continuing student-satellite and education programmes and the increased number of routes to orbit.'),

'Cosmicport Space Technology': P([
  'A static fire of the methane-oxygen engine would be the first hard evidence. None has been published.',
  'Proximity to the Kulasekarapattinam spaceport is a genuine long-term advantage if the vehicle ever exists.'],
  'The company\u2019s reusable methane-oxygen engine development and its location next to ISRO\u2019s new small-launch spaceport.'),

'Manastu Space Technologies': P([
  'Regulatory pressure on hydrazine continues to build, which is the tailwind behind green propulsion generally.',
  'A flight demonstration is the missing credential. Propulsion is not bought on test-stand data alone.'],
  'The company\u2019s green hydrogen-peroxide propulsion focus and tightening international restrictions on hydrazine.'),
})

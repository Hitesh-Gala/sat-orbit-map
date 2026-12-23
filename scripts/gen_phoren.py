# -*- coding: utf-8 -*-
"""Build data/phoren.json - the foreign companies, on the same terms as Indi-Space.

"Phoren" is the Indian-English rendering of "foreign", and the page is named
for the attitude it is written against: the habit of treating anything from
abroad as automatically the better article. The point of the page is the
opposite - the same segmentation and the same prose as Indi-Space, so the two
can be read side by side without the foreign companies getting either an
inflated or a discounted account.

Roster, in three parts:

  1. All 138 global reference companies already in data/analogues.json, which
     the Analogues page uses to pair Indian firms with international ones.
     Their id, name, country, category, focus and URL are reused verbatim so
     the two pages cannot drift apart.

  2. MAJOR - large companies the analogues set never needed because no Indian
     firm is a credible analogue for them: the primes, the big operators, the
     national launch providers.

  3. INDIA - the part the brief singled out. A number of foreign space
     companies now have Indian offices, joint ventures or partnerships, and
     where that is the case the page explains it at length rather than noting
     it. COMSPOC and ICEYE are the worked examples.

The India material is held in INDIA_PRESENCE, keyed by company id, and is
rendered as its own section in the card.
"""
import io, os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def S(n, url, text):
    return {'n': str(n), 'url': url, 'text': text}


# =========================================================================
# The Indian footprint of foreign space companies.
#
# `depth` is 'deep' where there is a registered Indian entity, a joint
# venture or a signed commercial agreement, and 'light' where the link is a
# launch contract, an MoU or a customer relationship. The distinction matters:
# an Indian office that employs engineers is a different fact from a company
# that once bought an Indian launch.
# =========================================================================

INDIA_PRESENCE = {

'comspoc': {
  'depth': 'deep',
  'headline': 'A joint venture with Samkalpa Systems, putting commercial conjunction analysis into Indian hands.',
  'paras': [
    'COMSPOC is the American company behind the commercial side of space-situational awareness: it grew out of Analytical Graphics, the firm that wrote STK, and its business is telling satellite operators where everything else is and whether any of it is going to hit them. That is a capability India has needed for some time and has not had commercially - Indian operators have largely relied on the free conjunction warnings issued by the United States Space Force, which is a dependency that becomes uncomfortable the moment the two countries disagree about anything.',
    'The Indian route in is a joint venture with Samkalpa Systems, which already appears on the Indi-Space roster. A joint venture rather than a sales office is the significant part: it implies transferred method, not just resold output. For a country that has just lost sixteen satellites on one launch and is filling low orbit with constellations from a dozen domestic companies, an indigenous ability to compute conjunctions is closer to infrastructure than to a product.',
    'What it does not resolve is the sensor problem. Conjunction analysis is only as good as the observations behind it, and COMSPOC\u2019s strength has historically been in fusing data - including commercial optical and radar networks - rather than owning the telescopes. Whether the Indian venture gets access to the same observation base, or has to build one, is the question that decides how much of the capability actually lands in India.'],
},

'iceye': {
  'depth': 'deep',
  'headline': 'ICEYE India in New Delhi, with an Agnikul MoU, a Dhruva Space partnership and a domestic manufacturing ambition.',
  'paras': [
    'ICEYE is the Finnish company that made small synthetic-aperture radar satellites work commercially, and it now operates the largest SAR constellation in the world. SAR sees through cloud and at night, which is why it dominates disaster response, maritime surveillance and - since 2022 - battlefield reconnaissance. India is one of its most deliberate international expansions.',
    'The Indian footprint has three visible strands. First, a registered Indian entity, ICEYE India, based in New Delhi. Second, an MoU with Agnikul Cosmos signed on 01-Jul-2026, which gives ICEYE an Indian launch option and gives Agnikul an anchor international customer for a rocket that has not yet flown - each side is buying optionality on the other. Third, a partnership with Dhruva Space announced on 17-Jun-2026, which points at Indian manufacturing and integration rather than only launch.',
    'Taken together these are the moves of a company preparing to build in India rather than sell to it. The commercial logic is straightforward: India is simultaneously a large defence market that strongly prefers domestic content, a cheap place to manufacture satellites, and a country with launch capacity that is about to become competitive. The strategic logic is that a Finnish company with a constellation this useful has every reason to diversify its manufacturing and launch dependencies away from a single continent.',
    'The constraint is regulatory. Foreign direct investment in Indian satellite operations has been liberalised but remains supervised, and a SAR constellation is dual-use by definition. How much of ICEYE\u2019s actual capability ends up inside the Indian entity - as opposed to the Indian entity being a sales and integration front - is not yet established in public.'],
},

'synspective': {
  'depth': 'deep',
  'headline': 'A Japanese SAR operator with an Indian engineering presence and a Bengaluru recruitment base.',
  'paras': [
    'Synspective builds and operates small SAR satellites from Japan, in the same commercial segment as ICEYE though with a smaller constellation and a stronger emphasis on the analytics layer - ground subsidence, infrastructure deformation, disaster assessment.',
    'Its Indian presence is an engineering one rather than a market-entry one. India is an unusually efficient place to hire the software and signal-processing talent that SAR analytics consumes, and that - rather than selling imagery to Indian customers - appears to be the main draw.',
    'It is worth naming the pattern, because it recurs across this page: for several foreign space companies, India is first a place to employ engineers and only later a place to sell. That is a different relationship from the one the Indian sector usually imagines itself to be in.'],
},

'astroscale': {
  'depth': 'light',
  'headline': 'No Indian entity, but the closest international analogue to India\u2019s cluster of servicing startups.',
  'paras': [
    'Astroscale is the Japanese-founded debris-removal and servicing company with operations in the UK, the US, France and Israel, and it is the company every Indian servicing startup is implicitly compared to. It has flown actual rendezvous missions - ELSA-d and ADRAS-J - which is a credential none of the Indian servicing companies yet holds.',
    'There is no Indian subsidiary. The relevance to this page is as a benchmark: OrbitAID, InspeCity, Aule Space and Cosmoserve are all attempting things Astroscale has already partly demonstrated, usually on much smaller budgets. Reading the Indian servicing cohort without Astroscale in view makes their timelines look more plausible than they are.'],
},

'infostellar': {
  'depth': 'deep',
  'headline': 'Bringing a Dhruva Space antenna in Hyderabad onto the StellarStation ground network.',
  'paras': [
    'Infostellar runs StellarStation, a Japanese ground-station-sharing network: antenna owners sell their spare pass time, satellite operators buy contacts without building their own ground segment. It is the Airbnb model applied to a very capital-intensive piece of space infrastructure.',
    'The Indian link is specific and commercially real. Infostellar agreed to onboard Dhruva Space\u2019s 3.8 m S-band and X-band antenna in Hyderabad onto StellarStation, which would make Indian ground capacity sellable to international operators and give Indian operators access to the rest of the network in return. The arrangement was reported as pending Indian government licences.',
    'That licensing caveat is the whole story in miniature. Ground stations are where Indian space regulation is least settled: an antenna that talks to foreign satellites raises questions about spectrum, data handling and jurisdiction that the current framework answers slowly. Whether this deal completes is a useful public indicator of how quickly that is changing.'],
},

'antaris': {
  'depth': 'deep',
  'headline': 'Antaris Space \u2013 India: a software-defined satellite company with a substantial Indian engineering base.',
  'paras': [
    'Antaris sells a software platform - TrueTwin - for designing, simulating and operating satellites, with the argument that most of what makes a spacecraft programme slow is integration work that ought to be automated. Its best-known demonstration, JANUS-1, was built in partnership with Indian manufacturers and flown in 2023.',
    'The Indian presence is not incidental to the company; it is close to central. Antaris Space \u2013 India carries a significant share of the engineering, and the JANUS-1 build drew on XDLINX and Ananth Technologies. This is one of the clearest cases on the page of a foreign company whose product exists partly because Indian engineering made it affordable to build.',
    'For the Indian sector the interesting question is what it captured. Supplying the build for a demonstrator is valuable; owning the platform that the rest of the industry then standardises on is far more so, and that part sits with the American parent.'],
},

'spacemachines': {
  'depth': 'deep',
  'headline': 'An Australian orbital-servicing company with an Indian team and an India-Australia mission.',
  'paras': [
    'Space Machines Company builds Optimus, an orbital servicing vehicle, and flew its first in 2024. Its second mission has been framed explicitly as an India-Australia space partnership, with launch on an Indian vehicle.',
    'It has an Indian engineering presence in Bengaluru. The arrangement is unusually symmetric by the standards of this page: Australia supplies the spacecraft design and the company, India supplies launch and a share of the engineering, and both governments get to describe it as bilateral space cooperation.',
    'It is also a reminder that India\u2019s launch cost advantage attracts foreign spacecraft companies before it attracts foreign satellite operators. The rocket is the easiest part of the Indian offer to buy.'],
},

'latconnect60': {
  'depth': 'light',
  'headline': 'An Australian Earth-observation operator that chose an Indian private rocket.',
  'paras': [
    'LatConnect60 is a Perth-based Earth-observation company working on high-resolution and hyperspectral imaging with an emphasis on emissions monitoring. It holds a launch agreement with Skyroot for an Earth-observation satellite.',
    'The significance is less about LatConnect60 than about what it signals: a foreign operator booking an Indian private launch vehicle is exactly the export business the Indian launch sector was opened up to create. Skyroot reaching orbit on 18-Jul-2026 turned that booking from a bet into a service.'],
},

'astspacemobile': {
  'depth': 'light',
  'headline': 'Direct-to-device from orbit, with Indian spectrum and partnership interest.',
  'paras': [
    'AST SpaceMobile is building very large phased-array satellites intended to connect ordinary unmodified smartphones directly, without a terminal. If it works at scale it changes what a mobile network is.',
    'India matters to it as a market rather than as a manufacturing base: a country with enormous rural coverage gaps and a vast subscriber base is the single most valuable place direct-to-device could land. The obstacles are regulatory - spectrum allocation for satellite direct-to-device in India has been contested between satellite and terrestrial operators - rather than technical.',
    'This is the inverse of the ICEYE pattern. ICEYE wants to build in India; AST wants to sell to it.'],
},

'thalesalenia': {
  'depth': 'deep',
  'headline': 'Supplying satellites and partnerships to Indian companies rather than competing with them.',
  'paras': [
    'Thales Alenia Space, the Franco-Italian prime, had an unusually visible year in India in 2026. It contracted an optical Earth-observation satellite to NIBE Space in Feb-2025, and during 2026 partnered with Dhruva Space.',
    'The model is worth naming precisely: a European prime selling turnkey satellites to Indian companies that then operate them. It transfers a capability - the Indian company gets a working spacecraft and the operational experience of running it - without transferring the ability to build one. Whether that is a stepping stone or a substitute for indigenous development depends entirely on what the Indian buyer does next.',
    'For a country with an explicit self-reliance policy in space, this is the most interesting and least discussed form of foreign participation: not competition, but supply.'],
},

'safran': {
  'depth': 'deep',
  'headline': 'Propulsion agreements with Agnikul and a long-running partnership with Avantel.',
  'paras': [
    'Safran Electronics & Defense has two distinct Indian threads. On the space side it holds an agreement with Agnikul Cosmos covering propulsion. On the RF and avionics side it has a long-running partnership with Avantel.',
    'French aerospace has engaged with India more consistently than most, partly through the defence relationship and partly because France has historically been readier than other suppliers to transfer technology rather than only sell product. The Agnikul arrangement sits in that tradition.'],
},

'dawn': {
  'depth': 'light',
  'headline': 'Supplying propulsion to Aule Space.',
  'paras': [
    'Dawn Aerospace, split between New Zealand and the Netherlands, makes green satellite propulsion and separately flies a rocket-powered aircraft. Its Indian link is a propulsion contract with Aule Space dated 09-Sep-2026.',
    'That an Indian company buying propulsion goes to New Zealand rather than to one of the several Indian propulsion startups is worth sitting with. It suggests the domestic propulsion sector is not yet reliably deliverable, which is a sharper assessment of it than anything on the Indi-Space page says directly.'],
},

'ksat': {
  'depth': 'light',
  'headline': 'The default ground network for Indian operators that have not built their own.',
  'paras': [
    'Kongsberg Satellite Services runs the largest commercial ground-station network in the world, anchored at Svalbard and Troll - sites chosen because a polar-orbiting satellite passes over them on nearly every revolution.',
    'Most Indian Earth-observation startups use KSAT or a comparable network rather than building ground segments, which means Indian imagery frequently reaches its Indian customers via Norwegian antennas. The Dhruva-Infostellar arrangement is the first visible attempt to put Indian ground capacity into that same international market rather than only buying from it.'],
},

'novaspace': {
  'depth': 'deep',
  'headline': 'A French space consultancy that opened an India office in Nov-2025.',
  'paras': [
    'Novaspace is the merged Euroconsult and SpaceTec Partners - the firm whose market forecasts much of this industry quotes. It announced an India office on 18-Nov-2025.',
    'A consultancy opening an office is a weak signal about the consultancy and a strong one about the market: these firms follow fee income, and fee income follows deal flow. It belongs on this page as evidence that the Indian sector has become large enough to analyse professionally, which was not true five years ago.'],
},

'spacex': {
  'depth': 'light',
  'headline': 'The launch provider for a large share of Indian private satellites - and a competitor to Indian launch.',
  'paras': [
    'SpaceX is on this page in an awkward dual role. Its Transporter rideshare missions carried a substantial share of the Indian private satellites that reached orbit in 2026 - Dhruva\u2019s LEAP-2 and TakeMe2Space\u2019s MOI-1A on Transporter-18, HEX20\u2019s KOYO on Transporter-17, Bellatrix\u2019s Harbinger on Transporter-16, GalaxEye\u2019s Mission Drishti on a dedicated Falcon 9.',
    'At the same time, Transporter pricing is the benchmark every Indian small launcher has to beat, and it is the reason the economics of small launch are difficult everywhere. The Indian sector\u2019s most important customer and its hardest competitor are the same company.',
    'Starlink\u2019s Indian market entry is a separate and more politically contested matter, and it has moved slowly through spectrum and security review.'],
},
}


# =========================================================================
# MAJOR - companies the analogues set never needed, because no Indian firm is
# a credible analogue for them. Without these the page would be a list of
# mid-sized specialists with the actual giants missing.
# id, name, country, cat, focus, url
# =========================================================================

MAJOR = [
 ('airbusds', 'Airbus Defence and Space', 'Europe', 'heavy',
  'Satellites, launchers, Earth observation and the European side of almost every major civil space programme',
  'https://www.airbus.com/en/products-services/space'),
 ('boeingspace', 'Boeing Space', 'USA', 'heavy',
  'Communications satellites, Starliner, SLS core stages and defence space systems',
  'https://www.boeing.com/space'),
 ('lockheedspace', 'Lockheed Martin Space', 'USA', 'heavy',
  'Military and scientific spacecraft, Orion, GPS satellites and missile warning',
  'https://www.lockheedmartin.com/en-us/capabilities/space.html'),
 ('northropspace', 'Northrop Grumman Space Systems', 'USA', 'heavy',
  'Solid rocket motors, Cygnus, national-security spacecraft and the James Webb bus',
  'https://www.northropgrumman.com/space'),
 ('arianespace', 'Arianespace', 'France', 'launch',
  'European commercial launch services on Ariane 6 and Vega C',
  'https://www.arianespace.com/'),
 ('ula', 'United Launch Alliance', 'USA', 'launch',
  'Vulcan Centaur and Atlas V, flying most US national-security payloads',
  'https://www.ulalaunch.com/'),
 ('mhi', 'Mitsubishi Heavy Industries', 'Japan', 'launch',
  'The H3 and H-IIA launch vehicles and Japanese space infrastructure',
  'https://www.mhi.com/products/space/'),
 ('avio', 'Avio', 'Italy', 'launch',
  'Vega C, solid rocket motors and the propulsion behind European launch',
  'https://www.avio.com/'),
 ('pldspace', 'PLD Space', 'Spain', 'launch',
  'Miura 1 and Miura 5, Spain\u2019s entry into small commercial launch',
  'https://pldspace.com/'),
 ('ispacejp', 'ispace', 'Japan', 'sat',
  'Commercial lunar landers and payload delivery to the Moon',
  'https://ispace-inc.com/'),
 ('ses', 'SES', 'Luxembourg', 'rf',
  'Geostationary and medium-orbit communications, including the O3b MEO fleet',
  'https://www.ses.com/'),
 ('intelsat', 'Intelsat', 'Luxembourg / USA', 'rf',
  'One of the oldest commercial satellite operators, now merging into SES',
  'https://www.intelsat.com/'),
 ('eutelsat', 'Eutelsat Group (OneWeb)', 'France / UK', 'rf',
  'Geostationary broadcast capacity combined with the OneWeb low-orbit constellation',
  'https://www.eutelsat.com/'),
 ('iridium', 'Iridium Communications', 'USA', 'rf',
  'A 66-satellite crosslinked constellation providing global voice, data and safety services',
  'https://www.iridium.com/'),
 ('telesat', 'Telesat', 'Canada', 'rf',
  'Geostationary capacity and the Lightspeed low-orbit broadband constellation',
  'https://www.telesat.com/'),
 ('globalstar', 'Globalstar', 'USA', 'rf',
  'Low-orbit satellite connectivity, including emergency messaging for consumer handsets',
  'https://www.globalstar.com/'),
 ('spire', 'Spire Global', 'USA', 'eo',
  'A large nanosatellite constellation for weather, maritime and aviation data',
  'https://spire.com/'),
 ('muonspace', 'Muon Space', 'USA', 'eo',
  'Custom-built Earth-observation constellations delivered as a service',
  'https://www.muonspace.com/'),
 ('k2space', 'K2 Space', 'USA', 'sat',
  'Very large, low-cost satellite buses designed around cheap heavy launch',
  'https://www.k2space.com/'),
 ('impulse', 'Impulse Space', 'USA', 'sat',
  'Orbital transfer vehicles for last-mile delivery and rapid orbit change',
  'https://www.impulsespace.com/'),
 ('vast', 'Vast', 'USA', 'sat',
  'Commercial space stations, starting with Haven-1',
  'https://www.vastspace.com/'),
 ('axiom', 'Axiom Space', 'USA', 'sat',
  'Commercial ISS missions and a planned commercial station, plus next-generation spacesuits',
  'https://www.axiomspace.com/'),
 ('york', 'York Space Systems', 'USA', 'sat',
  'Standardised satellite buses produced at volume for defence constellations',
  'https://www.yorkspacesystems.com/'),
 ('loft', 'Loft Orbital', 'USA / France', 'sat',
  'Hosted payloads on standardised satellites - space infrastructure as a service',
  'https://www.loftorbital.com/'),
 ('comspoc', 'COMSPOC', 'USA', 'ssa',
  'Commercial space-situational awareness, conjunction assessment and the STK lineage',
  'https://comspoc.com/'),
 ('antaris', 'Antaris', 'USA / India', 'sat',
  'Software-defined satellite design, simulation and operations',
  'https://www.antaris.space/'),
 ('spacemachines', 'Space Machines Company', 'Australia', 'sat',
  'The Optimus orbital servicing vehicle and in-space logistics',
  'https://spacemachines.com.au/'),
 ('latconnect60', 'LatConnect60', 'Australia', 'eo',
  'High-resolution and hyperspectral Earth observation with an emissions focus',
  'https://latconnect60.com/'),
 ('infostellar', 'Infostellar', 'Japan', 'rf',
  'StellarStation, a ground-station sharing network',
  'https://www.infostellar.net/'),
 ('novaspace', 'Novaspace', 'France', 'ssa',
  'Space market analysis and consulting, formed from Euroconsult and SpaceTec Partners',
  'https://nova.space/'),
 ('axelspace', 'Axelspace', 'Japan', 'eo',
  'The GRUS microsatellite Earth-observation constellation',
  'https://www.axelspace.com/'),
 ('arkedge', 'ArkEdge Space', 'Japan', 'sat',
  'Cubesat buses, lunar navigation and constellation infrastructure',
  'https://arkedgespace.com/'),
 ('telepix', 'TelePIX', 'South Korea', 'eo',
  'Earth-observation payloads and on-board AI processing',
  'https://www.telepix.net/'),
 ('innospace', 'Innospace', 'South Korea', 'launch',
  'The HANBIT family of hybrid-propulsion small launch vehicles',
  'https://www.innospc.com/'),
 ('maiaspace', 'MaiaSpace', 'France', 'launch',
  'A partly reusable small launcher, backed by ArianeGroup',
  'https://www.maia-space.com/'),
 ('hyimpulse', 'HyImpulse', 'Germany', 'launch',
  'Hybrid paraffin-oxygen small launch vehicles',
  'https://www.hyimpulse.de/'),
 ('turion', 'Turion Space', 'USA', 'ssa',
  'In-orbit imaging of other satellites and debris characterisation',
  'https://turionspace.com/'),
 ('sidus', 'Sidus Space', 'USA', 'sat',
  'Small satellites and space-qualified hardware manufacturing',
  'https://sidusspace.com/'),
 ('orbitalparadigm', 'Orbital Paradigm', 'Spain', 'sat',
  'Re-entry capsules; its KID prototype survived the PSLV-C62 launch failure',
  'https://orbitalparadigm.com/'),
 ('dcubed', 'DcubeD', 'Germany', 'sat',
  'Deployable structures and release actuators for small satellites',
  'https://dcubed.space/'),
 ('helogen', 'Helogen Corporation', 'USA', 'sat',
  'Acquirer of India\u2019s Vellon Space; microgravity and in-orbit platforms',
  ''),
 ('locationmind', 'LocationMind', 'Japan', 'eo',
  'Location intelligence and spatial analytics, with an MoU with India\u2019s Augsense Lab',
  'https://locationmind.com/'),
]


def Dos(hook, story, snapshot=None, ach=None, dev=None, pred=None, basis=None):
    d = {'hook': hook, 'story': story}
    if snapshot: d['snapshot'] = snapshot
    if ach: d['achievements'] = ach
    if dev: d['dev2026'] = {'items': dev}
    if pred: d['pred2027'] = {'items': pred, 'basis': basis or ''}
    return d


# Written dossiers for the companies that carry the most weight. Everything
# else is built from the analogues record, which is real data, with a note
# saying so rather than invented prose.
DOSSIER = {

'spacex': Dos(
  'The company that made everything else on these two pages possible, and the one that makes most of it difficult.',
  ['SpaceX changed the economics of access to orbit, and every other entry on this page and on Indi-Space is positioned relative to that change. Reusable first stages took the price of a kilogram to low orbit down far enough that constellations became fundable, and the Transporter rideshare programme took the price of a single small satellite down far enough that a startup with a few million dollars could fly one.',
   'That is the enabling half. The competitive half is that Transporter pricing is the floor every small launch company in the world has to get under, and almost none can. It is the principal reason the small-launch sector has consolidated everywhere, India included, and the reason Skyroot and Agnikul have to compete on responsiveness and sovereignty rather than on price.',
   'Starlink makes the same point in communications. A constellation of that scale resets what broadband from orbit costs, and national operators everywhere - including India\u2019s - are now building against a benchmark set by one company.'],
  {'Founded': '2002', 'Headquarters': 'Hawthorne, California', 'Founder': 'Elon Musk',
   'Vehicles': 'Falcon 9, Falcon Heavy, Starship', 'Constellation': 'Starlink'},
  ['Made orbital-class booster reuse routine, which no other operator has yet matched at cadence.',
   'Operates the largest satellite constellation ever built.',
   'Carried a substantial share of Indian private satellites to orbit through the Transporter rideshare programme.'],
  ['Transporter-16, -17 and -18 carried Indian payloads from Bellatrix, HEX20, Dhruva Space, TakeMe2Space and SatLeo Labs.',
   'Launched GalaxEye\u2019s Mission Drishti on a Falcon 9 on 03-May-2026.',
   'Starship development continued through the year; Indian market entry for Starlink remained under regulatory review.'],
  ['Expect Transporter to remain the default route to orbit for Indian smallsat operators, even as Indian private launch becomes available.',
   'Starship reaching operational cadence would reset launch pricing again, which would be hardest on exactly the small-launch companies now emerging in India.',
   'Starlink\u2019s Indian authorisation remains a political question more than a technical one.'],
  'The Transporter manifest record through 2026, the pricing position of rideshare against dedicated small launch, and the continuing regulatory review of Starlink in India.'),

'rocketlab': Dos(
  'The one company that built a small launch business and survived, and is now building a medium one.',
  ['Rocket Lab is the proof that the small-launch model can work, and also the proof of how narrow the path is. Electron reached a real cadence where dozens of competitors failed, and the company then did the thing most small-launch startups say they will do and do not: diversified into spacecraft manufacturing, which now generates more revenue than launch does.',
   'Neutron, the medium-lift vehicle, is the attempt to escape the ceiling. Small launch alone cannot sustain a company of Rocket Lab\u2019s size against rideshare pricing, which is a lesson every Indian launch startup will eventually have to absorb.',
   'For the Indian reader the relevant comparison is Skyroot and Agnikul: both are roughly where Rocket Lab was in 2018, and both face a harder market than Rocket Lab did, because Transporter now exists.'],
  {'Founded': '2006', 'Headquarters': 'Long Beach, California, with New Zealand launch sites',
   'Founder': 'Peter Beck', 'Vehicles': 'Electron, HASTE, Neutron (in development)'},
  ['Built the only Western small launcher with a sustained commercial cadence.',
   'Became a significant spacecraft manufacturer, which now outweighs launch in revenue.'],
  None,
  ['Neutron\u2019s first flight is the event to watch, and the one that decides whether the company is a launch provider or a space systems company that also launches.',
   'Expect the spacecraft business to keep growing faster than launch.'],
  'Rocket Lab\u2019s published Neutron programme and the existing revenue split between its launch and space-systems segments.'),

'iceye': Dos(
  'The company that made small radar satellites commercial - and is now building in India.',
  ['ICEYE did something that was widely held to be impossible: it put a useful synthetic-aperture radar into a satellite small enough to launch cheaply and numerous enough to offer revisit rates that matter. SAR sees through cloud and at night, which is why the constellation became indispensable to disaster response and, after 2022, to battlefield reconnaissance.',
   'It is also the most India-committed foreign space company on this page, with a New Delhi entity, an Agnikul launch MoU and a Dhruva Space manufacturing partnership. The India section below sets out what that amounts to.',
   'The Indian analogue is SISIR RADAR for the radar engineering and PierSight for the small-satellite surveillance application, though neither is close to ICEYE\u2019s constellation scale.'],
  {'Founded': '2014', 'Headquarters': 'Espoo, Finland',
   'Founders': 'Rafal Modrzewski and Pekka Laurila',
   'Constellation': 'The largest commercial SAR constellation in the world'},
  ['Proved that useful SAR fits on a small satellite.',
   'Built the largest commercial SAR constellation operating.',
   'Established an Indian entity and partnerships with both an Indian launch company and an Indian manufacturer.'],
  ['Signed an MoU with Agnikul Cosmos on 01-Jul-2026.',
   'Announced a partnership with Dhruva Space on 17-Jun-2026.',
   'Continued constellation expansion and defence sales.'],
  ['Expect the Indian entity to move from partnership announcements towards actual manufacturing or integration work.',
   'An Agnikul launch only becomes real after Agnikul reaches orbit, which has not happened.',
   'Defence demand should continue to dominate the revenue mix.'],
  'The Agnikul MoU of 01-Jul-2026, the Dhruva partnership of 17-Jun-2026, the existence of ICEYE India, and Agnikul\u2019s pending first orbital flight.'),

'comspoc': Dos(
  'Commercial conjunction analysis, with the STK lineage behind it and an Indian joint venture in front.',
  ['COMSPOC descends from Analytical Graphics, the company that wrote STK - the software most of this industry uses to model orbits. Its business is the commercial alternative to relying on government conjunction warnings: independent tracking, independent assessment, and a willingness to tell a customer something a military catalogue will not.',
   'For India that matters more after 2026 than before it. A crowded low orbit, a domestic launch failure that produced a debris event, and a dozen Indian companies putting up constellations all argue for a conjunction capability that does not depend on a foreign government\u2019s goodwill. The joint venture with Samkalpa Systems is the route in.',
   'The Indian analogue is Digantara, which is building the same capability from the sensor end rather than the analysis end.'],
  {'Headquarters': 'Exton, Pennsylvania', 'Lineage': 'Analytical Graphics Inc, originator of STK',
   'Focus': 'Conjunction assessment, orbit determination, SSA data fusion'},
  ['Built the commercial standard for conjunction assessment outside government catalogues.',
   'Entered India through a joint venture with Samkalpa Systems.'],
  None,
  ['Expect Indian demand for independent conjunction services to rise, given the number of domestic constellations now launching.',
   'Whether the Indian venture gets access to the underlying observation networks, or only the analysis software, is the question that decides how much capability actually transfers.'],
  'The Samkalpa Systems joint venture, the growth of Indian constellations, and the dependence of conjunction analysis on sensor data.'),

'planet': Dos(
  'Imaged the whole planet every day, and then discovered how hard it is to sell that.',
  ['Planet Labs built something genuinely new: a constellation of small satellites large enough to photograph the entire land surface of the Earth daily. The engineering argument was won years ago. The commercial argument - who needs a daily image of everywhere, and what will they pay - has been harder, and the company\u2019s history is largely the story of working that out.',
   'The lesson is the one every Indian Earth-observation company is now walking into: imagery is not a product, applications are. Planet\u2019s move towards analytics and its Sentinel Hub acquisition both point the same way.',
   'The Indian analogues are Pixxel for constellation ambition and SatSure for the applications-first approach - and SatSure arguably has the order of operations right.'],
  {'Founded': '2010', 'Headquarters': 'San Francisco, California',
   'Constellation': 'Dove, SuperDove, SkySat and Pelican'},
  ['Achieved daily whole-Earth imaging, which no one had done.',
   'Pioneered the use of large numbers of very small satellites for operational imagery.'],
  None,
  ['Expect continued movement up the stack into analytics, where the margin is.',
   'Defence and government contracts should remain the revenue backbone.'],
  'Planet\u2019s shift towards analytics products and the structure of its existing government revenue.'),

'astroscale': Dos(
  'The only company that has actually rendezvoused with something it did not launch.',
  ['Astroscale has flown real rendezvous and proximity operations - ELSA-d, which demonstrated magnetic capture, and ADRAS-J, which approached a derelict Japanese rocket upper stage and photographed it from close range. That puts it ahead of every other servicing company in the world in the only way that counts, which is flight evidence.',
   'This is the benchmark the Indian servicing cohort should be read against. OrbitAID, InspeCity, Aule Space and Cosmoserve are all attempting versions of what Astroscale has partly demonstrated, on far smaller budgets and without the Japanese, British and European agency support Astroscale has drawn on.'],
  {'Founded': '2013', 'Headquarters': 'Tokyo, with UK, US, France and Israel operations',
   'Founder': 'Nobu Okada', 'Flown missions': 'ELSA-d, ADRAS-J'},
  ['Demonstrated magnetic capture of a client satellite in orbit.',
   'Approached and imaged an uncontrolled derelict upper stage at close range.'],
  None,
  ['Expect debris-removal contracts to stay government-funded; there is still no commercial buyer for removing someone else\u2019s junk.',
   'The company remains the reference point against which Indian servicing timelines should be judged.'],
  'Astroscale\u2019s flown ELSA-d and ADRAS-J missions and the absence of a commercial debris-removal market.'),

'thalesalenia': Dos(
  'A European prime that has become a supplier to Indian companies rather than a competitor to them.',
  ['Thales Alenia Space builds satellites for everyone - telecoms operators, European institutions, national programmes - and in India it has found a specific role: selling turnkey spacecraft to Indian companies that want to operate a satellite without building one. The NIBE Space optical satellite contracted in Feb-2025 is the clearest example, and a Dhruva Space partnership followed in 2026.',
   'That is a quieter form of foreign participation than market entry and arguably a more consequential one. It gives an Indian company a working satellite and real operational experience; it does not give it the ability to build the next one. Whether that is a ladder or a substitute depends on the buyer.'],
  {'Headquarters': 'Cannes, France', 'Ownership': 'Thales and Leonardo joint venture',
   'Focus': 'Telecommunications, observation, navigation and exploration spacecraft'},
  ['One of the few primes able to deliver a complete turnkey Earth-observation satellite to a commercial buyer.',
   'Contracted an optical satellite to NIBE Space and partnered with Dhruva Space.'],
  ['Partnered with Dhruva Space during 2026, alongside the continuing NIBE Space programme.'],
  ['Expect more Indian companies to buy turnkey spacecraft from European primes as a route to becoming operators quickly.',
   'This is the form of foreign involvement most in tension with Indian self-reliance policy, and the least discussed.'],
  'The Feb-2025 NIBE Space contract and the 2026 Dhruva Space partnership.'),

'ksat': Dos(
  'The antennas most of the world\u2019s small satellites actually talk to.',
  ['Kongsberg Satellite Services runs ground stations at Svalbard and Troll, near each pole, which means a satellite in a polar orbit passes over one of them on essentially every revolution. That geographic accident, plus decades of investment, makes KSAT the default ground segment for operators who do not want to build one.',
   'The Indian relevance is a dependency most people do not notice: a large share of Indian commercial Earth-observation data reaches its Indian customers through Norwegian antennas. The Dhruva-Infostellar arrangement is the first visible attempt to sell Indian ground capacity into the same market rather than only buying from it.'],
  {'Headquarters': 'Troms\u00f8, Norway', 'Key sites': 'Svalbard (SvalSat) and Antarctica (TrollSat)',
   'Focus': 'Commercial ground-station network and data downlink services'},
  ['Operates the most heavily used commercial polar ground stations in the world.'],
  None,
  ['Expect ground-segment-as-a-service to stay the default for new operators, including Indian ones.',
   'Indian antennas entering international sharing networks would be a real structural change, and it hinges on licensing.'],
  'KSAT\u2019s polar site geography and the pending Dhruva-Infostellar StellarStation arrangement.'),

'synspective': Dos(
  'A Japanese SAR operator that came to India for engineers rather than customers.',
  ['Synspective builds small SAR satellites and sells the analytics on top - ground subsidence, infrastructure deformation, disaster assessment. It is in the same segment as ICEYE with a smaller constellation and a heavier emphasis on the interpretation layer.',
   'Its Indian presence is an engineering one. SAR analytics consumes exactly the kind of signal-processing and software talent India produces in volume, and that appears to be the draw rather than the Indian imagery market.'],
  {'Founded': '2018', 'Headquarters': 'Tokyo, Japan', 'Focus': 'Small SAR satellites and deformation analytics'},
  ['Built a commercial SAR constellation and an analytics business on top of it.'],
  None,
  ['Expect the Indian engineering presence to grow faster than any Indian sales effort.'],
  'The company\u2019s Indian engineering presence and the labour economics of SAR analytics.'),

'satellogic': Dos(
  'Built satellites cheaply enough to matter, and has spent years proving the market exists.',
  ['Satellogic\u2019s argument was vertical integration: design and build the satellites in-house, drive the unit cost far below what primes charge, and make sub-metre imagery affordable. The manufacturing claim was largely borne out. The commercial one has been slower.',
   'For Indian Earth-observation companies the relevance is direct - several are making the same bet that cheap in-house manufacturing plus a constellation equals a business, and Satellogic is the longest-running test of whether that is true.'],
  {'Founded': '2010', 'Headquarters': 'Argentina / USA', 'Focus': 'Vertically integrated sub-metre EO constellation'},
  ['Demonstrated that a commercial operator can build its own high-resolution satellites at low unit cost.'],
  None,
  ['Expect government and defence contracts to remain the realistic revenue base.'],
  'Satellogic\u2019s vertically integrated manufacturing model and its revenue history.'),

'leolabs': Dos(
  'A private radar network that tracks low orbit independently of any government.',
  ['LeoLabs built its own phased-array radars around the world specifically to track objects in low Earth orbit, which makes it the rare space-situational-awareness company with its own sensors rather than a reliance on public catalogues. That independence is the product: it can report on things governments have not, and has.',
   'The Indian analogue is Digantara, which is building sensing capability on a smaller scale and partly from orbit rather than the ground.'],
  {'Founded': '2016', 'Headquarters': 'Menlo Park, California',
   'Focus': 'Ground-based phased-array radar tracking of low-orbit objects'},
  ['Built an independent global radar network for low-orbit tracking.',
   'Publicly characterised breakup and anti-satellite events from its own data.'],
  None,
  ['Expect demand to track the growth in constellation populations, which is steep.',
   'Independent verification of orbital events becomes more valuable as more actors dispute them.'],
  'LeoLabs\u2019 owned radar network and the growth in tracked objects in low orbit.'),

'antaris': Dos(
  'Software-defined satellites, built substantially by Indian engineers.',
  ['Antaris sells TrueTwin, a platform for designing, simulating and operating satellites, on the argument that most of what makes spacecraft programmes slow is integration work that should be automated. Its JANUS-1 demonstrator was built with Indian partners including XDLINX and Ananth Technologies and flown in 2023.',
   'It is the clearest case on this page of an American company whose product depends on Indian engineering. What India supplied was the build; what the American parent kept is the platform other people will standardise on. That asymmetry is the thing worth noticing.'],
  {'Headquarters': 'San Francisco, California, with Antaris Space \u2013 India',
   'Product': 'TrueTwin software-defined satellite platform',
   'Demonstrator': 'JANUS-1, built with Indian partners'},
  ['Flew JANUS-1, built in partnership with Indian manufacturers.',
   'Operates a substantial Indian engineering presence.'],
  None,
  ['Expect the Indian engineering share to grow, since that is where the cost advantage sits.',
   'The question for the Indian sector is whether its partners move from building to owning platforms.'],
  'The JANUS-1 build with XDLINX and Ananth Technologies and the structure of the Antaris Space \u2013 India presence.'),

'arianespace': Dos(
  'Europe\u2019s institutional launch provider, rebuilding after a gap it did not plan for.',
  ['Arianespace spent decades as the commercial launch market\u2019s default choice, then lost that position to reusable competition and to the retirement of Ariane 5 before Ariane 6 was ready. The resulting gap left Europe without sovereign access to orbit for a period, which concentrated minds considerably.',
   'For India the relevant comparison is institutional: Arianespace is what a national launch champion looks like after commercial competition arrives, and it is the cautionary case for anyone who assumes ISRO\u2019s position in the Indian market is permanent.'],
  {'Headquarters': '\u00c9vry, France', 'Vehicles': 'Ariane 6, Vega C',
   'Launch site': 'Kourou, French Guiana'},
  ['Operated the dominant commercial launch service for much of the satellite era.',
   'Returned Europe to sovereign launch capability with Ariane 6.'],
  None,
  ['Expect institutional European payloads to anchor the manifest rather than commercial ones.',
   'Reusability remains the strategic gap, and MaiaSpace is the group\u2019s answer to it.'],
  'The Ariane 5 to Ariane 6 transition gap and the competitive position of expendable vehicles against reusable ones.'),

'ses': Dos(
  'The operator that proved medium orbit works, now absorbing its oldest rival.',
  ['SES runs both a large geostationary fleet and O3b, the only commercial medium-Earth-orbit constellation - an orbit most operators skipped entirely. Its Betzdorf operations centre controls both, and its acquisition of Intelsat consolidates two of the oldest names in satellite communications.',
   'The relevance to India is as the model Ananth Technologies is working towards with a privately owned Ka-band geostationary satellite: a commercial operator holding its own orbital slot and spectrum, which no Indian private company has yet done.'],
  {'Headquarters': 'Betzdorf, Luxembourg', 'Fleets': 'Geostationary Astra fleet and the O3b MEO constellation'},
  ['Made medium-Earth-orbit communications commercially viable.',
   'Operates one of the largest satellite control centres in the world at Betzdorf.'],
  ['Continued integration of Intelsat.'],
  ['Expect further consolidation across the geostationary operator sector, which has been shrinking for a decade.'],
  'The SES-Intelsat combination and the long-running contraction of the GEO communications market.'),
}


# Where a company has no written dossier, the card is built from the analogues
# record - which is real, checked data - and says so, rather than padding it
# with prose nobody researched. Same principle as the Indi-Space long tail.
FROM_ANALOGUES = (
    'This entry is built from the NAZAR analogues register, which records the '
    'company\u2019s country, segment, focus and site. It has not had the full '
    'dossier treatment given to the larger entries on this page, so take it as '
    'an accurate placement rather than a researched profile.')

SECTOR_27 = {
 'launch': (['Rideshare pricing continues to set the floor, and the small-launch field keeps consolidating around the few providers with real cadence.',
             'Reusability is now the dividing line between vehicles with a future and vehicles without one.'],
            'A sector-level read for the foreign launch market, not a company-specific forecast.'),
 'eo': (['Imagery keeps getting cheaper and the margin keeps moving to analytics; operators without an application layer are the exposed ones.',
         'Defence and government demand remains the reliable revenue base across the segment.'],
        'A sector-level read for the foreign Earth-observation market, not a company-specific forecast.'),
 'sat': (['Standardised buses and hosted payloads keep eating into bespoke spacecraft work.',
          'Servicing and in-orbit manufacturing remain long on funding and short on flight evidence.'],
         'A sector-level read for the foreign satellite-systems market, not a company-specific forecast.'),
 'rf': (['Direct-to-device and optical inter-satellite links are the two genuine growth lines.',
         'The geostationary communications operators continue to consolidate as capacity prices fall.'],
        'A sector-level read for the foreign communications market, not a company-specific forecast.'),
 'heavy': (['The primes retain the national-security and exploration work that commercial competition has not touched.',
            'Cost pressure from newer entrants keeps moving up into larger and larger programmes.'],
           'A sector-level read for the prime contractors, not a company-specific forecast.'),
 'ssa': (['Growth tracks the number of objects in orbit, which is rising steeply.',
          'Independent tracking becomes more valuable as more actors dispute what happened in orbit.'],
         'A sector-level read for the foreign space-situational-awareness market, not a company-specific forecast.'),
}


def build():
    out = io.open(1, 'w', encoding='utf-8', closefd=False)
    ana = json.load(io.open(os.path.join(ROOT, 'data', 'analogues.json'), encoding='utf-8'))
    rows = [(g['id'], g['name'], g.get('country', ''), g['cat'],
             g.get('focus', ''), g.get('url', '')) for g in ana['global']]
    have = {r[0] for r in rows}
    for m in MAJOR:
        if m[0] in have:
            out.write('  major already in analogues, skipped: %s\n' % m[1]); continue
        rows.append(m); have.add(m[0])

    cards = []
    for cid, name, country, cat, focus, url in rows:
        d = DOSSIER.get(cid, {})
        c = {
            'id': cid, 'name': name, 'country': country, 'cat': cat,
            'sector': focus, 'website': url,
            'hook': d.get('hook') or focus,
            'snapshot': d.get('snapshot') or
                        {'Country': country or 'Not recorded', 'Segment': focus},
            'achievements': d.get('achievements') or [],
            'story': d.get('story') or [FROM_ANALOGUES],
            'sources': [S(1, url, name + ' - company site')] if url else [],
            'researchNote': '' if cid in DOSSIER else FROM_ANALOGUES,
        }
        c['dev2026'] = d.get('dev2026') or {'items': [
            'No 2026 development is recorded here for this company. The page '
            'researched the entries with Indian relevance and the largest '
            'players first; this is a gap in coverage, not a quiet year.']}
        if cid in DOSSIER and 'pred2027' in d:
            c['pred2027'] = d['pred2027']
        else:
            items, basis = SECTOR_27[cat]
            c['pred2027'] = {'items': list(items), 'basis': basis}
        if cid in INDIA_PRESENCE:
            c['india'] = INDIA_PRESENCE[cid]
        cards.append(c)

    cards.sort(key=lambda c: c['name'].lower())
    for i, c in enumerate(cards, 1):
        c['num'] = str(i)

    p = os.path.join(ROOT, 'data', 'phoren.json')
    blob = json.dumps(cards, ensure_ascii=False, indent=1).encode('utf-8')
    io.open(p + '.tmp', 'wb').write(blob)
    os.replace(p + '.tmp', p)

    import collections
    out.write('\nphoren.json: %d companies\n' % len(cards))
    out.write('  from analogues: %d | added as MAJOR: %d\n' %
              (len(ana['global']), len(cards) - len(ana['global'])))
    out.write('  written dossiers: %d | India sections: %d\n' %
              (sum(1 for c in cards if c['id'] in DOSSIER),
               sum(1 for c in cards if 'india' in c)))
    out.write('  by cat: %s\n' % dict(collections.Counter(c['cat'] for c in cards)))
    out.write('  by country (top): %s\n' % collections.Counter(
        c['country'] for c in cards).most_common(8))
    orphan = sorted(set(INDIA_PRESENCE) - {c['id'] for c in cards})
    if orphan:
        out.write('\n*** INDIA_PRESENCE keys matching no company: %s\n' % orphan)
    out.flush()


if __name__ == '__main__':
    build()

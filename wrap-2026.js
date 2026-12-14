/* NAZAR - 2026 Wrap-Up.  A two-year recap of orbital activity, 2025-2026.
 *
 * Everything on this page is data in this file; the HTML is only a shell.
 *
 * House rules for anyone adding to EVENTS:
 *   - every entry carries at least one source, and the source has to be the
 *     one the claim actually came from, not a plausible-looking outlet;
 *   - where reporting disagrees, BOTH figures go in the body text.  Picking
 *     one quietly is how a recap turns into an assertion;
 *   - a claim that is reported but not confirmed is written as reported.
 *     "Reuters, citing three people" is a different thing from "China said",
 *     and on a page about counterspace the difference is the whole point;
 *   - dates are UTC, and `d` sorts the timeline, so approximate dates take
 *     the first of the month with `approx: 1` to print "circa".
 */
(function () {
  'use strict';

  var $ = function (id) { return document.getElementById(id); };

  // ── categories ───────────────────────────────────────────────────────
  // Order here is the order of the filter chips and the analysis blocks.
  var CATS = {
    china:    { n: 'China Space',        c: 'var(--c-china)' },
    russia:   { n: 'Russia Space',       c: 'var(--c-russia)' },
    usa:      { n: 'USA + USSF',         c: 'var(--c-usa)' },
    india:    { n: 'India Space',        c: 'var(--c-india)' },
    pakistan: { n: 'Pakistan Space',     c: 'var(--c-pakistan)' },
    rpo:      { n: 'RPO Activity',       c: 'var(--c-rpo)' },
    refuel:   { n: 'Refuelling',         c: 'var(--c-refuel)' },
    gnss:     { n: 'GNSS',               c: 'var(--c-gnss)' },
    debris:   { n: 'Debris & Break-ups', c: 'var(--c-debris)' },
    isr:      { n: 'ISR',                c: 'var(--c-isr)' },
    star:     { n: 'Starlink/shield',    c: 'var(--c-star)' }
  };

  // ── headline numbers ─────────────────────────────────────────────────
  var NUMS = [
    { k: 'Orbital launches 2026', v: '283', s: 'to 30 Nov. US 163, China 87, Russia 16 (Flight Atlas)', t: 'var(--c-usa)' },
    { k: 'Orbital launches 2025', v: '329', s: 'attempts - an all-time record; 321 reached orbit (McDowell)', t: 'var(--c-russia)' },
    { k: 'SpaceX share, 2026', v: '47%', s: '132 of 283 launches to end-November', t: 'var(--c-star)' },
    { k: 'Catalogued break-ups', v: '5', s: 'Luch/Olymp-1, Starlink 34343, Yaogan-50 (02), USA 32, Meteor 2-7', t: 'var(--c-debris)' },
    { k: 'Yaogan-50 (02) fragments', v: '43', s: 'in a retrograde orbit that will hold them for decades', t: 'var(--c-china)' },
    { k: 'Cosmos 2612 approach', v: '<0.79 km', s: '95th percentile, 18 Oct - 41.4 h spent inside 5 km', t: 'var(--c-rpo)' }
  ];

  // ── the chronology ───────────────────────────────────────────────────
  var EVENTS = [
    /* ===================== 2025 ===================== */
    {
      d: '2025-01-16', t: 'New Glenn reaches orbit on its first flight',
      c: ['usa'],
      b: 'Blue Origin\'s heavy-lift vehicle made orbit on its maiden launch from Cape Canaveral - a rare thing for a new rocket. The booster was lost on the return attempt; that would be solved in November.',
      s: [['Aerospace America', 'https://aerospaceamerica.aiaa.org/year-in-review/progress-and-pressure-in-reusable-launch-vehicles/']]
    },
    {
      d: '2025-01-07', t: 'Shijian-25 launched to demonstrate on-orbit refuelling',
      c: ['china', 'refuel'],
      b: 'China put up a spacecraft openly described as a refuelling and servicing demonstrator. Its target would turn out to be Shijian-21, the tug that dragged a dead BeiDou satellite out of the geostationary belt in 2022.',
      s: [['Space.com', 'https://www.space.com/space-exploration/satellites/2-chinese-spacecraft-just-met-up-22-000-miles-above-earth-what-were-they-doing'],
          ['China in Space', 'https://www.china-in-space.com/p/china-appears-to-have-refueled-a']]
    },
    {
      d: '2025-01-17', t: 'Pakistan begins a run of Chinese-launched imaging satellites', approx: 1,
      c: ['pakistan', 'isr'],
      b: 'PRSC-EO1, the first of five SUPARCO satellites flown from Chinese pads between January 2025 and April 2026. Ten of Pakistan\'s thirteen orbital payloads have ridden Chinese rockets; the country still has no launch vehicle of its own.',
      s: [['The Diplomat', 'https://thediplomat.com/2026/05/can-pakistan-make-its-space-program-great-again/'],
          ['KeepTrack', 'https://keeptrack.space/deep-dive/pakistans-satellites']]
    },
    {
      d: '2025-03-21', t: '"Dogfighting in space" enters the vocabulary', big: 1,
      c: ['usa', 'rpo', 'china'],
      b: 'Gen. Michael Guetlein, then Space Force vice chief, described Chinese satellites practising <em>dogfighting in space</em> at the McAleese conference. He named no country on stage; a spokesperson afterwards tied it to 2024 proximity operations in low orbit involving three Shiyan-24C satellites and the Shijian-6 05A/B pair. Analysts noted the term has no agreed meaning in orbit, where the dynamics are nothing like air combat.',
      s: [['Breaking Defense', 'https://breakingdefense.com/2025/03/5-chinese-satellites-practiced-dogfighting-in-space-space-force-says/'],
          ['CNN', 'https://www.cnn.com/2025/03/21/china/china-space-force-dogfighting-satellites-intl-hnk'],
          ['Defense One', 'https://www.defenseone.com/threats/2025/03/china-practicing-dogfighting-space-space-force-says/403863/']]
    },
    {
      d: '2025-05-18', t: 'PSLV-C61 fails in its third stage',
      c: ['india'],
      b: 'India\'s workhorse lost the EOS-09 radar satellite to a third-stage failure - the first of two consecutive PSLV losses, a pairing that would become the story of ISRO\'s year.',
      s: [['Wikipedia: PSLV-C61', 'https://en.wikipedia.org/wiki/PSLV-C61'],
          ['The Space Review', 'https://www.thespacereview.com/article/5140/1']]
    },
    {
      d: '2025-06-09', t: 'Shijian-25 closes on Shijian-21 in the geostationary belt', big: 1,
      c: ['china', 'refuel', 'rpo'],
      b: 'Proximity operations began between the two Shijian spacecraft at about 35,786 km. Western tracking firms and the US Space Force watched throughout; two GSSAP satellites were repositioned to observe. Reported dockings run from June to November 2025 depending on the source.',
      s: [['Space.com', 'https://www.space.com/space-exploration/satellites/2-chinese-spacecraft-just-met-up-22-000-miles-above-earth-what-were-they-doing'],
          ['Newsweek', 'https://www.newsweek.com/china-satellites-nasa-docking-2098494']]
    },
    {
      d: '2025-06-25', t: 'Shubhanshu Shukla becomes the first Indian aboard the ISS', big: 1,
      c: ['india'],
      b: 'Flying as pilot on Axiom Mission 4 with Peggy Whitson, S&#322;awosz Uzna&#324;ski-Wi&#347;niewski and Tibor Kapu. Docked 26 June, undocked 14 July, splashed down 15 July - about 18 days. He ran seven Indian-designed microgravity experiments and became only the second Indian in space after Rakesh Sharma in 1984.',
      s: [['PIB India', 'https://www.pib.gov.in/PressReleasePage.aspx?PRID=2133020'],
          ['Tribune India', 'https://www.tribuneindia.com/news/world/key-highlights-from-the-axiom-4-mission-historic-spaceflight/amp']]
    },
    {
      d: '2025-07-01', t: 'China appears to refuel a satellite in geostationary orbit', approx: 1, big: 1,
      c: ['china', 'refuel'],
      b: 'Tracking analysts assess that roughly <em>142 kg of hydrazine</em> moved from Shijian-25 to Shijian-21, potentially extending the older spacecraft\'s life by about eight years. Both later manoeuvred apart, which is the strongest public evidence the transfer worked. China has never confirmed the operation, so this remains an inference from orbital behaviour - but it would be a first that no Western operator has matched.',
      s: [['China in Space', 'https://www.china-in-space.com/p/china-appears-to-have-refueled-a'],
          ['Newsweek', 'https://www.newsweek.com/china-satellites-nasa-docking-2098494']]
    },
    {
      d: '2025-10-01', t: 'Luch/Olymp-1 is retired to a graveyard orbit', approx: 1,
      c: ['russia'],
      b: 'Russia\'s first GEO eavesdropping satellite, launched 2014 and notorious for parking alongside Western communications spacecraft, was moved above the operational belt. It would not stay intact for long.',
      s: [['KeepTrack', 'https://keeptrack.space/deep-dive/luch-olymp-geo-prowlers'],
          ['Space.com', 'https://www.space.com/space-exploration/launches-spacecraft/russian-inspector-satellite-appears-to-break-apart-in-orbit-raising-debris-concerns']]
    },
    {
      d: '2025-11-13', t: 'New Glenn lands its booster and sends ESCAPADE to Mars', approx: 1,
      c: ['usa'],
      b: 'The second New Glenn flight recovered its first stage on a drone ship and despatched NASA\'s twin ESCAPADE probes toward Mars - a reusable heavy-lift competitor arriving in earnest.',
      s: [['Aerospace Today', 'https://aerospacetoday.net/2025-in-review-blue-origin-from-earth-to-mars-and-toward-the-moon/']]
    },
    {
      d: '2025-12-15', t: 'NRO extends its commercial radar and RF contracts', approx: 1,
      c: ['usa', 'isr'],
      b: 'Capella, ICEYE US and Umbra had their radar-imagery contracts extended 15.5 months; HawkEye 360\'s radio-frequency geolocation contract was extended 23 months, while the agency prepared a longer-term acquisition approach.',
      s: [['Breaking Defense', 'https://breakingdefense.com/2025/12/nro-extends-contracts-for-4-providers-readies-new-acquisition-approach/']]
    },
    {
      d: '2025-12-30', t: 'Shijian-29A and 29B reach GEO for "space target detection"',
      c: ['china', 'isr'],
      b: 'Two satellites placed at 73.0&deg;E, described by Chinese authorities as verifying new technology for detecting objects in space. Both were still operating a year later - and both would shortly acquire American company.',
      s: [['SpaceDaily', 'https://www.spacedaily.com/reports/China_launches_twin_Shijian_29_satellites_to_test_space_target_detection_tech_999.html'],
          ['Flight Atlas', 'https://www.flightatlas.org/satellite-series/shijian']]
    },

    /* ===================== 2026 ===================== */
    {
      d: '2026-01-12', t: 'PSLV-C62 fails - India loses sixteen payloads', big: 1,
      c: ['india'],
      b: 'The first two stages flew as expected; the vehicle then suffered disturbances at the end of the third stage and never reached orbit. Lost with it was <em>EOS-N1 (Anvesha)</em>, a DRDO hyperspectral imager, plus fifteen co-passengers (Wikipedia\'s manifest lists seventeen other payloads). ISRO convened a failure analysis committee. Two PSLV failures in a row, from a vehicle whose reliability was its selling point.',
      s: [['The Space Review', 'https://www.thespacereview.com/article/5140/1'],
          ['Starlust', 'https://starlust.org/isr-os-pslv-launch-fails-after-third-stage-anomaly-16-payloads-lost/'],
          ['Wikipedia: PSLV-C62', 'https://en.wikipedia.org/wiki/PSLV-C62']]
    },
    {
      d: '2026-01-28', t: 'GPS III SV09 launched on Falcon 9',
      c: ['usa', 'gnss'],
      b: 'The ninth Block III navigation satellite, flown from Cape Canaveral - part of a rollout that completed its ten-satellite run during 2026.',
      s: [['Wikipedia: GPS Block III', 'https://en.wikipedia.org/wiki/GPS_Block_III']]
    },
    {
      d: '2026-01-30', t: 'Luch/Olymp-1 breaks apart in its graveyard orbit',
      c: ['russia', 'debris'],
      b: 'The retired eavesdropper shed at least three fragments, per the tracking firm Aldoria. Jonathan McDowell suggested an external debris impact as a possible cause. A satellite retired responsibly still became debris - which is the point worth sitting with.',
      s: [['Space.com', 'https://www.space.com/space-exploration/launches-spacecraft/russian-inspector-satellite-appears-to-break-apart-in-orbit-raising-debris-concerns'],
          ['Universe Magazine', 'https://universemagazine.com/en/russian-spy-satellite-destroyed-in-orbit/']]
    },
    {
      d: '2026-01-20', t: 'Four Indian firms sign up to build a national EO constellation', approx: 1,
      c: ['india', 'isr'],
      b: 'Pixxel, Dhruva Space, PierSight and SatSure agreed with IN-SPACe to build and operate twelve Earth-observation satellites - the clearest sign yet that India intends its private sector to own operational capacity, not just supply parts.',
      s: [['Space Bandits', 'https://spacebandits.io/countries/india']]
    },
    {
      d: '2026-02-12', t: 'GSSAP 7 and 8 launched on a ULA Vulcan',
      c: ['usa', 'rpo'],
      b: 'Two more inspectors for the US geosynchronous surveillance fleet - the programme that does openly what others are criticised for doing quietly.',
      s: [['Comspoc via SpaceNews', 'https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/']]
    },
    {
      d: '2026-02-12', t: 'Pakistan launches EO-2 from China',
      c: ['pakistan', 'isr'],
      b: 'SUPARCO\'s second indigenous electro-optical satellite. Sources disagree on the pad - INP says the Yangjiang sea launch platform aboard a Smart Dragon-3; The Diplomat places both EO-1 and EO-2 at Jiuquan.',
      s: [['Dawn', 'https://www.dawn.com/news/1995020'],
          ['GlobalSecurity', 'https://www.globalsecurity.org/space/library/news/2026/space-260212-pk-ispr01.htm']]
    },
    {
      d: '2026-03-16', t: 'US inspectors execute a GEO "handoff" over Shijian-29', big: 1,
      c: ['usa', 'rpo', 'china'],
      b: 'Between 14 and 18 March, GSSAP satellites USA 324 and USA 325 handed off observation of China\'s Shijian-29A and 29B, placing themselves on opposite sides of the pair for simultaneous east and west viewing angles. Reported by Comspoc from commercial tracking - an unusually legible glimpse of how the surveillance game is actually played.',
      s: [['SpaceNews', 'https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/']]
    },
    {
      d: '2026-03-15', t: 'Yaogan-50 (02) launched into a retrograde orbit',
      c: ['china', 'isr'],
      b: 'A reconnaissance satellite placed in an uncommon retrograde orbit, where traffic runs the opposite way to everything else and closing speeds are correspondingly higher. Five months later this would matter a great deal.',
      s: [['Jim Shell, Space Domain', 'https://spacedomain.substack.com/p/chinas-yaogan-50-02-space-debris'],
          ['Gizmodo', 'https://gizmodo.com/chinese-satellite-breaks-apart-in-rare-orbit-that-could-hold-debris-for-centuries-2000808645']]
    },
    {
      d: '2026-03-29', t: 'A Starlink satellite breaks up at 560 km',
      c: ['star', 'debris'],
      b: 'LeoLabs tracked the fragmentation of Starlink 34343 and assessed the cause as internal to the spacecraft rather than a collision. A reminder that the largest constellation is also, statistically, the one most exposed to its own failure modes.',
      s: [['EarthSky', 'https://earthsky.org/space/starlink-satellite-breaks-up-debris-artemis-risk/']]
    },
    {
      d: '2026-03-31', t: 'BeiDou brings five backup satellites into service',
      c: ['china', 'gnss'],
      b: 'China\'s navigation system formally activated five spares. CSNO reported 50 BeiDou satellites operating as of 13 March, with 37 providing basic navigation service - the discrepancy is retired BeiDou-2 craft still in orbit.',
      s: [['Air University / CASI', 'https://www.airuniversity.af.edu/Portals/10/CASI/documents/Research/Space/2024-05-20%20To%20Be%20More%20Precise%20-%20Beidou.pdf'],
          ['Orbital Radar', 'https://orbitalradar.com/navigation-constellations']]
    },
    {
      d: '2026-04-01', t: 'Artemis II flies humans around the Moon', big: 1,
      c: ['usa'],
      b: 'Reid Wiseman, Victor Glover, Christina Koch and Jeremy Hansen launched from Pad 39B on SLS for a free-return lunar flyby - the <em>first crewed flight beyond low Earth orbit since Apollo 17 in 1972</em>, and the first crewed test of SLS and Orion. Closest approach on 6 April at roughly 4,067 miles; splashdown on 10 April after about nine days.',
      s: [['NASA', 'https://www.nasa.gov/mission/artemis-ii/'],
          ['ScienceDaily', 'https://www.sciencedaily.com/releases/2026/04/260402004721.htm'],
          ['Wikipedia: Artemis II', 'https://en.wikipedia.org/wiki/Artemis_II']]
    },
    {
      d: '2026-04-08', t: 'Roscosmos presents the Russian Orbital Station assembly plan',
      c: ['russia'],
      b: 'Roscosmos and RKK Energia laid out the full build sequence for ROS, the ISS successor. First module on an Angara-A5M; the two "target" modules are not expected until 2033 - a decade-scale commitment from a programme that flew 16 orbital launches in 2026.',
      s: [['Wikipedia: Russian Orbital Station', 'https://en.wikipedia.org/wiki/Russian_Orbital_Station']]
    },
    {
      d: '2026-04-21', t: 'GPS III SV10 completes the Block III run',
      c: ['usa', 'gnss'],
      b: 'The tenth and final Block III satellite, and the second carrying a laser retroreflector array for independent orbit determination.',
      s: [['Wikipedia: GPS Block III', 'https://en.wikipedia.org/wiki/GPS_Block_III']]
    },
    {
      d: '2026-04-24', t: 'Golden Dome hands out 20 agreements to 12 companies',
      c: ['usa'],
      b: 'Other Transaction Authority agreements worth up to $3.2 billion combined, for the space-based interceptor layer. By August all twelve contractors had cleared the first of four development gates, with $126 million riding on the second.',
      s: [['Air &amp; Space Forces Magazine', 'https://www.airandspaceforces.com/space-force-satellite-refueling-demos/'],
          ['TechTimes', 'https://www.techtimes.com/articles/324086/20260812/guetlein-warns-golden-dome-halts-october-without-reconciliation-funding.htm']]
    },
    {
      d: '2026-04-25', t: 'Pakistan launches PRSC-EO3 from Taiyuan',
      c: ['pakistan', 'isr'],
      b: 'Flown from LC-16 under a multi-launch arrangement with China Great Wall Industry Corporation - the third imaging satellite in fifteen months.',
      s: [['Quwa', 'https://quwa.org/pakistan/pakistans-satellites-2026-paksat-mm1-prsc-eo1-eo2-eo3-prsc-s1-and-hs-1/'],
          ['Wikipedia: PRSC-EO3', 'https://en.wikipedia.org/wiki/PRSC-EO3']]
    },
    {
      d: '2026-05-29', t: 'SpaceX wins $4.16bn for space-based moving-target tracking',
      c: ['usa', 'isr', 'star'],
      b: 'Space Systems Command awarded the Space-Based Airborne Moving Target Indicator programme to SpaceX - tracking aircraft from orbit, a mission that used to belong to aircraft.',
      s: [['New Space Economy', 'https://newspaceeconomy.ca/2026/08/18/what-is-the-u-s-space-force-becoming-as-its-mission-budget-and-acquisition-system-expand/']]
    },
    {
      d: '2026-06-15', t: 'A Chinese spaceplane releases a satellite that circles another', approx: 1, big: 1,
      c: ['china', 'rpo'],
      b: 'China\'s reusable spaceplane deployed a small satellite which then manoeuvred close to another Chinese spacecraft, <em>circled it, and returned toward the spaceplane</em>. No purpose was disclosed. Whatever else it was, it is a rehearsal of inspection and recovery - the hard part of anything done to someone else\'s satellite.',
      s: [['The Debrief', 'https://thedebrief.org/a-new-cold-war-is-unfolding-in-orbit-as-china-advances-satellite-surveillance/']]
    },
    {
      d: '2026-06-10', t: 'ISRO invites industry to build the SAMOOHA ELINT satellites', approx: 1,
      c: ['india', 'isr'],
      b: 'A Request for Proposal went to Indian industry for three small electronic-intelligence satellites, widely reported as the SAMOOHA constellation - compact spacecraft for intercepting and analysing signals across multiple bands, reportedly destined for a PSLV. ISRO has not officially named the programme in the RFP, so the attribution rests on industry sources. <em>Note this is distinct from SBS-3</em>, the Ministry of Defence\'s 52-satellite surveillance programme approved in 2023 at &#8377;26,968 crore; the two are frequently conflated.',
      s: [['IDRW', 'https://idrw.org/isro-seeks-private-industry-partners-to-build-three-elint-satellites-under-samooha-program/'],
          ['Indian Defense News', 'https://www.indiandefensenews.in/2026/06/isro-invites-private-industry-to-build.html'],
          ['Business Standard (SBS-3)', 'https://www.business-standard.com/amp/external-affairs-defence-security/news/india-defence-satellites-sbs3-surveillance-isro-china-pakistan-iok-125063000690_1.html']]
    },
    {
      d: '2026-07-10', t: 'Long March 10B flies and its booster is caught in a net',
      c: ['china'],
      b: 'A test of the vehicle family China intends to use for crewed lunar flight, with a recovery method nobody else is pursuing at this scale.',
      s: [['KeepTrack', 'https://keeptrack.space/deep-dive/long-march-10']]
    },
    {
      d: '2026-07-14', t: 'Soyuz MS-29 carries a NASA astronaut to the ISS',
      c: ['russia'],
      b: 'Anil Menon flew with two Roscosmos cosmonauts from Baikonur - the crew-exchange arrangement continuing undisturbed by everything else.',
      s: [['Wikipedia: Soyuz MS-29', 'https://en.wikipedia.org/wiki/Soyuz_MS-29']]
    },
    {
      d: '2026-07-18', t: 'Skyroot reaches orbit - India\'s first private orbital launch', big: 1,
      c: ['india'],
      b: 'Vikram-1 placed six payloads into a 450 km orbit, making Skyroot Aerospace the first Indian private company to reach orbit. Its Series C - reported at $50m by Tracxn, around $60m elsewhere - took it past a $1.1bn valuation. Commercial operations are planned from 2027.',
      s: [['Space Bandits', 'https://spacebandits.io/countries/india'],
          ['Wikipedia: Skyroot', 'https://en.wikipedia.org/wiki/Skyroot_Aerospace'],
          ['Entrepreneur India', 'https://india.entrepreneur.com/business-news/indias-spacetech-attracts-usd-871-mn-skyroot-leads-the-pack-tracxn-report']]
    },
    {
      d: '2026-07-20', t: 'Yaogan-50 (02) begins shedding fragments', approx: 1,
      c: ['china', 'debris'],
      b: 'Backward propagation of element sets puts the first separation around this date - weeks before anyone catalogued it. The bus appears to have kept operating and the altitude history shows no clear perturbation, which points to a low-energy event rather than a collision.',
      s: [['Jim Shell, Space Domain', 'https://spacedomain.substack.com/p/chinas-yaogan-50-02-space-debris'],
          ['arXiv 2612.16610', 'https://arxiv.org/abs/2612.16610']]
    },
    {
      d: '2026-08-05', t: 'NRO awards radar augmentation contracts to three firms',
      c: ['usa', 'isr'],
      b: 'Capella Space, ICEYE US and Umbra took sole-source Radar Commercial Augmentation contracts - the only three of an original five to pass the agency\'s modelling, simulation and on-orbit assessment.',
      s: [['Via Satellite', 'https://www.satellitetoday.com/government-military/2026/08/05/capella-iceye-us-and-umbra-receive-nro-commercial-sar-contracts/'],
          ['Defense Daily', 'https://www.defensedaily.com/capella-iceye-us-and-umbra-receive-nro-commercial-sar-contracts/intelligence-community/']]
    },
    {
      d: '2026-08-20', t: 'Digantara unveils a ground-based space-tracking network', approx: 1,
      c: ['india', 'isr'],
      b: 'MOSAIC, a network of optical sensors for tracking objects in orbit, from the Bengaluru firm whose $50m Series B was led by Reliance. India building its own space-domain-awareness picture rather than buying one.',
      s: [['Space Bandits', 'https://spacebandits.io/countries/india']]
    },
    {
      d: '2026-09-04', t: 'Yaogan-50 (02) debris catalogued: 43 fragments', big: 1,
      c: ['china', 'debris'],
      b: 'The US Space Force catalogued 43 objects; KeepTrack\'s automated notice flagged 62 pending confirmation. The debris sits between roughly 600 and 1,100 km in a <em>retrograde</em> orbit where drag is weak and closing speeds with normal traffic are high - so these pieces stay for decades. China has not commented.',
      s: [['Gizmodo', 'https://gizmodo.com/chinese-satellite-breaks-apart-in-rare-orbit-that-could-hold-debris-for-centuries-2000808645'],
          ['Jim Shell, Space Domain', 'https://spacedomain.substack.com/p/chinas-yaogan-50-02-space-debris'],
          ['KeepTrack notice', 'https://keeptrack.space/ktoc-notice/kt-20260904-100564-fra-yaogan-50-02-deb-fragmentation']]
    },
    {
      d: '2026-09-13', t: 'USA 32 "Farrah" shatters after 38 years in orbit', big: 1,
      c: ['usa', 'debris'],
      b: 'A classified US reconnaissance satellite launched in 1988 - named for Farrah Fawcett - fragmented at about <em>775 km</em>, a crowded shell where drag is weak. Space-Track announced the event on 17 September. No cause has been established; a failed pressure tank or battery after decades of thermal cycling is one suggestion, a debris or meteoroid strike another. There is no public evidence of deliberate destruction. Fragments were slow-moving, so not a violent break-up.',
      s: [['The Debrief', 'https://thedebrief.org/mystery-surrounds-destruction-of-u-s-spy-satellite-in-orbit-as-officials-assess-possible-danger-to-spacecraft/'],
          ['Behind The Black', 'https://behindtheblack.com/behind-the-black/points-of-information/a-defunct-american-reconnaissance-satellite-from-the-80s-breaks-up/'],
          ['EarthSky', 'https://earthsky.org/space/space-is-getting-crowded-low-earth-orbit-satellite-collision/']]
    },
    {
      d: '2026-10-01', t: 'Cosmos 2612 begins manoeuvring toward ICEYE-X36',
      c: ['russia', 'rpo'],
      b: 'The Russian satellite raised its orbit roughly 47 km on 1 October, braked on 12 October with a reported velocity change near 27.9 m/s, then closed the remaining gap with a series of small burns. LeoLabs tracked it closing from 350 km to under 5 km by 16 October.',
      s: [['arXiv 2611.29531', 'https://arxiv.org/abs/2611.29531'],
          ['CNN', 'https://www.cnn.com/2026/10/19/science/russian-satellite-iceye-x36-approach'],
          ['Aerotime', 'https://www.aerotime.aero/articles/russian-satellite-cosmos-2612-iceye-x36-close-approach']]
    },
    {
      d: '2026-10-05', t: 'Meteor 2-7 breaks up over Western Australia',
      c: ['russia', 'debris'],
      b: 'LeoLabs detected the fragmentation of an inactive Soviet-era weather satellite, producing tens of new fragments. The cause is unresolved - one assessment leans to collision, another to an internal energetic source.',
      s: [['EarthSky', 'https://earthsky.org/space/another-satellite-breakup-meteor-2-7-oct-5-2026/'],
          ['Ground News', 'https://ground.news/article/leolabs-detects-new-fragment-creation-event-involving-soviet-era-meteor-2-7']]
    },
    {
      d: '2026-10-18', t: 'Cosmos 2612 closes on ICEYE-X36 - the year\'s defining RPO', big: 1,
      c: ['russia', 'rpo', 'isr'],
      b: 'Closest approach at <em>06:33 UTC</em>. A preprint analysis of public element sets puts it below <em>0.79 km</em> at the 95th percentile, with a relative velocity near 0.08 m/s and <em>41.4 hours spent continuously inside 5 km</em>. The same work concludes the geometry is not compatible with natural orbital evolution and required manoeuvres by Cosmos 2612 alone. Press figures vary sharply - Vantor imagery put it about 1 km on 17 October, while Militarnyi reported 26 m - because they use different methods at different moments. ICEYE says X36 remains operational, and no damage has been confirmed. <em>NAZAR\'s own Dog-Fights page computes 39 m at this epoch</em> from the held element-set history.',
      s: [['arXiv 2611.29531', 'https://arxiv.org/abs/2611.29531'],
          ['CNN', 'https://www.cnn.com/2026/10/19/science/russian-satellite-iceye-x36-approach'],
          ['Militarnyi', 'https://militarnyi.com/en/news/russian-satellite-kosmos-2612-closes-to-within-26-meters-of-iceye-x36-during-pursuit/'],
          ['Interesting Engineering', 'https://interestingengineering.com/space/russian-satellite-makes-provocative-maneuver']]
    },
    {
      d: '2026-10-25', t: 'A Chinese satellite reportedly fires a projectile at a missile', approx: 1, big: 1,
      c: ['china'],
      b: 'Reuters, citing three people, reported in December that China attempted to intercept a ground-launched missile in flight using a projectile fired from the <em>Shiyan-33</em> satellite in late October. Whether it hit is unknown. Chinese state media describe the satellite\'s mission as space-environment research; US officials call it a weapon. A Pentagon official confirmed a Chinese space-weapons test without naming the satellite or the outcome. Adm. Samuel Paparo of US Indo-Pacific Command called it the first use of a weapon from space. <em>No official Chinese confirmation exists and no public technical detail has been released</em> - this is reported, not established.',
      s: [['Reuters via US News', 'https://www.usnews.com/news/world/articles/2026-12-04/exclusive-china-fired-satellite-weapon-at-missile-in-unprecedented-space-test-sources-say'],
          ['The War Zone', 'https://www.twz.com/space/this-chinese-satellite-just-fired-a-space-based-anti-missile-interceptor-report'],
          ['Korea Times', 'https://www.koreatimes.co.kr/world/20261205/china-fired-satellite-weapon-at-missile-in-unprecedented-space-test-sources-say']]
    },
    {
      d: '2026-10-30', t: 'NVS-03 restores NavIC to minimum operational strength', big: 1,
      c: ['india', 'gnss'],
      b: 'GSLV-F18 put the 2,250 kg NVS-03 (IRNSS-1L) into a 170 x 38,080 km transfer orbit in under twenty minutes - the twentieth GSLV flight. ISRO said the launch returned NavIC to its <em>minimum operational configuration of four satellites</em>, which is a candid way of saying how thin the constellation had become. One report has it operationalised on 3 December; others say in-orbit testing was still to come.',
      s: [['ANI', 'https://www.aninews.in/news/national/general-news/isro-places-nvs-03-satellite-in-orbit-restores-navic-to-minimum-operational-configuration20261031011359/'],
          ['SSB Crack', 'https://www.ssbcrack.com/2026/10/isro-successfully-launches-nvs-03-satellite-aboard-gslv-f18-to-revive-and-strengthen-navic-navigation-system.html'],
          ['Satellite Tracker', 'https://www.satellitetracker.in/nvs-03-launch-tracker']]
    },
    {
      d: '2026-10-31', t: 'China details its two-rocket route to the Moon',
      c: ['china'],
      b: 'Wang Xiang, deputy chief designer of the crewed programme, set out the architecture in Beijing: two Long March 10 launches sending the Lanyue lander and the Mengzhou crew ship separately, docking in lunar orbit. An uncrewed Lanyue landing rehearsal comes first. The stated target remains a crewed landing before 2030.',
      s: [['XenoSpectrum', 'https://xenospectrum.com/en/china-crewed-moon-landing-uncrewed-lander/'],
          ['MTV Lebanon', 'https://www.mtv.com.lb/en/news/1755318']]
    },
    {
      d: '2026-11-24', t: 'Pakistan\'s first astronaut reaches Tiangong', big: 1,
      c: ['pakistan', 'china'],
      b: 'Muhammad Zeeshan Ali, a Pakistan Air Force pilot, launched on Shenzhou-24 and became the <em>first foreign astronaut to board China\'s space station</em>, and the first Pakistani in orbit. He returned on Shenzhou-23 on 29 November after about five days, having run four joint Chinese-Pakistani experiments including microalgae and quinoa seeds. Two Pakistani candidates had trained in Beijing since a February 2025 agreement.',
      s: [['Space.com', 'https://www.space.com/space-exploration/human-spaceflight/pakistani-astronaut-becomes-1st-international-visitor-to-chinas-tiangong-space-station-photos'],
          ['Al Jazeera', 'https://www.aljazeera.com/news/2026/11/24/pakistans-zeeshan-ali-set-for-historic-flight-to-chinas-space-station'],
          ['China-Global South', 'https://chinaglobalsouth.com/2026/11/29/pakistan-first-astronaut-zeeshan-ali-tiangong-return/']]
    },
    {
      d: '2026-12-06', t: 'RISAT-1 falls back to Earth after fourteen years',
      c: ['india', 'debris'],
      b: 'India\'s first indigenous radar imaging satellite re-entered over the South Atlantic. <em>This was orbital decay, not a planned deorbit</em> - the spacecraft had been inactive since 2016 and drag brought it down on its own. Digantara tracked the re-entry. Several outlets link RISAT-1 to the 2016 and 2019 strikes; ISRO and the defence ministry have never confirmed that.',
      s: [['ETV Bharat', 'https://www.etvbharat.com/en/technology/isro-risat-1-what-is-risat-1-isro-radar-imaging-satellite-risat-1-reentry-pslv-c19-enn26120805789'],
          ['IDRW', 'https://idrw.org/isro-risat-1-satellite-re-enters-earth-after-14-years/']]
    },
    {
      d: '2026-12-11', t: 'Angara-1.2 flies a classified military payload',
      c: ['russia'],
      b: 'The light Angara\'s eighth flight, from Plesetsk. Roscosmos reported about 60 spacecraft orbited across 2026 and said the Angara pad at Vostochny had entered service.',
      s: [['RussianSpaceWeb', 'https://russianspaceweb.com/angara1-flight8.html'],
          ['AKM', 'https://www.akm.ru/eng/news/roscosmos-launched-60-spacecraft-into-orbit-in-2026/']]
    }
  ];

  // ── category analysis ────────────────────────────────────────────────
  var DEEP = [
    {
      k: 'china', h: 'China',
      sub: 'From demonstrating capability to, reportedly, using it',
      p: ['The arc across these two years is a programme moving from <b>showing it can</b> to, if the December reporting holds, <b>doing it</b>. In 2025 Shijian-25 refuelled another satellite in geostationary orbit - something no Western operator has matched. In June 2026 a spaceplane released a subsatellite that circled another spacecraft and came back. In late October, by Reuters\' account, Shiyan-33 fired a projectile at a ground-launched missile.',
          'Each step is individually deniable and collectively unambiguous: inspect, approach, service, and now - reportedly - strike. The civil programme ran in parallel and on schedule, with the two-rocket lunar architecture detailed on 31 October and a crewed landing still targeted before 2030.',
          'What is <b>not</b> established: any of the military intent. China describes Shiyan-33 as space-environment research and has never acknowledged the refuelling. The capability is visible in orbital behaviour; the purpose is inferred, and the inference is American.'],
      s: [['Reuters via US News', 'https://www.usnews.com/news/world/articles/2026-12-04/exclusive-china-fired-satellite-weapon-at-missile-in-unprecedented-space-test-sources-say'],
          ['China in Space', 'https://www.china-in-space.com/p/china-appears-to-have-refueled-a'],
          ['The Debrief', 'https://thedebrief.org/a-new-cold-war-is-unfolding-in-orbit-as-china-advances-satellite-surveillance/']]
    },
    {
      k: 'russia', h: 'Russia',
      sub: 'Fewer launches, sharper manoeuvres',
      p: ['Sixteen orbital launches in 2026 against China\'s 87 and America\'s 163 - and yet Russia produced the single most consequential manoeuvre of the year. Cosmos 2612\'s pursuit of ICEYE-X36 in October was, by the preprint analysis, not reproducible by natural orbital motion: it took deliberate burns to get there and 41 hours of station-keeping to stay.',
          'The Luch/Olymp lineage tells the same story in slower motion - Luch-2 has approached at least seventeen European satellites since 2023, and European officials believe communications were intercepted from more than a dozen. Those are reported claims, not confirmed findings.',
          'Meanwhile the infrastructure story is one of long horizons and thin resources: the ROS station plan presented in April does not expect its target modules until 2033, and crew rotation to the ISS continued throughout, untouched by any of this.'],
      s: [['arXiv 2611.29531', 'https://arxiv.org/abs/2611.29531'],
          ['Meduza', 'https://meduza.io/en/feature/2026/02/23/from-cold-war-interceptors-to-ukraine-how-russia-came-to-park-spy-satellites-next-to-the-west-s-most-sensitive-tech-in-orbit'],
          ['TechRepublic', 'https://www.techrepublic.com/article/news-europe-warning-russian-satellites/']]
    },
    {
      k: 'usa', h: 'United States and the Space Force',
      sub: 'A crewed Moon flyby, and a budget pivot to missile defence',
      p: ['Artemis II in April was the headline - four people around the Moon, the first beyond low Earth orbit since 1972. But the structural story of 2026 is <b>Golden Dome</b>, funded at roughly $13.8bn inside a Space Force budget near $40bn, with twenty agreements to twelve companies for space-based interceptors and a demonstration targeted for 2028.',
          'Cost estimates diverge wildly and that divergence is itself the news: the programme baseline sits near $175-185bn, while the Congressional Budget Office priced a full system around <b>$1.2 trillion</b>, with $743bn for the interceptor constellation alone - and noted the architecture had not been released in enough detail to estimate properly.',
          'On the surveillance side the US does openly what it criticises elsewhere: the March GSSAP handoff over Shijian-29 put two inspectors on opposite sides of a Chinese pair for simultaneous viewing angles.'],
      s: [['NASA', 'https://www.nasa.gov/mission/artemis-ii/'],
          ['ExecutiveGov', 'https://www.executivegov.com/articles/space-force-fy26-budget-job-cuts-stephen-purdy'],
          ['SpaceNews', 'https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/']]
    },
    {
      k: 'india', h: 'India',
      sub: 'A bad year for the rocket, a landmark year for everything else',
      p: ['Two consecutive PSLV failures - C61 in May 2025 and C62 in January 2026, costing sixteen payloads including DRDO\'s EOS-N1 hyperspectral imager - hit the vehicle whose reliability was its entire commercial proposition. NavIC, meanwhile, had thinned to the point that October\'s NVS-03 launch was described by ISRO itself as restoring the <b>minimum operational configuration of four satellites</b>.',
          'Against that, the private sector arrived properly. <b>Skyroot\'s Vikram-1 reached orbit on 18 July</b>, the first Indian private orbital launch, on the way to a $1.1bn valuation. Pixxel, Dhruva, PierSight and SatSure signed with IN-SPACe for a twelve-satellite national EO constellation. Digantara unveiled a ground-based tracking network and went on to track RISAT-1\'s re-entry in December. Sector funding reached about <b>$871m across 285 companies</b> by July, though government figures put cumulative private investment lower at $618m - the gap is methodology.',
          'On the military side, ISRO tendered three ELINT satellites under what industry sources call <b>SAMOOHA</b>, separate from the Ministry of Defence\'s 52-satellite <b>SBS-3</b> programme. The two get conflated constantly; they are different programmes with different owners.'],
      s: [['The Space Review', 'https://www.thespacereview.com/article/5140/1'],
          ['Entrepreneur India', 'https://india.entrepreneur.com/business-news/indias-spacetech-attracts-usd-871-mn-skyroot-leads-the-pack-tracxn-report'],
          ['IDRW', 'https://idrw.org/isro-seeks-private-industry-partners-to-build-three-elint-satellites-under-samooha-program/'],
          ['ANI', 'https://www.aninews.in/news/national/general-news/isro-places-nvs-03-satellite-in-orbit-restores-navic-to-minimum-operational-configuration20261031011359/']]
    },
    {
      k: 'pakistan', h: 'Pakistan',
      sub: 'Everything through Beijing - including the astronaut',
      p: ['Five satellites launched between January 2025 and April 2026, all from Chinese pads, and thirteen spacecraft in orbit of which ten rode Chinese rockets. Pakistan still has no orbital launch vehicle.',
          'The year\'s milestone was human: <b>Muhammad Zeeshan Ali flew on Shenzhou-24 in November</b> and became the first foreign astronaut aboard Tiangong - a distinction China chose to give Pakistan first, which is a diplomatic statement as much as a technical one. A Pakistani rover is also manifested on Chang\'e-8, expected around 2028.',
          'The dependency is total and openly acknowledged. What Pakistan is buying is access and prestige; what China is buying is a demonstration that its station and its launch industry serve partners the ISS never included.'],
      s: [['The Diplomat', 'https://thediplomat.com/2026/05/can-pakistan-make-its-space-program-great-again/'],
          ['Space.com', 'https://www.space.com/space-exploration/human-spaceflight/pakistani-astronaut-becomes-1st-international-visitor-to-chinas-tiangong-space-station-photos'],
          ['KeepTrack', 'https://keeptrack.space/deep-dive/pakistans-satellites']]
    },
    {
      k: 'rpo', h: 'Rendezvous and proximity operations',
      sub: 'The year the manoeuvres stopped being deniable',
      p: ['Four events define the thread. <b>Shijian-25 and Shijian-21</b> (June 2025 onward) - cooperative, between two satellites of the same operator, and the most technically advanced. <b>The GSSAP handoff over Shijian-29</b> (March 2026) - American inspectors, openly operated. <b>The Chinese spaceplane subsatellite</b> (June 2026) - release, circle, return. And <b>Cosmos 2612 against ICEYE-X36</b> (October 2026) - the only one performed against another operator\'s spacecraft without permission.',
          'That last distinction is the one that matters. Cooperative RPO between your own satellites is servicing. Doing it to someone else\'s commercial SAR satellite, for 41 hours inside 5 km, is something else - and ICEYE is a commercial operator whose imagery has been used in Ukraine.',
          'The analytical lesson for anyone tracking these: <b>a single element set cannot reconstruct a manoeuvre</b>. Propagating one post-event set backwards through a burn gives you where the satellite would have been had it never manoeuvred. NAZAR\'s own Dog-Fights page reported 471 km for the Cosmos 2612 pass from bundled elements, and 39 m once it used the published element-set history.'],
      s: [['arXiv 2611.29531', 'https://arxiv.org/abs/2611.29531'],
          ['SpaceNews', 'https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/'],
          ['Breaking Defense', 'https://breakingdefense.com/2025/03/5-chinese-satellites-practiced-dogfighting-in-space-space-force-says/']]
    },
    {
      k: 'refuel', h: 'Refuelling and servicing',
      sub: 'China did it; the West scheduled it',
      p: ['The asymmetry is stark. China appears to have transferred about <b>142 kg of hydrazine</b> between two satellites in geostationary orbit during 2025, potentially extending Shijian-21\'s life by eight years. The United States spent 2026 preparing demonstrations.',
          'The US programme is real but not yet flown: <b>Tetra-5</b> (Astroscale APS-R with Orbit Fab, transferring around 30 kg of hydrazine in GEO and then topping up at a depot) and <b>Tetra-6</b> (Northrop, supporting its GAS-T tanker). Reported timing ranges from mid-2026 to 2027 and 2028 depending on source. Northrop\'s Mission Robotic Vehicle - a servicer that installs life-extension hardware rather than refuelling - was reported launched in July 2026, though a May article still described that launch as ahead.',
          'The Space Force has approved two competing docking-interface standards, Orbit Fab\'s RAFTI and Northrop\'s PRM, which is the sort of thing that decides a decade.'],
      s: [['Air &amp; Space Forces Magazine', 'https://www.airandspaceforces.com/space-force-satellite-refueling-demos/'],
          ['DefenseScoop', 'https://defensescoop.com/2026/05/22/space-force-accelerating-work-to-operationalize-on-orbit-logistics-tech/'],
          ['China in Space', 'https://www.china-in-space.com/p/china-appears-to-have-refueled-a']]
    },
    {
      k: 'gnss', h: 'Navigation',
      sub: 'Three constellations healthy, one barely',
      p: ['<b>GPS</b> completed its ten-satellite Block III run with SV09 in January and SV10 in April. <b>BeiDou</b> activated five backup satellites on 31 March, with CSNO reporting 50 satellites in orbit and 37 in basic navigation service. <b>Galileo</b> stood at 34 launched by August with FM29 and FM30 slated for December and more in early 2027.',
          'And then <b>NavIC</b>, which spent most of the year below strength. ISRO\'s own framing of the NVS-03 launch - restoring the <b>minimum operational configuration of four satellites</b> - is the most honest statement anyone made about a navigation constellation this year. A regional system designed for seven operational satellites was running on three.',
          'Pakistan also announced Pak-SBAS, a satellite-based augmentation system, in February.'],
      s: [['Wikipedia: GPS Block III', 'https://en.wikipedia.org/wiki/GPS_Block_III'],
          ['Orbital Radar', 'https://orbitalradar.com/navigation-constellations'],
          ['ANI', 'https://www.aninews.in/news/national/general-news/isro-places-nvs-03-satellite-in-orbit-restores-navic-to-minimum-operational-configuration20261031011359/']]
    },
    {
      k: 'debris', h: 'Break-ups, collisions and debris',
      sub: 'Five fragmentations, no confirmed collisions, no answers',
      p: ['Five catalogued break-ups in roughly eleven months: <b>Luch/Olymp-1</b> (30 January, at least three fragments, in a graveyard orbit it had been responsibly moved to), <b>Starlink 34343</b> (29 March, 560 km, assessed internal), <b>Yaogan-50 (02)</b> (July-September, 43 fragments, retrograde, decades of lifetime), <b>USA 32</b> (13 September, 775 km, 38-year-old satellite) and <b>Meteor 2-7</b> (5 October, tens of fragments).',
          'The pattern is the uncomfortable part. <b>Not one has a confirmed cause.</b> Leftover propellant, ageing batteries, thermal cycling and untracked debris strikes are all plausible and none is proven. Four of the five were derelict objects nobody was operating - the ones no manoeuvre can save and no operator is watching.',
          'The ESA 2026 Space Environment Report warns that collisions could cascade to the point of making orbital regions unusable. None of this year\'s events was that. But five uncommanded fragmentations of dead hardware in under a year, in shells where drag is too weak to clean up after them, is the mechanism by which that scenario would begin.'],
      s: [['EarthSky', 'https://earthsky.org/space/another-satellite-breakup-meteor-2-7-oct-5-2026/'],
          ['Gizmodo', 'https://gizmodo.com/chinese-satellite-breaks-apart-in-rare-orbit-that-could-hold-debris-for-centuries-2000808645'],
          ['The Debrief', 'https://thedebrief.org/mystery-surrounds-destruction-of-u-s-spy-satellite-in-orbit-as-officials-assess-possible-danger-to-spacecraft/'],
          ['Wikipedia: debris events', 'https://en.wikipedia.org/wiki/List_of_space_debris_producing_events']]
    },
    {
      k: 'isr', h: 'Intelligence, surveillance and reconnaissance',
      sub: 'The commercial layer became the operational layer',
      p: ['The NRO consolidated its commercial radar buy to three suppliers - <b>Capella, ICEYE US and Umbra</b> - in August, the survivors of an original five after modelling, simulation and on-orbit assessment. HawkEye 360\'s radio-frequency geolocation contract had been extended 23 months in December 2025.',
          'The clearest signal of where this is heading is SpaceX\'s <b>$4.16bn</b> award in May for Space-Based Airborne Moving Target Indicator - tracking aircraft from orbit, a mission that used to require aircraft.',
          'That ICEYE-X36 was the target of the year\'s most aggressive proximity operation is not a coincidence. When commercial SAR becomes operationally significant, commercial satellites become objects of military interest. India moved the same way from the other end: an ELINT tender to private industry, a twelve-satellite EO constellation contracted to four startups, and a privately built tracking network.'],
      s: [['Via Satellite', 'https://www.satellitetoday.com/government-military/2026/08/05/capella-iceye-us-and-umbra-receive-nro-commercial-sar-contracts/'],
          ['Breaking Defense', 'https://breakingdefense.com/2025/12/nro-extends-contracts-for-4-providers-readies-new-acquisition-approach/'],
          ['New Space Economy', 'https://newspaceeconomy.ca/2026/08/18/what-is-the-u-s-space-force-becoming-as-its-mission-budget-and-acquisition-system-expand/']]
    },
    {
      k: 'star', h: 'Starlink, Starshield and the proliferated layer',
      sub: 'Eleven thousand satellites, and a government fleet inside it',
      p: ['Jonathan McDowell counted <b>11,208 Starlink satellites in orbit on 18 November 2026</b>, against about 13,122 launched cumulatively - the difference being deorbited and failed spacecraft. Roughly <b>241 Starshield</b> satellites fly alongside for US government customers, a figure that comes from trackers because neither SpaceX nor the government publishes one.',
          'Direct-to-cell reached around 640-650 satellites, and the FCC in October authorised a 15,000-satellite Gen2 total. The NRO describes its Starshield-derived proliferated constellation as the largest government constellation in history.',
          'SpaceX flew <b>132 of 283 orbital launches in 2026</b> - 47% of everything humanity put in orbit. The concentration is the story: one company, one vehicle family, carrying nearly half of global access to space, while also operating the largest constellation and holding a $4.16bn contract to track moving targets from orbit.'],
      s: [['KeepTrack', 'https://keeptrack.space/live-count/how-many-satellites-does-spacex-have'],
          ['Wikipedia: Starshield', 'https://en.wikipedia.org/wiki/SpaceX_Starshield'],
          ['Flight Atlas', 'https://www.flightatlas.org/history/2026/statistics']]
    }
  ];

  // ── launch tables ────────────────────────────────────────────────────
  var LAUNCH_2026 = [
    ['United States', '163', '~58%', 'SpaceX alone flew 132 - 47% of the world total'],
    ['China', '87 - 89', '~31%', 'Flight Atlas 87 to 30 Nov; Orbital Radar 89 to 9 Dec'],
    ['Russia', '16', '~6%', 'Roscosmos reports ~60 spacecraft orbited across the year'],
    ['All others', '~17', '~6%', 'Europe, India, Japan, North Korea, Iran and others'],
    ['<b>World total</b>', '<b>283</b>', '<b>100%</b>', 'To 30 November; Wikipedia lists 286 for the year so far']
  ];
  var LAUNCH_2025 = [
    ['United States', '181 - 198', '~57%', 'Range reflects whether Rocket Lab NZ and suborbital flights count'],
    ['China', '92 - 93', '~28%', 'A national record, up from 68 in 2024; Long March 3 flew 15 times'],
    ['SpaceX (of the US figure)', '170', '~52%', '165 Falcon 9 and 5 Starship'],
    ['<b>World total</b>', '<b>324 - 329</b>', '<b>100%</b>', 'McDowell 329 attempts, 321 to orbit; SpaceNews 324; BryceTech 325']
  ];

  // ── 2027 ─────────────────────────────────────────────────────────────
  var PRED = [
    {
      k: 'china', h: 'China', conf: 'high', cl: 'High confidence',
      li: ['<b>Chang\'e-7 to the lunar south pole in early 2027</b> - on the published schedule and consistent with a programme that has not missed a lunar date yet.',
           '<b>Mengzhou-1 uncrewed crew-ship test</b>, slipped from late 2026 into 2027, and the <b>triple-core Long March 10 debut</b>, now listed for 2027. Both are prerequisites for the before-2030 landing and both are now on the critical path.',
           '<b>More proximity operations, and more openly.</b> Three distinct capability demonstrations in two years - refuelling, spaceplane subsatellite inspection, and the reported Shiyan-33 intercept - is a cadence, not a sequence of one-offs.',
           '<b>Watch for</b>: whether China ever acknowledges the October test. Continued silence would itself be informative.']
    },
    {
      k: 'usa', h: 'United States and USSF', conf: 'med', cl: 'Mixed confidence',
      li: ['<b>Artemis III in 2027, but redesignated</b> - it is now a crewed low Earth orbit demonstration testing rendezvous and docking with commercial landers, not a landing. The first crewed landing is Artemis IV in 2028. Targets have moved before.',
           '<b>Golden Dome interceptor gates continue</b>, with a demonstration integrated into the architecture targeted for 2028. The funding mechanism - reconciliation rather than appropriation - makes this unusually exposed to a single political decision.',
           '<b>Tetra-5 and Tetra-6 refuelling demonstrations</b>, reported for 2027 though sources range to 2028. If Tetra-5 flies and transfers propellant, the US closes a gap China opened in 2025.',
           '<b>Watch for</b>: whether CBO\'s $1.2 trillion full-system estimate meets the programme\'s $175-185bn baseline in public. That argument has not happened yet.']
    },
    {
      k: 'india', h: 'India', conf: 'med', cl: 'Mixed confidence',
      li: ['<b>Gaganyaan G1 uncrewed</b> - ISRO\'s chairman said December 2026 as of 12 November; officials quoted on 21 November said not before February 2027. Treat 2027 as the realistic window, with G2 and G3 following.',
           '<b>PSLV return to flight.</b> The failure analysis committee\'s findings and a successful PSLV are the single most important thing on ISRO\'s 2027 calendar - two consecutive losses is a commercial problem, not just an engineering one.',
           '<b>NavIC rebuild continues.</b> Four satellites is a floor, not a constellation; expect further NVS launches.',
           '<b>SAMOOHA and SBS-3 contracts land with private industry</b>, and Skyroot begins commercial Vikram-1 operations. Indian spacetech funding passed $871m in 2026; the question for 2027 is revenue, not raises.']
    },
    {
      k: 'russia', h: 'Russia', conf: 'high', cl: 'High confidence',
      li: ['<b>Launch cadence stays near 16-20.</b> Nothing in 2026 suggests capacity to grow it.',
           '<b>Soyuz MS-30 in March 2027</b> and continued ISS crew rotation - the one part of the programme that has been immune to everything else.',
           '<b>ROS progresses slowly.</b> Target modules are not expected until 2033; 2027 will be hardware and ground infrastructure, not flight.',
           '<b>More inspector activity is likely.</b> Cosmos 2612 established that Russia will close on another operator\'s satellite and loiter. Nothing was done about it, which is the precedent that matters.']
    },
    {
      k: 'pakistan', h: 'Pakistan', conf: 'med', cl: 'Mixed confidence',
      li: ['<b>More Chinese-launched satellites</b> under the Great Wall multi-launch arrangement - the cadence has been roughly two a year.',
           '<b>No indigenous orbital launch.</b> Nothing announced suggests a vehicle before the end of the decade; Space Vision 2040 is the horizon.',
           '<b>The Chang\'e-8 rover</b> continues toward a 2028 flight, with 2027 as integration and testing.',
           '<b>Watch for</b>: whether the Tiangong visit becomes a programme or stays a single flight. A second Pakistani astronaut would signal the former.']
    },
    {
      k: 'debris', h: 'The orbital environment', conf: 'low', cl: 'Low confidence - but directional',
      li: ['<b>Expect more uncommanded fragmentations of derelict objects.</b> Five in eleven months with no confirmed cause for any of them is a base rate, and the population of ageing hardware only grows.',
           '<b>The Yaogan-50 (02) and USA 32 debris will not clear.</b> At 600-1,100 km retrograde and 775 km respectively, these are decades-long residents. Any 2027 conjunction reporting in those shells traces back to 2026.',
           '<b>Attribution improves.</b> Commercial trackers - LeoLabs, Aldoria, Slingshot, Comspoc, Vantor and now Digantara - called most of this year\'s events before any government did. That shift continues.',
           '<b>Watch for</b>: the first confirmed cause of a 2026 break-up. A year on, nobody has explained any of them, and that silence is its own finding.']
    }
  ];

  // ── rendering ────────────────────────────────────────────────────────
  function esc(s) { return String(s).replace(/&(?![a-z#]+;)/g, '&amp;'); }

  function srcLinks(list) {
    if (!list || !list.length) return '';
    return '<span class="src-lbl">Source' + (list.length > 1 ? 's' : '') + '</span> ' +
      list.map(function (x) {
        return '<a class="src" href="' + x[1] + '" target="_blank" rel="noopener noreferrer">' + x[0] + '</a>';
      }).join(' <span class="src-lbl">&middot;</span> ');
  }

  function renderNums() {
    $('wrap-nums').innerHTML = NUMS.map(function (n) {
      return '<div class="nums-card" style="--tone:' + n.t + '">' +
        '<div class="nums-k">' + n.k + '</div>' +
        '<div class="nums-v">' + n.v + '</div>' +
        '<div class="nums-s">' + esc(n.s) + '</div></div>';
    }).join('');
  }

  var active = 'all';

  function renderFilters() {
    var keys = Object.keys(CATS);
    var html = '<button class="fchip all on" data-k="all">All ' + EVENTS.length + ' events</button>';
    html += keys.map(function (k) {
      var n = EVENTS.filter(function (e) { return e.c.indexOf(k) >= 0; }).length;
      return '<button class="fchip" data-k="' + k + '" style="--tone:' + CATS[k].c + '">' +
             CATS[k].n + ' ' + n + '</button>';
    }).join('');
    html += '<span class="f-count" id="f-count"></span>';
    $('wrap-filters').innerHTML = html;
    $('wrap-filters').addEventListener('click', function (ev) {
      var b = ev.target.closest('.fchip');
      if (!b) return;
      active = b.dataset.k;
      [].forEach.call($('wrap-filters').querySelectorAll('.fchip'), function (c) {
        c.classList.toggle('on', c.dataset.k === active);
      });
      renderTimeline();
    });
  }

  var MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
             'August', 'September', 'October', 'November', 'December'];

  function renderTimeline() {
    var list = EVENTS.filter(function (e) { return active === 'all' || e.c.indexOf(active) >= 0; });
    list.sort(function (a, b) { return a.d < b.d ? -1 : a.d > b.d ? 1 : 0; });

    var out = '', year = '', month = '';
    list.forEach(function (e) {
      var y = e.d.slice(0, 4), m = e.d.slice(5, 7);
      if (y !== year) { year = y; month = ''; out += '<div class="tl-year">' + y + '</div>'; }
      if (m !== month) { month = m; out += '<div class="tl-month">' + MON[+m - 1] + ' ' + y + '</div>'; }

      var tone = CATS[e.c[0]].c;
      var day = e.approx ? 'circa' : (+e.d.slice(8, 10));
      var sub = e.approx ? MON[+m - 1].slice(0, 3) : MON[+m - 1].slice(0, 3) + ' ' + y;

      out += '<article class="ev' + (e.big ? ' big' : '') + '" style="--tone:' + tone + '">' +
        '<div class="ev-date">' + day + '<small>' + sub + '</small></div>' +
        '<div><h3 class="ev-t">' + e.t + '</h3>' +
        '<p class="ev-b">' + e.b + '</p>' +
        '<div class="ev-foot">' +
          e.c.map(function (k) {
            return '<span class="tag" style="--tt:' + CATS[k].c + '">' + CATS[k].n + '</span>';
          }).join('') +
          srcLinks(e.s) +
        '</div></div></article>';
    });

    $('wrap-tl').innerHTML = out || '<p class="sec-intro">Nothing in this category.</p>';
    $('f-count').textContent = list.length + ' of ' + EVENTS.length + ' shown';
  }

  function renderDeep() {
    $('wrap-deep').innerHTML = '<div class="grid2">' + DEEP.map(function (d) {
      return '<div class="deep" style="--tone:' + CATS[d.k].c + '">' +
        '<h3>' + d.h + '</h3>' +
        '<div class="deep-k">' + d.sub + '</div>' +
        d.p.map(function (p) { return '<p>' + p + '</p>'; }).join('') +
        '<div class="ev-foot" style="margin-top:10px">' + srcLinks(d.s) + '</div>' +
        '</div>';
    }).join('') + '</div>';
  }

  function tbl(rows, head, tone) {
    return '<div class="tbl-wrap"><table class="wtbl" style="--tone:' + tone + '">' +
      '<thead><tr>' + head.map(function (h) { return '<th>' + h + '</th>'; }).join('') + '</tr></thead>' +
      '<tbody>' + rows.map(function (r) {
        return '<tr>' + r.map(function (c, i) {
          return '<td' + (i === 1 || i === 2 ? ' class="num"' : '') + '>' + c + '</td>';
        }).join('') + '</tr>';
      }).join('') + '</tbody></table></div>';
  }

  function renderLaunch() {
    $('wrap-launch').innerHTML =
      '<p class="sec-intro">Launch counts differ between trackers because they disagree on what counts - ' +
      'failed attempts, suborbital Starship flights, deep-space missions and Rocket Lab\'s New Zealand pads ' +
      'are all treated differently. Ranges below are real disagreement between sources, not uncertainty in ' +
      'the underlying events.</p>' +
      '<h3 style="font-family:Orbitron,sans-serif;font-size:17px;margin:18px 0 9px;color:var(--c-usa)">2026 &mdash; to 30 November</h3>' +
      tbl(LAUNCH_2026, ['Operator nation', 'Launches', 'Share', 'Notes'], 'var(--c-usa)') +
      '<h3 style="font-family:Orbitron,sans-serif;font-size:17px;margin:24px 0 9px;color:var(--c-russia)">2025 &mdash; full year</h3>' +
      tbl(LAUNCH_2025, ['Operator nation', 'Launches', 'Share', 'Notes'], 'var(--c-russia)') +
      '<div class="caveat"><b>The one-company problem.</b> SpaceX flew 52% of all orbital launches in 2025 ' +
      'and 47% in 2026. No other single operator has ever held that share of global launch, and the figure ' +
      'includes neither its constellation nor its defence contracts. Any assessment of &ldquo;Western launch ' +
      'capacity&rdquo; is largely an assessment of one firm.<br><br>' +
      '<span class="src-lbl">Sources</span> ' +
      '<a class="src" href="https://www.flightatlas.org/history/2026/statistics" target="_blank" rel="noopener noreferrer">Flight Atlas 2026</a> ' +
      '<span class="src-lbl">&middot;</span> ' +
      '<a class="src" href="https://www.flightatlas.org/history/2025/statistics" target="_blank" rel="noopener noreferrer">Flight Atlas 2025</a> ' +
      '<span class="src-lbl">&middot;</span> ' +
      '<a class="src" href="https://starlust.org/2025-marked-a-record-breaking-year-for-global-space-launches-with-the-u-s-taking-the-top-spot/" target="_blank" rel="noopener noreferrer">Starlust</a> ' +
      '<span class="src-lbl">&middot;</span> ' +
      '<a class="src" href="https://en.wikipedia.org/wiki/2026_in_spaceflight" target="_blank" rel="noopener noreferrer">Wikipedia 2026</a> ' +
      '<span class="src-lbl">&middot;</span> ' +
      '<a class="src" href="https://orbitalradar.com/china" target="_blank" rel="noopener noreferrer">Orbital Radar</a></div>';
  }

  function renderPred() {
    $('wrap-pred').innerHTML =
      '<div class="caveat"><b>How to read the confidence marks.</b> <i>High</i> means a published schedule ' +
      'from a programme that has recently held its dates. <i>Mixed</i> means the intent is firm but the date ' +
      'has already moved or sources disagree. <i>Low</i> means the direction is well evidenced but the timing ' +
      'is not predictable. None of these are forecasts of things nobody has announced &mdash; they are what ' +
      'each programme has itself committed to, read against its record.</div>' +
      '<div class="grid2">' + PRED.map(function (p) {
        return '<div class="pred" style="--tone:' + CATS[p.k].c + '">' +
          '<div style="display:flex;align-items:center;gap:9px;flex-wrap:wrap">' +
          '<h3>' + p.h + '</h3><span class="conf ' + p.conf + '">' + p.cl + '</span></div>' +
          '<ul>' + p.li.map(function (l) { return '<li>' + l + '</li>'; }).join('') + '</ul>' +
          '</div>';
      }).join('') + '</div>';
  }

  // Every distinct domain cited anywhere on the page, grouped by what it is.
  var SRC_GROUPS = [
    ['Preprints and primary analysis', [
      ['arXiv 2611.29531 - Cosmos 2612 / ICEYE-X36 RPO analysis', 'https://arxiv.org/abs/2611.29531'],
      ['arXiv 2612.16610 - LEO fragmentation debris tracing', 'https://arxiv.org/abs/2612.16610'],
      ['Jim Shell - Space Domain (Yaogan-50 02 analysis)', 'https://spacedomain.substack.com/p/chinas-yaogan-50-02-space-debris'],
      ['Secure World Foundation - Global Counterspace Capabilities 2026', 'https://cdn.prod.website-files.com/66dcc6872f6ed23bce1db235/69d5402700ec843d95073a1e_SWF_Global_Counterspace_Capabilities_2026.pdf']
    ]],
    ['Agencies and official', [
      ['NASA - Artemis II', 'https://www.nasa.gov/mission/artemis-ii/'],
      ['PIB India - Axiom-4 experiments', 'https://www.pib.gov.in/PressReleasePage.aspx?PRID=2133020'],
      ['ISRO - launch missions', 'https://www.isro.gov.in/LaunchMissions.html'],
      ['Roscosmos via AKM - 2026 year in review', 'https://www.akm.ru/eng/news/roscosmos-launched-60-spacecraft-into-orbit-in-2026/']
    ]],
    ['Trade and defence press', [
      ['SpaceNews', 'https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/'],
      ['Breaking Defense', 'https://breakingdefense.com/2025/03/5-chinese-satellites-practiced-dogfighting-in-space-space-force-says/'],
      ['Defense Daily', 'https://www.defensedaily.com/capella-iceye-us-and-umbra-receive-nro-commercial-sar-contracts/intelligence-community/'],
      ['Via Satellite', 'https://www.satellitetoday.com/government-military/2026/08/05/capella-iceye-us-and-umbra-receive-nro-commercial-sar-contracts/'],
      ['Air &amp; Space Forces Magazine', 'https://www.airandspaceforces.com/space-force-satellite-refueling-demos/'],
      ['DefenseScoop', 'https://defensescoop.com/2026/05/22/space-force-accelerating-work-to-operationalize-on-orbit-logistics-tech/'],
      ['The War Zone', 'https://www.twz.com/space/this-chinese-satellite-just-fired-a-space-based-anti-missile-interceptor-report'],
      ['The Space Review', 'https://www.thespacereview.com/article/5140/1']
    ]],
    ['General press and wires', [
      ['Reuters via US News - Shiyan-33 test', 'https://www.usnews.com/news/world/articles/2026-12-04/exclusive-china-fired-satellite-weapon-at-missile-in-unprecedented-space-test-sources-say'],
      ['CNN - Cosmos 2612 approach', 'https://www.cnn.com/2026/10/19/science/russian-satellite-iceye-x36-approach'],
      ['Al Jazeera - Zeeshan Ali', 'https://www.aljazeera.com/news/2026/11/24/pakistans-zeeshan-ali-set-for-historic-flight-to-chinas-space-station'],
      ['Dawn - Pakistan EO-2', 'https://www.dawn.com/news/1995020'],
      ['ANI - NVS-03', 'https://www.aninews.in/news/national/general-news/isro-places-nvs-03-satellite-in-orbit-restores-navic-to-minimum-operational-configuration20261031011359/'],
      ['Business Standard - SBS-3', 'https://www.business-standard.com/amp/external-affairs-defence-security/news/india-defence-satellites-sbs3-surveillance-isro-china-pakistan-iok-125063000690_1.html'],
      ['Space.com', 'https://www.space.com/space-exploration/human-spaceflight/pakistani-astronaut-becomes-1st-international-visitor-to-chinas-tiangong-space-station-photos'],
      ['Gizmodo - Yaogan-50 (02)', 'https://gizmodo.com/chinese-satellite-breaks-apart-in-rare-orbit-that-could-hold-debris-for-centuries-2000808645'],
      ['EarthSky - break-up coverage', 'https://earthsky.org/space/another-satellite-breakup-meteor-2-7-oct-5-2026/'],
      ['Meduza - Russian inspector satellites', 'https://meduza.io/en/feature/2026/02/23/from-cold-war-interceptors-to-ukraine-how-russia-came-to-park-spy-satellites-next-to-the-west-s-most-sensitive-tech-in-orbit'],
      ['The Diplomat - Pakistan space', 'https://thediplomat.com/2026/05/can-pakistan-make-its-space-program-great-again/'],
      ['Militarnyi', 'https://militarnyi.com/en/news/russian-satellite-kosmos-2612-closes-to-within-26-meters-of-iceye-x36-during-pursuit/']
    ]],
    ['Trackers, databases and individual analysts', [
      ['Flight Atlas - launch statistics', 'https://www.flightatlas.org/history/2026/statistics'],
      ['KeepTrack - deep dives and notices', 'https://keeptrack.space/deep-dive/pakistans-satellites'],
      ['Orbital Radar - constellations', 'https://orbitalradar.com/navigation-constellations'],
      ['China in Space - refuelling analysis', 'https://www.china-in-space.com/p/china-appears-to-have-refueled-a'],
      ['Space Bandits - Indian startups', 'https://spacebandits.io/countries/india'],
      ['Wikipedia - space debris producing events', 'https://en.wikipedia.org/wiki/List_of_space_debris_producing_events'],
      ['Wikipedia - 2026 in spaceflight', 'https://en.wikipedia.org/wiki/2026_in_spaceflight']
    ]],
    ['Indian defence and industry press', [
      ['IDRW - SAMOOHA ELINT tender', 'https://idrw.org/isro-seeks-private-industry-partners-to-build-three-elint-satellites-under-samooha-program/'],
      ['Entrepreneur India - spacetech funding', 'https://india.entrepreneur.com/business-news/indias-spacetech-attracts-usd-871-mn-skyroot-leads-the-pack-tracxn-report'],
      ['ETV Bharat - RISAT-1 re-entry', 'https://www.etvbharat.com/en/technology/isro-risat-1-what-is-risat-1-isro-radar-imaging-satellite-risat-1-reentry-pslv-c19-enn26120805789'],
      ['Raksha Anirveda - SBS-3 and industry', 'https://raksha-anirveda.com/indias-sbs-3-programme-a-test-case-for-private-industrys-active-engagement/']
    ]]
  ];

  function renderSrc() {
    $('wrap-src').innerHTML = '<div class="grid2">' + SRC_GROUPS.map(function (g, i) {
      var tones = ['var(--c-rpo)', 'var(--c-pakistan)', 'var(--c-usa)', 'var(--c-russia)', 'var(--c-refuel)', 'var(--c-india)'];
      return '<div class="deep" style="--tone:' + tones[i % tones.length] + '">' +
        '<h3 style="font-size:15px">' + g[0] + '</h3>' +
        '<ul style="padding-left:17px;margin-top:8px">' + g[1].map(function (s) {
          return '<li style="font-size:13.4px"><a class="src" href="' + s[1] + '" target="_blank" rel="noopener noreferrer">' + s[0] + '</a></li>';
        }).join('') + '</ul></div>';
    }).join('') + '</div>';
  }

  function renderFoot() {
    $('wrap-foot').innerHTML =
      '<b>About this page.</b> Compiled 13 December 2026 from NAZAR\'s ticker archive and open-web ' +
      'reporting. It covers 1 January 2025 to 13 December 2026, so late-December events are not in it. ' +
      'Launch totals run to 30 November 2026 and will have risen.<br><br>' +
      'Reported claims are marked as reported throughout. Several of the year\'s most significant items &mdash; ' +
      'the Shiyan-33 test, the Shijian-25 refuelling, the causes of all five break-ups &mdash; rest on ' +
      'anonymous sourcing or on inference from orbital behaviour, and none has been officially confirmed by ' +
      'the operator concerned. Where this page says something happened, it means it was reported by the ' +
      'outlets linked beside it.<br><br>' +
      '<a href="news-archive.html">&larr; back to the Ticker Tape Archive</a>';
  }

  function boot() {
    renderNums();
    renderFilters();
    renderTimeline();
    renderDeep();
    renderLaunch();
    renderPred();
    renderSrc();
    renderFoot();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

  window.__wrap = { events: EVENTS, cats: CATS, deep: DEEP, pred: PRED };
})();

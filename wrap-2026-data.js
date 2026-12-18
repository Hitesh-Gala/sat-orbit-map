/* NAZAR - 2026 Wrap-Up : the content.
 *
 * Rendering lives in wrap-2026.js; this file is nothing but prose, figures
 * and links, so that correcting a fact never means touching the renderer.
 *
 * Markup inside body strings, handled by fmt() in the renderer:
 *   @@5 Dec@@        a date chip - these are what carry the chronology
 *   [text](url)      an inline reference.  The words themselves are the
 *                    link; hovering shows the URL, clicking opens a new tab
 *   **bold**         emphasis
 *
 * House rules:
 *   - every claim that is not a launch record carries a link, inline, on the
 *     words that make the claim;
 *   - launch dates, vehicles and outcomes come from the Launch Library (The
 *     Space Devs), pulled 14 Dec 2026 - 371 launches across the window.  That
 *     is the same open database most launch trackers run on;
 *   - reported-but-unconfirmed is written as reported.  On a page that covers
 *     weapons tests and refuelling nobody has acknowledged, the difference
 *     between "China did" and "Reuters reported, citing three people" is the
 *     entire point.
 */
(function () {
  'use strict';

  // Links used often enough to be worth a short name.
  var LL   = 'https://thespacedevs.com/llapi';
  var W26  = 'https://en.wikipedia.org/wiki/2026_in_spaceflight';
  var W25  = 'https://en.wikipedia.org/wiki/2025_in_spaceflight';
  var NSF  = 'https://nextspaceflight.com/launches/';

  // ── the thirteen months ──────────────────────────────────────────────
  // s: [total, US, China, Russia, Europe, India, Japan, failures]
  var MONTHS = [
    {
      id: '2025-12', label: 'December 2025', short: 'Dec', yr: '2025',
      kicker: 'Two reusable first flights, two national failures',
      s: [41, 18, 16, 2, 2, 1, 1, 2],
      tag: 'China flies two new reusable rockets in one month. Japan loses a navigation satellite. The Shijian-29 pair reaches orbit on the second-to-last day.',
      body: [
        'The year ended at a sprint. Forty-one orbital launches in thirty-one days made December 2025 one of the busiest months in the history of spaceflight, and the interesting part was not the count but who was flying. On @@3 Dec@@ LandSpace flew **Zhuque-3** on its demonstration flight and put it in orbit — a stainless-steel, methane-fuelled vehicle built for recovery, from a private Chinese company. Twenty days later, on @@23 Dec@@, the state sector answered with the **Long March 12A**, which [reached orbit on its first reusable attempt but failed the landing](https://www.astronomy.com/whats-launching-this-week/china-to-debut-long-march-12a-in-year-end-flight/). Two Chinese reusable first flights in one month is not a coincidence; it is a programme.',
        'The failures came in a pair, and both hurt. On @@22 Dec@@ Japan\'s **H3** lost **Michibiki 5 (QZS-5)**, a Quasi-Zenith navigation satellite — a navigation payload destroyed on a vehicle that had been building a clean record. The next day, @@23 Dec@@, South Korea\'s Innospace lost **HANBIT-Nano** on its first commercial flight. Two Asian space programmes, two very different stages of maturity, both setbacks inside forty-eight hours.',
        'Underneath the headlines, the megaconstellation machine ran flat out. Chinese **SatNet** groups flew on @@6 Dec@@ (Long March 8A), @@11 Dec@@ (Long March 12) and @@25 Dec@@ (Long March 8A); Amazon\'s Kuiper — rebranded **Amazon Leo** — went up on an Atlas V on @@16 Dec@@, and Europe put **Galileo FM33 and FM34** on an Ariane 62 on @@17 Dec@@. India flew an **LVM-3** on @@24 Dec@@ carrying AST SpaceMobile\'s BlueBird 6, a reminder that ISRO\'s heavy lifter now sells commercially even when its workhorse does not.',
        'Military and intelligence traffic was heavy and almost entirely unremarked. **NROL-77** flew on a Falcon 9 on @@9 Dec@@; China launched **Yaogan 47** and **TJSW-22** the same day, **TJSW-23** on a Long March 5 on @@20 Dec@@, the **Fengyun-4C** weather satellite on @@26 Dec@@ and **Tianhui 7** on @@30 Dec@@. Russia, with two launches all month, put up the radar satellite **Obzor-R No.1** on @@25 Dec@@ and the **AIST-2T** pair on @@28 Dec@@.',
        'And then, on @@30 Dec@@, almost the last flight of the year: a Long March 7A carrying **Shijian-29A and 29B** to geostationary orbit at 73.0°E. Chinese sources described the mission as [verifying new technology for space target detection](https://www.spacedaily.com/reports/China_launches_twin_Shijian_29_satellites_to_test_space_target_detection_tech_999.html) — satellites whose job is watching other satellites. Nobody paid it much attention at the time. Within three months two American inspectors would be flying a [coordinated observation pattern around them](https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/), and the pair would become one of the defining stories of 2026.'
      ],
      ind: [
        'The business year ended the way the launch year did: with money moving toward things that watch. On @@16 Dec@@ Bengaluru’s **Digantara** closed a [$50 million Series B](https://techcrunch.com/2025/12/16/indias-digantara-raises-50m-for-space-based-missile-defence-tech) and said plainly what it was for — carrying the company from tracking debris and satellites into **space-based missile detection**. Reports put the post-money valuation around [$200 million](https://entrackr.com/decoding/spacetech-startup-digantara-hits-200-mn-valuation-after-series-b-funding-11056913) and the plan at fifteen surveillance satellites and two missile-tracking spacecraft across 2026–27. The sources **disagree on who led it**: Entrackr names Reliance with 360 One, SBI Ventures and Ronnie Screwvala alongside Peak XV and Kalaari; [another account](https://thedeeptech.in/article/digantara-space-situational-awareness) puts 360 ONE Asset at the front. Both agree on the number and on the direction of travel.',
        'Earlier that month **Agnikul Cosmos** took [$17 million](https://evertiq.com/news/2025-12-04-indian-startup-agnikul-cosmos-raises-17-million), reported elsewhere as ₹150 crore at roughly a $500 million valuation. And on @@24 Dec@@ an **LVM3** carried AST SpaceMobile’s **BlueBird 6** — ISRO’s heavy lifter flying a foreign commercial payload, a thread that comes back in February when that satellite unfolds its antenna.'
      ],
      world: [
        'The reusable-vehicle race was no longer a two-horse affair. LandSpace’s **Zhuque-3** and the state sector’s **Long March 12A** both flew for the first time inside three weeks — covered in the narrative above — which put four countries, not two, into the business of trying to land a stage.'
      ]
    },
    {
      id: '2026-01', label: 'January 2026', short: 'Jan', yr: '2026',
      kicker: 'Three failures in six days, and a dead Russian satellite comes apart',
      s: [25, 16, 8, 0, 0, 1, 0, 3],
      tag: 'India loses sixteen payloads. China loses a Long March and a commercial first flight. Luch/Olymp-1 fragments in its graveyard orbit.',
      body: [
        'January was the worst month for launch reliability in recent memory, and the failures were spread across three countries in six days. On @@12 Jan@@ India\'s **PSLV-C62** flew its first two stages normally and then [suffered disturbances at the end of the third stage](https://starlust.org/isr-os-pslv-launch-fails-after-third-stage-anomaly-16-payloads-lost/), losing **EOS-N1 (Anvesha)** — a DRDO hyperspectral imager — along with fifteen co-passengers. It was the [second consecutive PSLV failure](https://www.thespacereview.com/article/5140/1) after C61 in May 2025, on a vehicle whose selling point had always been that it simply worked. ISRO convened a failure analysis committee.',
        'Four days later, on @@16 Jan@@, a **Long March 3B/E** failed with **Shijian 32** aboard — a rare loss for China\'s most-flown vehicle family. The day after that, on @@17 Jan@@, Galactic Energy lost the demonstration flight of its new **Ceres-2**. Three national programmes, three different kinds of failure, one week.',
        'The month\'s other loss happened quietly and without a rocket. On @@30 Jan@@ **Luch/Olymp-1** — Russia\'s first geostationary eavesdropping satellite, launched in 2014 and notorious for [parking alongside Western communications spacecraft](https://keeptrack.space/deep-dive/luch-olymp-geo-prowlers) — [broke apart in the graveyard orbit it had been responsibly moved to](https://www.space.com/space-exploration/launches-spacecraft/russian-inspector-satellite-appears-to-break-apart-in-orbit-raising-debris-concerns) three months earlier. At least three fragments were tracked by Aldoria. Jonathan McDowell suggested an external debris impact as a possible cause. It was the first of five uncommanded fragmentations in 2026, and like the other four, it has never been explained.',
        'The rest of the month was routine and revealing. **GPS III SV09** flew on a Falcon 9 on @@28 Jan@@, the ninth of ten Block III navigation satellites. **NROL-105** went up on @@17 Jan@@. China launched **Yaogan 50-01** on @@13 Jan@@ — the first of a series whose second member would fragment in July — plus SatNet groups on @@13 Jan@@ and @@19 Jan@@, and Algeria\'s **AlSat 3A** and **3B** on @@15 Jan@@ and @@31 Jan@@ on Long March 2Cs, a quiet example of Chinese launch diplomacy.',
        'Two commercial milestones went by almost unnoticed. On @@3 Jan@@ a Falcon 9 placed Italy\'s **CSG-3** radar satellite in orbit, completing a Cosmo-SkyMed generation; on @@22 Jan@@ Rocket Lab flew the first **Open Cosmos** constellation launch, and on @@30 Jan@@ Korea\'s **NeonSat-1A**. Blue Origin flew **New Shepard NS-38** on @@22 Jan@@, and on @@11 Jan@@ a Falcon 9 carried NASA\'s **Pandora** exoplanet observatory on a rideshare.',
        'In India, away from the launch pad, four private firms — **Pixxel, Dhruva Space, PierSight and SatSure** — [signed with IN-SPACe to build and operate a twelve-satellite Earth-observation constellation](https://spacebandits.io/countries/india). In the same month that ISRO\'s rocket failed, the Indian private sector was handed operational capacity rather than component contracts. Both things were true at once, and the second would matter more by July.'
      ],
      ind: [
        'The month India decided its next Earth-observation system would be **built by companies, not by the agency**. On @@21 Jan@@ a consortium led by **Pixxel** — with **Dhruva Space**, **PierSight** and **SatSure** — signed with IN-SPACe to [design, build, own and operate India’s national EO satellite system](https://seraphim.vc/news/pixxel-earth-observation-satellite-constellation/) under a public–private partnership: **twelve satellites** spanning very-high-resolution optical, multispectral, SAR and hyperspectral, reported at over **₹1,200 crore across five years**, with the first four targeted for early 2027. Read against the usual pattern — ISRO builds, industry supplies parts — this inverts the relationship: the companies own the spacecraft and sell the data back.',
        'Nine days earlier the launch side got its own vote of confidence. **EtherealX**, also of Bengaluru, raised a [$20.5 million Series A](https://inc42.com/buzz/etherealx-bags-20-5m-to-advance-reusable-rocket-development/) co-led by TDK Ventures and BIG Capital, at a reported $80.5 million valuation, for **Razor Crest Mk-1** — a *fully* reusable medium-lift vehicle, commercial service targeted for 2028. Nothing of it has flown. What the round buys is the right to attempt the hard version first.'
      ]
    },
    {
      id: '2026-02', label: 'February 2026', short: 'Feb', yr: '2026',
      kicker: 'A Chinese spaceplane goes back up; America launches two inspectors',
      s: [19, 14, 2, 2, 1, 0, 0, 0],
      tag: 'GSSAP 7 and 8 on a Vulcan. China\'s reusable spaceplane returns to orbit. Russia puts nine Kosmos satellites up at once.',
      body: [
        'February was the quietest month of the year by launch count and one of the most consequential by payload. On @@7 Feb@@ a Long March 2F/G carried China\'s **reusable space vehicle** — the spaceplane — back to orbit. It had flown before and told nobody what it did. This flight would be different: four months later it would [release a subsatellite that manoeuvred around another Chinese spacecraft and returned](https://thedebrief.org/a-new-cold-war-is-unfolding-in-orbit-as-china-advances-satellite-surveillance/).',
        'On @@12 Feb@@ — a strangely crowded day, with four orbital launches from four countries — a **ULA Vulcan VC4S** flew **USSF-87**, carrying [**GSSAP 7 and 8**](https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/) to the geosynchronous belt. The Geosynchronous Space Situational Awareness Program is America\'s fleet of inspector satellites: spacecraft whose declared purpose is manoeuvring close to other people\'s hardware to look at it. The United States does openly what it criticises others for doing quietly, and these two were about to demonstrate exactly that.',
        'The same day, Pakistan\'s **PRSC-EO2** went up on a Chinese **Smart Dragon 3** — [SUPARCO\'s second indigenous electro-optical satellite](https://www.dawn.com/news/1995020), on a Chinese rocket, as all but three of Pakistan\'s thirteen orbital payloads have been. Europe flew **Amazon Leo LE-01** on an **Ariane 64** that same @@12 Feb@@, and Russia put up the **Elektro-L No.5** weather satellite on a Proton-M. Four nations, four launches, one day.',
        'A week earlier, on @@5 Feb@@, a Soyuz 2.1b/Fregat-M had placed **Kosmos 2600 through 2608** in orbit in a single launch — nine Russian military satellites at once, the kind of deployment that moves a national fleet count without moving a launch count.',
        '**Crew-12** flew to the ISS on @@13 Feb@@, routine in a way that is easy to forget was once extraordinary. On @@15 Feb@@ Pakistan announced **Pak-SBAS**, a satellite-based augmentation system for navigation — a small item that belongs in the same story as the astronaut who would fly in November. On @@23 Feb@@ Meduza published [a long reconstruction of how Russia came to park eavesdropping satellites beside the West\'s most sensitive spacecraft](https://meduza.io/en/feature/2026/02/23/from-cold-war-interceptors-to-ukraine-how-russia-came-to-park-spy-satellites-next-to-the-west-s-most-sensitive-tech-in-orbit) — three weeks after Luch/Olymp-1 fell apart, and eight months before Cosmos 2612 made the same point in person.',
        'The month closed on @@28 Feb@@ with Rocket Lab flying **DART AE** on a HASTE suborbital mission — hypersonic test work, a line of business that barely existed three years ago and now flies regularly. SpaceX, meanwhile, launched Starlink fourteen times in nineteen days.',
        'And the rest of February was one company. **Eleven of the month\'s nineteen launches were Falcon 9s carrying Starlink** — on @@2 Feb@@, @@7 Feb@@, @@11 Feb@@, @@15 Feb@@, @@16 Feb@@, @@20 Feb@@, @@21 Feb@@, @@22 Feb@@, @@24 Feb@@, @@25 Feb@@ and @@27 Feb@@. That is 58% of all global orbital launch in a calendar month, flown by one firm, to populate its own constellation. No statistic on this page makes the concentration point more plainly.',
        'February is worth re-reading backwards. Three of those nineteen launches — the spaceplane, the GSSAP pair, and Kosmos 2600-2608 — were about watching, approaching or being approached. At the time they read as housekeeping.'
      ],
      ind: [
        '**Digantara** turned its December round into a foreign government customer, signing with Singapore’s defence science agency **DSTA** to [co-develop space situational awareness software](https://www.telemetry.today/news/digantara-raises-50m-series-b-and-partners-with-singapore-s-dsta). An Indian startup selling SSA tooling to another state’s defence establishment is a different kind of export from selling imagery — it is selling a *judgement layer*, and those contracts tend to persist.'
      ],
      world: [
        '**BlueBird 6** — the AST SpaceMobile satellite India’s LVM3 had lifted on @@24 Dec@@ — [unfolded its phased-array antenna in orbit](https://www.rvmobileinternet.com/mid-2026-satellite-mobile-internet-update-new-glenn-explosion-derails-amazon-leo-ast-spacemobile-spacex-begins-starlink-v3-testing/), the deployment the whole direct-to-phone business model rests on. AST set a goal of **45 to 60 satellites in orbit by the end of 2026**. It would not get close, and the reason arrives in April.'
      ]
    },
    {
      id: '2026-03', label: 'March 2026', short: 'Mar', yr: '2026',
      kicker: 'Two inspectors change position; Shiyan-33 quietly reaches orbit',
      s: [30, 19, 8, 2, 0, 0, 1, 1],
      tag: 'GSSAP executes a GEO handoff over Shijian-29. Yaogan 50-02 launches. So does Shiyan-33 — seven months before it reportedly fires at a missile.',
      body: [
        'Between @@14 Mar@@ and @@18 Mar@@, the two American inspectors launched in February did something that commercial trackers could see and describe. **USA 324 and USA 325** [executed a handoff](https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/), passing observation of China\'s **Shijian-29A and 29B** between them and taking up positions east and west of the pair so the two Chinese satellites could be viewed from opposite angles simultaneously. Comspoc reported it from commercial tracking data. It is the clearest public glimpse anyone got all year of how the surveillance game is actually played in geostationary orbit — and it was played against satellites China had described as space-surveillance technology demonstrators. Both sides were watching watchers.',
        'On @@15 Mar@@ a Long March 6A placed **Yaogan 50-02** into a retrograde orbit — uncommon, and chosen deliberately, because it means flying against the direction of almost all other traffic. Four months later the satellite would shed fragments into exactly that orbit, where they will stay for decades. Nothing about the launch suggested it.',
        'On @@27 Mar@@, with no fanfare at all, a Long March 2C/YZ-1S carried **Shiyan-33** to orbit. Chinese state media describe the Shiyan series as scientific experiments related to space-environment exploration. In December, [Reuters would report — citing three people](https://www.usnews.com/news/world/articles/2026-12-04/exclusive-china-fired-satellite-weapon-at-missile-in-unprecedented-space-test-sources-say) — that this satellite fired a projectile at a ground-launched missile in late October. That is reporting, not confirmation, and no technical detail has been released by anyone. But the satellite went up in March, and anyone reading the launch log in March had no way to know.',
        'The month\'s failure came on @@5 Mar@@, when Japan\'s **KAIROS** was lost on its third flight — Space One\'s small launcher still without a success. Against that, @@12 Mar@@ brought a win for American small launch when **Firefly Alpha** flew *Stairway to Seven* successfully, and @@30 Mar@@ saw China\'s **Kinetica 2** fly a demonstration mission carrying a prototype of the **Qingzhou** cargo spacecraft.',
        'The rest was volume: **Starlink** throughout, Chinese **SatNet** on @@12 Mar@@, **Shiyan 30 03-04** the same day, ten **CentiSpace-1** navigation-augmentation satellites on @@22 Mar@@, **SuperView Neo** on @@25 Mar@@. Russia flew **Progress MS-33** to the ISS on @@22 Mar@@ and sixteen **Rassvet-3** satellites on @@23 Mar@@. Rocket Lab had a four-Electron month. On @@29 Mar@@, unnoticed, [**Starlink 34343** broke up at about 560 km](https://earthsky.org/space/starlink-satellite-breaks-up-debris-artemis-risk/); LeoLabs assessed the cause as internal to the spacecraft rather than a collision. Fragmentation number two of five.'
      ],
      ind: [
        'Propulsion was the month’s theme. **Bellatrix Aerospace** closed a [$20 million pre-Series B led by Cactus Partners](https://founderpin.com/top-10-space-startups-in-india-to-watch-in-2026/) — and the demand side showed up in the same window, with **GalaxEye** contracting Bellatrix to supply electric propulsion for **thirty** second-generation OptoSAR satellites. An Indian constellation buying Indian thrusters at that volume is the first sign of a supply chain rather than a set of unrelated startups.',
        '**Manastu Space** was picked to supply propulsion for **GATISat**, a 150 kg satellite bus developed with **Astrome** and **TakeMe2Space** — three companies from the Indi-Space roster building one spacecraft between them, which is the configuration the ecosystem had been promising for years and rarely delivered.'
      ]
    },
    {
      id: '2026-04', label: 'April 2026', short: 'Apr', yr: '2026',
      kicker: 'Four people go round the Moon; Cosmos 2612 reaches orbit',
      s: [33, 18, 8, 5, 1, 0, 0, 2],
      tag: 'Artemis II — the first crewed flight beyond low Earth orbit since 1972. New Glenn fails. Russia debuts Soyuz-5 and launches the satellite that will stalk ICEYE-X36.',
      body: [
        'On @@1 Apr@@ an SLS lifted off from Pad 39B carrying **Reid Wiseman, Victor Glover, Christina Koch and Jeremy Hansen** on a free-return trajectory around the Moon. [**Artemis II**](https://www.nasa.gov/mission/artemis-ii/) was the first crewed flight beyond low Earth orbit since Apollo 17 in December 1972 — a gap of fifty-three years — and the first time humans had flown SLS and Orion at all. Closest approach came on @@6 Apr@@ at roughly 4,067 miles above the far side. They splashed down on @@10 Apr@@ after about nine days. It was, by a distance, the most important thing that happened in space in 2026, and it worked.',
        'Eighteen days later the American launch industry was reminded that nothing is routine. On @@19 Apr@@ **New Glenn** failed on its third flight carrying **BlueBird 7** for AST SpaceMobile — Blue Origin\'s first loss after a maiden flight that reached orbit in January 2025 and a second that [landed its booster and sent NASA\'s ESCAPADE probes toward Mars](https://aerospacetoday.net/2025-in-review-blue-origin-from-earth-to-mars-and-toward-the-moon/). On @@3 Apr@@ China\'s Space Pioneer had already lost the demonstration flight of **Tianlong-3**, its answer to Falcon 9.',
        'Russia had its busiest month of the year — five launches — and the most interesting was the quietest. On @@16 Apr@@ a Soyuz 2.1b/Volga placed **Kosmos 2609 through 2614** in orbit. One of those six was **Cosmos 2612**. Six months later it would [close to within a kilometre of a Finnish commercial radar satellite and stay there for forty-one hours](https://arxiv.org/abs/2611.29531). On @@30 Apr@@ Russia flew the demonstration flight of **Soyuz-5**, its first genuinely new launch vehicle in years, and on @@23 Apr@@ an Angara 1.2 carried **Kosmos 2615-2618**.',
        '@@21 Apr@@ brought **GPS III SV10** on a Falcon 9 — the tenth and last Block III satellite, completing the constellation refresh and [the second to carry a laser retroreflector array](https://en.wikipedia.org/wiki/GPS_Block_III) for independent orbit determination. Three days later, on @@24 Apr@@, the Space Force issued [twenty agreements to twelve companies worth up to $3.2 billion](https://www.airandspaceforces.com/space-force-satellite-refueling-demos/) for the space-based interceptor layer of **Golden Dome**. The budget year\'s defining programme was now under contract.',
        'Pakistan\'s **PRSC-EO3** flew from Taiyuan on @@25 Apr@@. **Falcon Heavy** placed **ViaSat-3 F3** on @@29 Apr@@. Amazon Leo flew three times in the month, on an Atlas V twice and an Ariane 64 once. And China kept building: SatNet on @@8 Apr@@ and @@24 Apr@@, SpaceSail polar groups, **Daqi-2** atmospheric monitoring on @@17 Apr@@, Jilin-1 imaging on @@14 Apr@@.'
      ],
      ind: [
        'A quiet month for money and a busy one for hardware. The Gaganyaan programme completed a **crew module air-drop test on @@10 Apr@@** and began integrating **Vyommitra**, the half-humanoid robot that will ride the first uncrewed flight, into the G1 crew module on @@28 Apr@@ — steps toward a mission whose date moved twice more before the year was out.',
        'A sector survey that month counted [more than 300 commercial space organisations in India](https://newspaceeconomy.ca/2026/04/20/indias-space-sector-300-commercial-organizations-shape-a-new-industry-in-2026/). By August the figure being quoted was [around 440 registered space-tech startups](https://cxotoday.com/media-coverage/ispa-year-end-note-for-indian-space-sector-2026/). Treat both as counts of *registrations*, not of companies with revenue — the gap between those two numbers is the most important unmeasured quantity in Indian space.'
      ],
      world: [
        'The month the Western launch market lost a year. On @@19 Apr@@ Blue Origin’s **New Glenn** flew its third mission and [put AST SpaceMobile’s BlueBird 7 into too low an orbit](https://techcrunch.com/2026/04/19/blue-origins-new-glenn-put-a-customer-satellite-in-the-wrong-orbit-during-its-third-launch/) when the upper stage underperformed on its second vacuum burn; the satellite was written off to re-entry. The booster, remarkably, **flew and landed for a second time** — the vehicle’s first reuse, on the flight that failed. The FAA then [grounded New Glenn](https://satnews.com/2026/04/30/faa-grounds-blue-origin-following-new-glenn-upper-stage-failure-and-facility-anomaly/) pending a mishap investigation, and a **separate on-pad explosion at LC-36 in May** destroyed another booster with 48 LeoSat satellites aboard. Amazon’s Leo constellation and AST’s both ran on New Glenn. Both lost their deployment schedule in six weeks.'
      ]
    },
    {
      id: '2026-05', label: 'May 2026', short: 'May', yr: '2026',
      kicker: 'A clean month, and the biggest contract of the year',
      s: [23, 14, 8, 0, 1, 0, 0, 0],
      tag: 'Zero failures. Starship flies again. SpaceX wins $4.16bn to track aircraft from orbit. Shenzhou 23 goes to Tiangong.',
      body: [
        'May was the first month of 2026 without a single launch failure, and the quietest Russia had all year — not one orbital launch. Twenty-three flights, every one successful.',
        'The month\'s largest event was a contract rather than a rocket. On @@29 May@@ Space Systems Command awarded SpaceX [**$4.16 billion for Space-Based Airborne Moving Target Indicator**](https://newspaceeconomy.ca/2026/08/18/what-is-the-u-s-space-force-becoming-as-its-mission-budget-and-acquisition-system-expand/) — tracking aircraft in flight from orbit, a mission that until recently required other aircraft. Combined with the Starshield constellation and 46% of global launch, it put an extraordinary amount of American space capability inside one company.',
        'On @@22 May@@ **Starship Flight 12** flew successfully — the programme steadying after a difficult 2025. On @@24 May@@ China launched **Shenzhou 23** on a Long March 2F/G, and on @@11 May@@ **Tianzhou-10** had already carried cargo to Tiangong on a Long March 7. The Chinese station now runs on a rhythm as unremarkable as the ISS\'s.',
        'Chinese launch in May was dominated by constellations: **SpaceSail polar groups 8 and 9** on @@12 May@@ and @@17 May@@, SatNet test satellites on @@30 May@@, five satellites on a Kinetica 1 on @@15 May@@. **Zhuque-2E Block 2** flew a mass simulator on @@14 May@@ — LandSpace iterating in public. On @@26 May@@ a Long March 7A carried **TJSW-24** to geostationary orbit, another in the cover-designated series that Western analysts read as signals intelligence and China describes as communications technology verification.',
        'Elsewhere: **NROL-172** on @@12 May@@, **CRS SpX-34** to the ISS on @@15 May@@, Korea\'s **CAS500-2** on a Falcon 9 rideshare on @@3 May@@, and on @@19 May@@ a Vega-C carried **SMILE**, the ESA-Chinese joint mission to study how the solar wind couples to Earth\'s magnetosphere — a reminder that European-Chinese science cooperation continued all year underneath everything else.'
      ],
      ind: [
        'The month India got a unicorn and a world first. **Skyroot Aerospace** raised about [$60 million at a $1.1 billion valuation](https://en.wikipedia.org/wiki/Skyroot_Aerospace), co-led by GIC and Sherpalo — **India’s first space-tech unicorn**, and notably one that had not yet put anything in orbit. That came two months later.',
        'On @@3 May@@ **GalaxEye** launched [Mission Drishti](https://satnews.com/2026/05/03/galaxeye-successfully-launches-mission-drishti-optosar-satellite/), billed as the world’s first commercial **OptoSAR** satellite — high-resolution multispectral imaging and synthetic aperture radar on one ~190 kg spacecraft, the largest privately built Indian Earth observation satellite, flown as a rideshare on a Falcon 9 from Vandenberg. Combining optical and radar on a single bus is a genuine engineering claim, not a marketing one: it removes the registration problem between two datasets by never creating it. The company is targeting ten by 2030.',
        '**Dhruva Space** took a [₹105 crore grant from the RDI fund](https://spacebandits.io/countries/india) for **Project Garud**, a 500 kg satellite platform — the heaviest class any Indian private firm had been funded to build.'
      ],
      world: [
        'SpaceX flew **Starship Flight 12 on @@22 May@@**, the first flight of the **V3** vehicle. The year’s Starship programme would end at [fifteen launches, ten successful and five not](https://en.wikipedia.org/wiki/SpaceX_Starship) — a success rate that would end most programmes and which this one treats as the cost of iterating in public.'
      ]
    },
    {
      id: '2026-06', label: 'June 2026', short: 'Jun', yr: '2026',
      kicker: 'A spaceplane releases something that circles another satellite',
      s: [29, 17, 10, 0, 1, 0, 1, 0],
      tag: 'China rehearses inspection and recovery in orbit. ISRO tenders an ELINT constellation. VICTUS HAZE flies. Japan debuts the H3-30.',
      body: [
        'Sometime in June, the Chinese spaceplane that had launched in February [released a small satellite which manoeuvred close to another Chinese spacecraft, circled it, and then returned toward the spaceplane](https://thedebrief.org/a-new-cold-war-is-unfolding-in-orbit-as-china-advances-satellite-surveillance/). No purpose was disclosed and no Chinese source described it. Strip away the intent and what remains is a rehearsal of the hardest parts of doing anything to someone else\'s satellite: release, approach, inspect, return, recover. Nobody else has demonstrated that sequence.',
        'The United States was working the same problem from the opposite direction and saying so. On @@19 Jun@@ Rocket Lab launched **VICTUS HAZE Puma** on an Electron — part of the Space Force\'s tactically responsive space line, which exists to put a spacecraft up fast enough to respond to something happening in orbit. On @@23 Jun@@ a Falcon 9 flew the **Project Starfall** demonstration mission.',
        'In India, @@10 Jun@@ or thereabouts brought a Request for Proposal to domestic industry for three small electronic-intelligence satellites — [widely reported as the **SAMOOHA** constellation](https://idrw.org/isro-seeks-private-industry-partners-to-build-three-elint-satellites-under-samooha-program/), compact spacecraft for intercepting and analysing signals across multiple bands, destined for a PSLV. ISRO has not officially confirmed the name, so the attribution rests on industry sources. It is **not** the same thing as [**SBS-3**](https://www.business-standard.com/amp/external-affairs-defence-security/news/india-defence-satellites-sbs3-surveillance-isro-china-pakistan-iok-125063000690_1.html), the Defence Space Agency\'s 52-satellite surveillance programme approved in 2023 at ₹26,968 crore, though the two are constantly merged in reporting.',
        'Japan flew the **H3-30** variant on a test flight on @@12 Jun@@ — recovering ground after December\'s loss of Michibiki 5. China launched **Shijian 31** on @@16 Jun@@, **TJSW-25** on a Long March 5 on @@11 Jun@@ and **TJSW-26A** on @@23 Jun@@; the TJS series had a very busy year. **SpaceSail polar groups 10, 11 and 12** flew on @@1 Jun@@, @@4 Jun@@ and @@5 Jun@@, the first of them on the debut of the **Long March 12B**.',
        'On @@17 Jun@@ a Falcon 9 carried **BlueBird 8, 9 and 10** for AST SpaceMobile — the constellation recovering from April\'s New Glenn loss — and an Ariane 64 Block 2 flew **Amazon Leo LE-03** the same day. **NROL-179** went up on @@19 Jun@@. Twenty-nine launches, no failures.'
      ],
      ind: [
        'On **10–11 June** the Indian NGEs **DataWall** at IIC-10 did something the sector had never done: put sixty-nine companies in a room and make each write its own two slides — sector, founding year, team size, state, products, milestones. That deck is the backbone of **NAZAR’s own Indi-Space roster**, and the reason the roster separates what a company claims from what its website says: where the two disagree, both readings are kept side by side rather than one quietly overwriting the other.',
        '**PierSight** flew **Vidura**, a drone-mounted radar — maritime surveillance proved on an aircraft before it is trusted to a satellite, which is the cheap order to do it in. IN-SPACe also made its [first selections under the ₹500 crore Technology Adoption Fund](https://theprint.in/india/in-space-offers-rs-67-cr-to-four-indian-space-firms-to-develop-indigenous-tech/3087163/) this month, a scheme that pays against development milestones rather than taking equity.'
      ]
    },
    {
      id: '2026-07', label: 'July 2026', short: 'Jul', yr: '2026',
      kicker: 'India\'s first private orbital launch, and a satellite starts shedding pieces',
      s: [27, 15, 9, 2, 0, 1, 0, 0],
      tag: 'Skyroot reaches orbit. Long March 10B is caught in a net. Northrop\'s servicer launches. Yaogan 50-02 begins to come apart, unnoticed.',
      body: [
        'On @@18 Jul@@ **Vikram-1** lifted off and placed six payloads into a 450-kilometre orbit, making **Skyroot Aerospace** the first Indian private company to reach orbit. In a year when ISRO\'s own workhorse had failed twice, a Hyderabad startup got there — and went on to a Series C that [carried it past a $1.1 billion valuation](https://en.wikipedia.org/wiki/Skyroot_Aerospace), with commercial operations planned from 2027. It is hard to overstate how much that single flight changed the story India was telling about itself.',
        'Eight days earlier, on @@10 Jul@@, China flew the **Long March 10B** on a demonstration mission and caught its first stage in a net — a recovery method nobody else is attempting at this scale, on the vehicle family intended to put Chinese astronauts on the Moon before 2030.',
        'On @@21 Jul@@ a Falcon 9 launched **MRV-1**, Northrop Grumman\'s **Mission Robotic Vehicle** — a servicer that installs life-extension hardware on satellites already in orbit rather than refuelling them. Reporting on its launch date had been contradictory all year; the launch record settles it. The West\'s servicing capability is real, flying, and a different thing from what [China appears to have done with hydrazine in 2025](https://www.china-in-space.com/p/china-appears-to-have-refueled-a).',
        'And then the month\'s other event, which nobody saw. Backward propagation of element sets puts the first fragments separating from **Yaogan 50-02** [at around @@20 Jul@@](https://spacedomain.substack.com/p/chinas-yaogan-50-02-space-debris) — six weeks before anybody catalogued them. The satellite bus appears to have kept operating and the altitude history shows no clear perturbation, which points to something low-energy rather than a collision. The pieces went into the retrograde orbit the satellite had been placed in deliberately in March.',
        'Elsewhere it was a strong month. Russia flew **Soyuz MS-29** on @@14 Jul@@ carrying NASA\'s Anil Menon with two cosmonauts, and sixteen **Rassvet-3** satellites on @@19 Jul@@. **Starship Flight 13** flew on @@24 Jul@@. The Space Development Agency\'s **Tranche 1 Transport Layer E** went up on @@16 Jul@@ and **NROL-95** on @@30 Jul@@. China launched **Haiyang 2E** on @@1 Jul@@, the **Tianlian 2-06** and **Tianlian 3-01** relay satellites on @@23 Jul@@ and @@29 Jul@@, and **TJSW-27A and B** on @@30 Jul@@.'
      ],
      ind: [
        '**The month the thesis was proved.** On @@18 Jul@@ at 06:35 GMT, Skyroot’s **Vikram-1** lifted from Sriharikota on *Mission Aagaman* and reached orbit about fifteen minutes later — [India’s first orbital launch by a private company](https://www.cnbc.com/2026/07/18/indias-skyroot-launches-first-private-orbital-rocket-mission.html). A 22-metre vehicle rated around **350 kg to low Earth orbit**, three solid stages under a liquid orbital adjustment module built on a **3D-printed engine**, carrying customer payloads to roughly 450 km.',
        'Two things about it are easy to miss. India became the **third country whose domestic private sector has reached orbit**, after the United States and China — and Skyroot [did it on its first attempt](https://spectrum.ieee.org/skyroot-aerospace-vikram-1-launch), which almost nobody does. Rocket Lab needed two, SpaceX four, Firefly two, Astra never got there. The 2022 Vikram-S flight that made the company’s name was **suborbital**; this was the real thing, and the gap between them was under four years.',
        'The same month, the **₹1,600 crore Antariksh Venture Capital Fund** made its first-ever investment — [₹60 crore into Dhruva Space](https://cxotoday.com/media-coverage/ispa-year-end-note-for-indian-space-sector-2026/). A sovereign fund written specifically for space, deploying into a company that builds satellite platforms rather than rockets, is a quieter signal than a launch but points the same way. **Pixxel**, meanwhile, picked up an [NRO Strategic Commercial Enhancements contract](https://thedeeptech.in/article/india-earth-observation-pixxel-galaxeye-nisar) alongside EarthDaily and Finland’s Iceye — reported at $300,000 with an option to $900,000, so a **paid evaluation**, not a supply deal. The money is small; being in that comparison set is not.'
      ],
      world: [
        '**Starship Flight 13** on @@24 Jul@@ released the first twenty **Starlink V3** satellites — the point of the vehicle, finally doing the thing it exists for. Against that backdrop the Vikram-1 payload mass reads modestly; but Starship had by then consumed over a decade and five failures, and the question for a national ecosystem is not who lifts most, it is who can lift at all.'
      ]
    },
    {
      id: '2026-08', label: 'August 2026', short: 'Aug', yr: '2026',
      kicker: 'A space telescope, a navigation recovery, and a radar shortlist',
      s: [26, 16, 7, 1, 1, 0, 1, 1],
      tag: 'Roman launches on Falcon Heavy. Japan replaces the satellite it lost. The NRO cuts its commercial radar suppliers to three.',
      body: [
        'On @@30 Aug@@ a **Falcon Heavy** carried the **Nancy Grace Roman Space Telescope** to orbit — a wide-field infrared observatory with a field of view a hundred times Hubble\'s, and the largest piece of American space science to launch all year. It is the kind of mission that gets forgotten in a wrap-up about counterspace, and it should not be.',
        'On @@10 Aug@@ Japan launched **Michibiki 7 (QZS-7)** on an H3-22 — the same vehicle configuration that had lost **Michibiki 5** in December. Eight months from failure to a successful replacement of a navigation satellite is a fast recovery, and it quietly made Japan\'s QZSS one of the healthier regional systems by year end.',
        'That same @@10 Aug@@, China lost a **Long March 7A** carrying **ChinaSat 4B** — the year\'s second Chinese launch failure. Both of China\'s 2026 state losses were geostationary missions; every low-orbit constellation launch worked.',
        'In procurement, the NRO narrowed its commercial radar buy. [**Capella Space, ICEYE US and Umbra** took sole-source Radar Commercial Augmentation contracts](https://www.satellitetoday.com/government-military/2026/08/05/capella-iceye-us-and-umbra-receive-nro-commercial-sar-contracts/) — the three of an original five that passed the agency\'s modelling, simulation and on-orbit assessment. Two months later a Russian satellite would spend forty-one hours alongside an ICEYE spacecraft. Commercial radar had become operationally significant enough to be worth both buying and approaching.',
        'In Bengaluru, **Digantara** unveiled **MOSAIC**, a network of ground-based optical sensors for tracking objects in orbit — [the firm whose $50 million Series B was led by Reliance](https://spacebandits.io/countries/india), building India its own space-domain-awareness picture rather than buying one. In December it would track RISAT-1 down.',
        'Golden Dome passed a milestone the same month: [all twelve contractors cleared the first of four development gates](https://www.techtimes.com/articles/324086/20260812/guetlein-warns-golden-dome-halts-october-without-reconciliation-funding.htm), with $126 million riding on the second — and Gen. Guetlein warning publicly that the programme would halt in October without reconciliation funding.',
        'The traffic underneath was dense. China opened on @@4 Aug@@ with a **SatNet** group and flew another on @@16 Aug@@, put **OSE HS-01 and 02** up on a Smart Dragon 3 on @@5 Aug@@, a **Satellite for Earth Observation** on @@17 Aug@@, and seven satellites on a Long March 6C on @@25 Aug@@. LandSpace flew **Zhuque-3** operationally on @@18 Aug@@ with Honghu-03 — its first working payload after December\'s demonstration flight.',
        'For the United States: **USSF-366** and **Globalstar 2-R** both on @@16 Aug@@, and three more **BlueBird** satellites for AST SpaceMobile on @@5 Aug@@, rebuilding the constellation after April\'s New Glenn loss. Rocket Lab flew **iQPS** radar satellites on @@6 Aug@@ and @@20 Aug@@. Russia replenished **Glonass-K1 No. 23 (Kosmos 2619)** on @@24 Aug@@, and Europe launched the **MTG-I2** weather satellite on an Ariane 62 on @@27 Aug@@.'
      ],
      ind: [
        'A consolidating month rather than a headline one. The count of registered Indian space-tech startups reached [about 440](https://cxotoday.com/media-coverage/ispa-year-end-note-for-indian-space-sector-2026/), against roughly 300 commercial organisations counted in April — and the register keeps growing faster than the revenue underneath it, which is the structural worry the year-end notes return to.',
        '**GalaxEye** acquired **StarOps**, a Bengaluru satellite-bus maker — the ecosystem’s first notable consolidation, a payload company buying the bus rather than contracting for it. Where last year’s story was companies being founded, this year’s is companies buying each other.'
      ],
      world: [
        'By late August, space and satellite startups worldwide had raised a record [$20.3 billion](https://orbital-intel.com/state-of-space-2026/) in seed-to-growth funding for the year, per Crunchbase. India’s whole-year total would come in near **$350 million** — about **1.7%** of that. Worth holding beside every claim about India’s space economy: the ambition is real, the capital base is still small by an order of magnitude.'
      ]
    },
    {
      id: '2026-09', label: 'September 2026', short: 'Sep', yr: '2026',
      kicker: 'Forty-three fragments catalogued, and a 38-year-old spy satellite shatters',
      s: [27, 12, 10, 2, 2, 1, 0, 0],
      tag: 'Yaogan 50-02\'s debris is finally counted. USA 32 "Farrah" breaks up at 775 km. Isar Aerospace reaches orbit. India flies EOS-05.',
      body: [
        'On @@4 Sep@@ the US Space Force catalogued **43 debris objects** from **Yaogan 50-02** — the fragmentation that had begun around 20 July and that nobody had publicly noticed for six weeks. [KeepTrack\'s automated notice flagged 62](https://keeptrack.space/ktoc-notice/kt-20260904-100564-fra-yaogan-50-02-deb-fragmentation) pending confirmation. The debris sits between roughly 600 and 1,100 kilometres in a [**retrograde** orbit](https://gizmodo.com/chinese-satellite-breaks-apart-in-rare-orbit-that-could-hold-debris-for-centuries-2000808645) where atmospheric drag is weak and closing speeds with normal traffic are high, so the pieces will be there for decades. China has not commented, then or since.',
        'Nine days later, on @@13 Sep@@, **USA 32** came apart at about 775 kilometres. A classified American reconnaissance satellite launched in 1988 and [named for Farrah Fawcett](https://thedebrief.org/mystery-surrounds-destruction-of-u-s-spy-satellite-in-orbit-as-officials-assess-possible-danger-to-spacecraft/), it had been dead for decades. Space-Track announced the event on @@17 Sep@@. No cause has been established — [a failed pressure tank or battery after thirty-eight years of thermal cycling is one suggestion, a debris strike another](https://behindtheblack.com/behind-the-black/points-of-information/a-defunct-american-reconnaissance-satellite-from-the-80s-breaks-up/) — and there is no public evidence of deliberate destruction. The fragments were slow-moving, so it was not a violent break-up. Two fragmentations in nine days, one Chinese, one American, neither explained.',
        'The constructive news came from Europe and India. On @@5 Sep@@ **Isar Aerospace** flew **Spectrum** on its *Onward and Upward* mission and reached orbit — a German private launcher succeeding, which European launch had needed for years. On @@3 Sep@@ India flew a **GSLV Mk II** carrying **GISAT-1A (EOS-05)**, a successful ISRO mission that went almost unreported against the PSLV failures.',
        'September was China\'s busiest month by share. **Yaogan 53-01 to 03 and 56-01 to 03** flew together on @@10 Sep@@ and **Yaogan 40 Group 04** on @@24 Sep@@; SatNet groups went up on @@17 Sep@@ and @@23 Sep@@; **PIESAT-2** radar satellites on @@19 Sep@@; SpaceSail polar groups on @@15 Sep@@, twice in one day, on a Zhuque-2E and a Gravity-1.',
        'The American military manifest was unusually dense — **USSF-153** on @@10 Sep@@, **USSF-259** on @@17 Sep@@, **USSF-385** on @@26 Sep@@ — and Russia launched **Progress MS-35** on @@16 Sep@@ and **Glonass-K1 No. 19 (Kosmos 2620)** on @@17 Sep@@. Europe put **Sentinel-3C and FLEX** up on a Vega-C on @@15 Sep@@.'
      ],
      ind: [
        'The biggest cheque in the sector’s history. On @@7 Sep@@ **Pixxel** closed a [$100 million Series C](https://nexnews.org/smart-economy/pixxel-raises-100-million-in-indias-largest-space-tech-funding-round-led-by-temasek-and-seraphim) co-led by **Temasek** and **Seraphim**, with Korea’s IMM Investment joining — India’s largest space-tech round, taking the company to **$195 million** raised. No valuation was disclosed. The money goes to four things: the next-generation **Honeybee** constellation (shortwave infrared, SAR and ultra-high-resolution optical, first satellite expected 2027), the **Aurora** software layer, sovereign EO systems, and manufacturing in both India and the US. Six **Firefly** hyperspectral satellites are already flying.',
        'On @@25 Sep@@ the Technology Development Board signed [₹200 crore with Agnikul Cosmos](https://www.ciol.com/funding-acquistion-merger/agnikul-cosmos-secures-200-crore-tdb-funding-for-reusable-launch-vehicle-12587463) from the RDI Fund, as **optionally convertible debentures**, to carry **Agnibaan** from TRL-4 to TRL-8. Read the scope carefully: most reusable programmes recover the first stage, and Agnikul’s stated target is a **fully** reusable vehicle — ascent, orbital insertion, descent and recovery. That is the harder problem, and the instrument is debt-like rather than a grant, so the state is taking a position rather than making a gift.'
      ],
      world: [
        'Two rounds that dwarf everything India raised all year: **Stoke Space** took a reported **$1 billion Series E**, and **Blue Origin** raised a reported [$10 billion first outside round](https://acquinox.capital/insights/sovereign-demand/second-source-space-economy) — roughly **ten times the cumulative private investment in the entire Indian space sector since it opened**. Both figures come from trade coverage rather than company filings, so treat them as reported.'
      ]
    },
    {
      id: '2026-10', label: 'October 2026', short: 'Oct', yr: '2026',
      kicker: 'A Russian satellite parks beside a Finnish one; NavIC is rescued',
      s: [21, 12, 6, 0, 0, 1, 1, 0],
      tag: 'Cosmos 2612 spends 41 hours inside 5 km of ICEYE-X36. NVS-03 restores NavIC to four satellites. Japan launches for Mars\' moons. Shiyan-33 reportedly fires.',
      body: [
        'The defining event of 2026 happened on @@18 Oct@@ at 06:33 UTC, and it was not a launch. **Cosmos 2612** — one of six satellites Russia had placed in orbit in April — made its closest approach to **ICEYE-X36**, a Finnish commercial radar satellite. A [preprint analysis of public element sets](https://arxiv.org/abs/2611.29531) puts the miss distance below **0.79 km** at the 95th percentile, with a relative velocity near 0.08 m/s and **41.4 hours spent continuously inside 5 kilometres**. The same work concludes the geometry is not compatible with natural orbital evolution: it took deliberate manoeuvres by Cosmos 2612 to get there, and deliberate station-keeping to stay.',
        'The approach had been building for weeks. Cosmos 2612 raised its orbit about 47 kilometres on @@1 Oct@@, braked on @@12 Oct@@ with a velocity change near 27.9 m/s, and [LeoLabs tracked it closing from 350 kilometres to under 5 by @@16 Oct@@](https://www.cnn.com/2026/10/19/science/russian-satellite-iceye-x36-approach). Published figures for the closest approach vary sharply by method — Vantor imagery put it at about a kilometre on @@17 Oct@@, while [Militarnyi reported 26 metres](https://militarnyi.com/en/news/russian-satellite-kosmos-2612-closes-to-within-26-meters-of-iceye-x36-during-pursuit/), and NAZAR\'s own Dog-Fights page computes 39 metres from the published element-set history. ICEYE says X36 remains operational and no damage has been confirmed. What makes it unlike every other proximity operation of the year is that it was done to **another operator\'s spacecraft, without permission** — and that ICEYE\'s imagery has been used in Ukraine.',
        'Also in late October, by [Reuters\' December account](https://www.usnews.com/news/world/articles/2026-12-04/exclusive-china-fired-satellite-weapon-at-missile-in-unprecedented-space-test-sources-say), China attempted to intercept a ground-launched missile using a projectile fired from the **Shiyan-33** satellite launched in March. Whether it hit is unknown. A Pentagon official confirmed a Chinese space-weapons test without naming the satellite or the outcome, and [Adm. Samuel Paparo of US Indo-Pacific Command called it the first use of a weapon from space](https://www.twz.com/space/this-chinese-satellite-just-fired-a-space-based-anti-missile-interceptor-report). Chinese state media describe the satellite as doing space-environment research. No official Chinese confirmation exists.',
        'India had its best day of the year on @@30 Oct@@, when a **GSLV-F18** placed the 2,250-kilogram **NVS-03 (IRNSS-1L)** into transfer orbit in under twenty minutes. ISRO said the launch [restored NavIC to its **minimum operational configuration of four satellites**](https://www.aninews.in/news/national/general-news/isro-places-nvs-03-satellite-in-orbit-restores-navic-to-minimum-operational-configuration20261031011359/) — a candid admission of how thin a seven-satellite regional system had become. The next day, @@31 Oct@@, China\'s crewed-programme deputy chief designer Wang Xiang [set out the two-rocket lunar architecture in Beijing](https://xenospectrum.com/en/china-crewed-moon-landing-uncrewed-lander/): two Long March 10s sending the Lanyue lander and Mengzhou crew ship up separately to dock in lunar orbit.',
        'Among twenty-one launches: **Crew-13** and **Transporter 18** both on @@1 Oct@@, **NROL-97** on a Falcon Heavy on @@2 Oct@@, South Korea\'s **Nuri** with five NeonSat satellites on @@7 Oct@@, the SDA\'s **Tranche 1 Transport Layer A** on @@10 Oct@@, Japan\'s **MMX** Martian Moons eXploration on @@19 Oct@@, three **HawkEye 360** RF-geolocation satellites on an Electron on @@23 Oct@@, and **Yaogan 50-03** on the same day — the third of the series whose second member was still shedding fragments.'
      ],
      ind: [
        'On @@31 Oct@@ IN-SPACe put [₹67.15 crore](https://theprint.in/india/in-space-offers-rs-67-cr-to-four-indian-space-firms-to-develop-indigenous-tech/3087163/) behind four companies under the ₹500 crore **Technology Adoption Fund** — **Manastu Space** ₹22.08 crore for iodine-based propulsion, **InspeCity** ₹21.18 crore for in-orbit satellite refuelling, **VyomIC** ₹12.55 crore for deep-space navigation clocks, and **MumbaiSemi** ₹11.34 crore. These are **milestone-linked offers, not disbursed equity rounds**, and they take the fund’s cohort to seven. The picks are notable for what they are not: no imagery startups, no launch vehicles. All four are *components* — the layer India still imports.',
        '**Manastu** separately raised about ₹22 crore in a Series A extension the same month, which is a different instrument from the IN-SPACe support and is sometimes reported as though it were the same money. India’s space startups were by now drawing [mainstream business coverage](https://www.forbes.com/sites/krnkashyap/2026/10/21/startups-are-powering-indias-space-tech-boom/) rather than trade-press coverage alone.'
      ]
    },
    {
      id: '2026-11', label: 'November 2026', short: 'Nov', yr: '2026',
      kicker: 'Pakistan reaches Tiangong; Vulcan loses an Amazon payload',
      s: [27, 12, 11, 3, 1, 0, 0, 1],
      tag: 'Zeeshan Ali becomes the first foreign astronaut aboard China\'s station. Vulcan fails on the first dedicated Amazon Leo flight. Nine USSF launches in a month.',
      body: [
        'On @@24 Nov@@ **Muhammad Zeeshan Ali**, a Pakistan Air Force pilot, launched aboard **Shenzhou 24** and became [the first foreign astronaut to board China\'s Tiangong space station](https://www.space.com/space-exploration/human-spaceflight/pakistani-astronaut-becomes-1st-international-visitor-to-chinas-tiangong-space-station-photos), and the first Pakistani in orbit. He returned on Shenzhou-23 on @@29 Nov@@ after about five days, having run four joint Chinese-Pakistani experiments including microalgae and quinoa seeds. Two Pakistani candidates had trained in Beijing since a [February 2025 agreement](https://www.aljazeera.com/news/2026/11/24/pakistans-zeeshan-ali-set-for-historic-flight-to-chinas-space-station). China chose to give that distinction to Pakistan first, which is a diplomatic statement at least as much as a technical one — and a pointed one, given that the ISS never included either country.',
        'On @@15 Nov@@ a **Vulcan VC6L** failed on **Amazon Leo LV-01** — the first dedicated Vulcan flight for Amazon\'s constellation, and a serious blow to a programme already racing an FCC deadline with a backlog across four launch providers. It was ULA\'s first Vulcan loss.',
        'November was the heaviest American military month of the year: **USSF-432** on @@7 Nov@@, **USSF-627** on @@12 Nov@@, **USSF-317** on @@21 Nov@@, **NROL-136** on @@22 Nov@@, **USSF-266** on @@24 Nov@@ and **USSF-380** on @@30 Nov@@ — six national-security launches in twenty-four days, almost all on Falcon 9.',
        'China matched it in volume with eleven launches, most of them surveillance: **Yaogan 51-07 to 09** on @@5 Nov@@, **Yaogan 49 Group 01** on @@26 Nov@@, **Yaogan 50-04** on @@27 Nov@@, **Shijian 24** on @@18 Nov@@, SatNet groups on @@8 Nov@@ and @@20 Nov@@, **CAS Pathfinder-1** on @@11 Nov@@. Galactic Energy flew **Ceres-2** successfully on @@6 Nov@@ after January\'s demonstration failure, and Kinetica 2 carried a SpaceSail polar group on @@3 Nov@@.',
        'Russia flew three times, including **Glonass-K1 No. 21** on @@7 Nov@@ — its third GLONASS replenishment of the year — and **Progress MS-36** on @@24 Nov@@. By mid-month Roscosmos was reporting [about 60 spacecraft orbited across 2026](https://www.akm.ru/eng/news/roscosmos-launched-60-spacecraft-into-orbit-in-2026/), a figure that counts payloads rather than launches and flatters a year of nineteen flights.'
      ],
      ind: [
        '**SatSure** took [₹60 crore (about $7 million)](https://finance.yahoo.com/small-business/articles/indian-space-startup-satsure-raises-063118545.html) from the sovereign space fund as part of a larger round — money aimed at payload work for a 2027 launch and at its share of the national EO constellation signed back in January. The January consortium is now visibly being capitalised member by member: Dhruva in July, SatSure in November.',
        '**Agnikul** released footage of an upgraded **Agnilet** engine test for Mission-02, and signed with the Andhra Pradesh government for a [₹510 crore facility at Tirupati](https://india.entrepreneur.com/business-news/agnikul-to-invest-inr-510-cr-in-orbital-data-centre-facility) to build **orbital data-centre units** alongside rockets — a bet that compute in orbit becomes a product, which is either early or wrong and will not be clear for years.',
        'On Gaganyaan the messaging split. ISRO chairman V. Narayanan said in November that the uncrewed **G1** would fly in **December 2026**; press reports on @@20 Nov@@ suggested it was [unlikely before February 2027](https://www.satellitetracker.in/gaganyaan-tracker). December 2026 is the third December this flight has been promised for, after 2024 and 2025. Nothing about the hardware is going badly; it is simply a programme whose schedule has never been the thing to trust.'
      ],
      world: [
        'The US Department of Defense turned lender. Its Office of Strategic Capital pushed out [$450 million in loans](https://breakingdefense.com/2026/11/dod-pushes-out-3-loans-totally-450m-to-bolster-us-space-companies/) to shore up domestic launch — **$150 million to Rocket Lab** for Neutron and **$150 million to Stoke Space** for Nova. Both vehicles have slipped to 2027. On @@9 Nov@@ Rocket Lab disclosed **$515 million** in new Neutron contracts across eight dedicated flights, and raised the dedicated price to $70 million; **Firefly** agreed to supply AST SpaceMobile engines in a deal reported above **$1.3 billion**. The pattern is the same everywhere outside SpaceX: enormous forward contracts against vehicles that have not yet flown.'
      ]
    },
    {
      id: '2026-12', label: 'December 2026', short: 'Dec', yr: '2026',
      kicker: 'A satellite weapon is reported, and RISAT-1 comes home',
      s: [12, 5, 5, 2, 0, 0, 0, 0],
      tag: 'Reuters breaks the Shiyan-33 story. RISAT-1 re-enters after fourteen years. The month is only half flown.',
      body: [
        'On @@4 Dec@@ Reuters published the story that reframed the year. Citing three people, it reported that China had [fired a projectile from the **Shiyan-33** satellite at a ground-launched missile in late October](https://www.usnews.com/news/world/articles/2026-12-04/exclusive-china-fired-satellite-weapon-at-missile-in-unprecedented-space-test-sources-say) — an attempted intercept from orbit. Success unknown. Chinese state media maintain the satellite does space-environment research. A Pentagon official confirmed that a Chinese space-weapons test had occurred without naming the satellite; Adm. Samuel Paparo called it the first use of a weapon from space; President Trump said the United States tests weapons in space and is leading there. [No technical detail has been released by anyone](https://www.twz.com/space/this-chinese-satellite-just-fired-a-space-based-anti-missile-interceptor-report), and China has not acknowledged it. It is reporting, and it should be read as reporting.',
        'On @@6 Dec@@ **RISAT-1** re-entered over the South Atlantic after fourteen years in orbit. India\'s first indigenous radar imaging satellite had been [inactive since 2016, and this was atmospheric decay, not a planned deorbit](https://www.etvbharat.com/en/technology/isro-risat-1-what-is-risat-1-isro-radar-imaging-satellite-risat-1-reentry-pslv-c19-enn26120805789) — drag brought it down on its own. **Digantara** tracked the re-entry, which is its own small milestone: an Indian private firm providing the space-domain-awareness picture for an Indian government satellite\'s last hours. Several outlets linked RISAT-1 to the 2016 and 2019 strikes; [ISRO and the defence ministry have never confirmed that](https://idrw.org/isro-risat-1-satellite-re-enters-earth-after-14-years/).',
        'The launch record for the first half of December reads like the year in miniature. China opened on @@1 Dec@@ with **Tiangang Group 01** on a Kinetica 1 and flew **DEAR-6 and DEAR-11** on a Kuaizhou 11 on @@2 Dec@@, then six **Yaogan 56** satellites at once on @@9 Dec@@ and **Gaofen 7-02** on @@11 Dec@@. A **Long March 12** was still in flight with a SatNet group as this page was compiled on @@14 Dec@@.',
        'For the United States it was another national-security month: MDA\'s **CHORUS** radar satellite on a Falcon 9 on @@4 Dec@@, **NROL-132** on @@5 Dec@@, **OneWeb 21** on @@7 Dec@@, **NROL-53** on @@11 Dec@@ and **USSF-321** on @@14 Dec@@. Russia flew sixteen more **Rassvet-3** satellites on @@3 Dec@@ and, on @@11 Dec@@, an **Angara 1.2** from Plesetsk with an unnamed Kosmos payload — the [light Angara\'s eighth flight](https://russianspaceweb.com/angara1-flight8.html), and a sign the vehicle is now in routine military service.',
        'What is still on the manifest for the rest of the month says as much as what has flown. China has the **Long March 10A** demonstration flight listed, along with **Long March 12A Flight 2**, **Hyperbola-3**, **Gravity-2** and **Nebula-1** — five new or reusable vehicles, all notionally before the end of the year, and all likely to slip. The United States has four **SDA Tranche 1** launches and **USSF-31**. India has **Vikram-I** carrying NILA III and SCOPE, which would be Skyroot\'s first commercial flight.',
        'Thirteen months, 371 launches, five uncommanded fragmentations with not one confirmed cause, one crewed lunar flyby, one reported weapon fired in orbit, and one Pakistani pilot aboard a Chinese space station. That is where 2026 ends.'
      ],
      ind: [
        'The year closed with navigation. **VyomIC** — the same company IN-SPACe backed for atomic clocks in October — raised [$11.5 million](https://indianstartupnews.com/funding/zerodhas-rainmatter-others-invest-115-million-in-vyomic-a-startup-aiming-to-rival-gps-by-2033-12917304) led by Zerodha’s **Rainmatter**, with a first satellite planned for 2027 and a **250-satellite** positioning constellation phased to 2033. An Indian startup proposing to compete with GPS is the kind of claim that deserves scepticism; it is also exactly the claim the January consortium and the Vikram-1 flight made thinkable.',
        '**The year in one figure, and why it is contested.** The ISpA year-end note puts cumulative investment in Indian space startups at about **$967.63 million**, of which roughly **$350.19 million** came in 2026 — [reported here](https://www.communicationstoday.co.in/2026-marked-space-sectors-turning-point/) and [here](https://cxotoday.com/media-coverage/ispa-year-end-note-for-indian-space-sector-2026/). Other sources that year gave [$618.5 million as of 31 March 2026](https://indianmasterminds.com/news/india-44-billion-space-economy-private-investment-253227/) and Forbes used about $600 million in October. The gap is cut-off dates and what counts as a space company, not arithmetic — but it means **no single number here should be quoted without its source**, and the same report estimates India needs around **₹19,400 crore of private capital a year** to hit its stated ambitions. Against $350 million raised, that is roughly a sixfold shortfall.',
        '**And the thing that still has not happened.** Starlink, Eutelsat OneWeb and Jio-SES all hold Indian licences and IN-SPACe authorisation; [none of them is selling service](https://www.communicationstoday.co.in/four-players-one-bottleneck-inside-indias-satellite-broadband-approval-standoff/). The bottleneck is **spectrum**, whose price has not been set. Amazon’s Leo is further back still, with an application and no approval. India spent 2026 building the supply side of a satellite-broadband market it has not yet allowed anyone to sell into.'
      ],
      world: [
        'Amazon reaffirmed that **Leo** would begin initial service before year-end, with [close to 400 satellites launched](https://www.rvmobileinternet.com/mid-2026-satellite-mobile-internet-update-new-glenn-explosion-derails-amazon-leo-ast-spacemobile-spacex-begins-starlink-v3-testing/) against **Starlink’s 11,000-plus and 13.6 million subscribers** — and ordered 120 more New Glenn flights for deliveries from 2029. The second-source problem of 2026 was never demand or capital. It was that outside SpaceX almost nothing flew on schedule, which is the context in which a 350 kg Indian rocket reaching orbit on its first try is worth more than its payload mass suggests.'
      ]
    }
  ];

  // ── the dossiers ─────────────────────────────────────────────────────
  // sum: the summary rows at the top of each pop-up
  // body: narrative, in that actor's or that domain's own terms
  var DOSSIERS = [
    {
      k: 'china', h: 'China', sub: '108 launches · 2 failures · a weapon, reportedly',
      card: 'Three capability demonstrations in two years — refuelling, inspection, and a reported intercept — and a lunar architecture that is now public.',
      sum: [
        ['Orbital launches', '108 in the window, 92 in calendar 2026 — second only to the United States and roughly a third of all global activity'],
        ['Failures', '2 — Long March 3B/E with Shijian 32 (16 Jan) and Long March 7A with ChinaSat 4B (10 Aug). Commercial losses on top: Ceres-2\'s debut (17 Jan) and Tianlong-3\'s (3 Apr)'],
        ['Notable successes', 'Zhuque-3 reaching orbit (3 Dec 2025) and flying operationally (18 Aug); Long March 10B caught in a net (10 Jul); Shenzhou 23 and 24; Tianzhou-10; Kinetica 2 with the Qingzhou cargo prototype'],
        ['Notable failure', 'Yaogan 50-02 shedding 43 catalogued fragments into a retrograde orbit — unexplained, uncommented-on, and permanent on any human timescale'],
        ['Achievements', 'Apparent on-orbit refuelling in GEO; a spaceplane subsatellite that inspected another spacecraft and returned; reportedly, a projectile fired from orbit at a missile'],
        ['Announced for next', 'Chang\'e-7 to the lunar south pole in early 2027; Mengzhou-1 uncrewed; the triple-core Long March 10; a crewed lunar landing before 2030']
      ],
      body: [
        'Read from Beijing, the last two years are a programme crossing from demonstrating capability to possessing it, with the civil and military halves advancing on the same curve and neither being explained.',
        'The refuelling came first. [Shijian-25 closed on Shijian-21 in geostationary orbit from June 2025](https://www.space.com/space-exploration/satellites/2-chinese-spacecraft-just-met-up-22-000-miles-above-earth-what-were-they-doing) and analysts assess that [roughly 142 kg of hydrazine moved between them](https://www.china-in-space.com/p/china-appears-to-have-refueled-a), potentially extending the older spacecraft\'s life by about eight years. Both later manoeuvred apart, which is the strongest public evidence it worked. **No Western operator has matched it.** China has never confirmed it, so the whole thing is an inference from orbital behaviour — but the behaviour is public and anyone can check it.',
        'Then inspection. In June 2026 the reusable spaceplane [released a subsatellite that manoeuvred close to another Chinese spacecraft, circled it and returned](https://thedebrief.org/a-new-cold-war-is-unfolding-in-orbit-as-china-advances-satellite-surveillance/). Release, approach, inspect, return: the full sequence, rehearsed on a cooperative target. That is the hard part of doing anything to a satellite that is not yours.',
        'Then, if the December reporting holds, use. [Reuters, citing three people, reported that Shiyan-33 fired a projectile at a ground-launched missile in late October](https://www.usnews.com/news/world/articles/2026-12-04/exclusive-china-fired-satellite-weapon-at-missile-in-unprecedented-space-test-sources-say). The satellite launched on 27 March and was catalogued as another Shiyan technology demonstrator. Chinese state media describe its mission as space-environment research. **Nothing here is officially confirmed, and the inference about purpose is entirely American.**',
        'The surveillance fleet grew all year without comment: the Yaogan 40, 49, 50, 51, 53 and 56 series, the TJS satellites in geostationary orbit (22 through 27 across the window), Shijian 24, 29, 31 and 32. The Shijian-29 pair, launched 30 December 2025 to 73.0°E for what China called [space target detection](https://www.spacedaily.com/reports/China_launches_twin_Shijian_29_satellites_to_test_space_target_detection_tech_999.html), drew two American inspectors into a [coordinated observation pattern](https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/) within three months.',
        'Against all of that, the civil programme ran clean and on schedule. Two crewed flights, a cargo mission, a lunar vehicle caught in a net, and on 31 October a [fully public description of how China intends to land people on the Moon](https://xenospectrum.com/en/china-crewed-moon-landing-uncrewed-lander/): two Long March 10 launches, Lanyue lander and Mengzhou crew ship docking in lunar orbit, an uncrewed landing rehearsal first, crewed landing before 2030. The commercial sector matured too — Zhuque-3 flying operationally, Kinetica 2 debuting, five new vehicles on the December manifest.',
        '**The honest summary is that the capability is visible and the intent is not.** Every judgement in this dossier about what China means by any of it comes from outside China.'
      ]
    },
    {
      k: 'russia', h: 'Russia', sub: '21 launches · 0 failures · the year\'s sharpest manoeuvre',
      card: 'Nineteen orbital launches in 2026 — and the single most consequential piece of flying anybody did.',
      sum: [
        ['Orbital launches', '21 in the window, 19 in calendar 2026 — roughly a sixth of China\'s rate and a ninth of America\'s'],
        ['Failures', '0. Whatever else is true of Roscosmos, its vehicles worked every time they flew'],
        ['Notable successes', 'Soyuz-5 demonstration flight (30 Apr), the first genuinely new Russian launch vehicle in years; three GLONASS replenishments; uninterrupted ISS crew and cargo rotation'],
        ['Notable failure', 'Luch/Olymp-1 fragmenting on 30 Jan in the graveyard orbit it had been responsibly moved to — a correct disposal that became debris anyway'],
        ['Achievements', 'Cosmos 2612\'s 41-hour approach to ICEYE-X36 — technically precise, and executed against another operator\'s satellite without permission'],
        ['Announced for next', 'Soyuz MS-30 in March 2027; ROS assembly continuing, with target modules not expected until 2033']
      ],
      body: [
        'The arithmetic is unforgiving. Nineteen orbital launches in 2026 against China\'s 92 and America\'s 171. Roscosmos reported [about 60 spacecraft orbited across the year](https://www.akm.ru/eng/news/roscosmos-launched-60-spacecraft-into-orbit-in-2026/), which counts payloads and flatters the picture; most of those rode on three multi-satellite launches. By volume, Russia is no longer a top-tier launch nation.',
        'By capability it remains something else entirely. **Cosmos 2612** launched on 16 April as one of six satellites on a single Soyuz, drew no attention for five months, and then in October executed the year\'s most precise and most provocative manoeuvre. It raised its orbit 47 km on 1 October, braked on 12 October, and by 18 October was [within 0.79 km of ICEYE-X36 at the 95th percentile, with a relative velocity near 0.08 m/s, having spent 41.4 hours inside 5 km](https://arxiv.org/abs/2611.29531). The preprint\'s conclusion is the important sentence: the geometry **is not compatible with natural orbital evolution**. Somebody flew that.',
        'It fits a lineage. [Luch-2 has approached at least seventeen European satellites since its launch in March 2023](https://www.techrepublic.com/article/news-europe-warning-russian-satellites/), and European officials believe communications were intercepted from more than a dozen — reported claims, not confirmed findings. The [Luch/Olymp programme](https://meduza.io/en/feature/2026/02/23/from-cold-war-interceptors-to-ukraine-how-russia-came-to-park-spy-satellites-next-to-the-west-s-most-sensitive-tech-in-orbit) has been parking next to Western spacecraft for a decade. The Nivelir series pairs a parent satellite with an inspector subsatellite. Russia has been doing this longest.',
        'Two things make October different. The target was **commercial** — a Finnish company\'s radar satellite, not a military asset — and ICEYE imagery has been used in Ukraine. And **nothing happened afterwards.** No sanction, no stated consequence, no norm invoked that bit. That precedent is the part that will outlast the manoeuvre.',
        'The constructive side of the year was real but slow. The [**Soyuz-5** demonstration flight on 30 April](https://en.wikipedia.org/wiki/Soyuz-5) was the first new Russian launch vehicle in years. The Angara pad at Vostochny entered service, and the [light Angara flew its eighth mission on 11 December](https://russianspaceweb.com/angara1-flight8.html). Three GLONASS satellites were replenished. And on 8 April Roscosmos and RKK Energia [presented the full assembly plan for ROS](https://en.wikipedia.org/wiki/Russian_Orbital_Station), the ISS successor — first module on an Angara-A5M, target modules not before **2033**. That is a ten-year horizon declared by a programme flying nineteen times a year.',
        'Through all of it, ISS crew and cargo rotation continued without interruption: Progress MS-33, 34, 35 and 36, and Soyuz MS-29 carrying a NASA astronaut in July. It is the one part of the relationship that nothing has touched.'
      ]
    },
    {
      k: 'usa', h: 'United States & Space Force', sub: '188 launches · 4 failures · back to the Moon',
      card: 'Four people around the Moon, 46% of global launch flown by one company, and a trillion-dollar argument about missile defence.',
      sum: [
        ['Orbital launches', '188 in the window, 171 in calendar 2026 — about 57% of everything humanity launched'],
        ['Failures', '4 — New Glenn with BlueBird 7 (19 Apr), Vulcan with Amazon Leo LV-01 (15 Nov), plus two small-launch losses. Falcon 9 did not fail'],
        ['Notable successes', 'Artemis II (1-10 Apr); the Nancy Grace Roman Space Telescope (30 Aug); GPS III complete; Starship Flights 12 and 13; Crew-12 and Crew-13; the SDA Tranche 1 layers beginning to populate'],
        ['Notable failure', 'USA 32 "Farrah" fragmenting at 775 km on 13 Sep after 38 years — cause still unestablished'],
        ['Achievements', 'First crewed flight beyond low Earth orbit since 1972; Golden Dome under contract; $4.16bn awarded for tracking aircraft from orbit'],
        ['Announced for next', 'Artemis III in 2027, redesignated as a crewed LEO demonstration; Golden Dome interceptor gates toward a 2028 demonstration; Tetra-5 and Tetra-6 refuelling demos']
      ],
      body: [
        'On 1 April four people left Earth orbit for the first time in fifty-three years. [**Artemis II**](https://www.nasa.gov/mission/artemis-ii/) carried Reid Wiseman, Victor Glover, Christina Koch and Jeremy Hansen around the Moon on a free-return trajectory, closest approach on 6 April at roughly 4,067 miles, splashdown on 10 April after about nine days. It was the first crewed test of SLS and Orion and it worked. Everything else the United States did in 2026 is a footnote to that, and most of it is about weapons.',
        'The structural story is **Golden Dome**. Funded at roughly $13.8 billion inside a [Space Force budget near $40 billion](https://www.executivegov.com/articles/space-force-fy26-budget-job-cuts-stephen-purdy), it put [twenty agreements with twelve companies worth up to $3.2 billion](https://www.airandspaceforces.com/space-force-satellite-refueling-demos/) under contract in April for the space-based interceptor layer, with all twelve clearing the first development gate by August. The cost estimates do not agree and the disagreement is the news: the programme baseline sits near $175-185 billion, while the Congressional Budget Office priced a full system at around **$1.2 trillion**, with $743 billion for the interceptor constellation alone — and noted the architecture had not been released in enough detail to estimate properly. That argument has not yet happened in public.',
        'On surveillance, the United States does openly what it objects to elsewhere, and 2026 gave the clearest public example yet. Between 14 and 18 March, [GSSAP satellites USA 324 and USA 325 executed a handoff over China\'s Shijian-29 pair](https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/), positioning east and west for simultaneous viewing angles. Two more GSSAP satellites had launched on a Vulcan in February. The difference from Cosmos 2612 is not the behaviour; it is the target and the distance.',
        'The commercial intelligence layer became operational. [The NRO narrowed its radar buy to Capella, ICEYE US and Umbra in August](https://www.satellitetoday.com/government-military/2026/08/05/capella-iceye-us-and-umbra-receive-nro-commercial-sar-contracts/) after modelling, simulation and on-orbit assessment eliminated two of five; [HawkEye 360\'s RF-geolocation contract had been extended 23 months in December 2025](https://breakingdefense.com/2025/12/nro-extends-contracts-for-4-providers-readies-new-acquisition-approach/). And SpaceX took [$4.16 billion in May for Space-Based Airborne Moving Target Indicator](https://newspaceeconomy.ca/2026/08/18/what-is-the-u-s-space-force-becoming-as-its-mission-budget-and-acquisition-system-expand/).',
        'Which brings up the concentration problem. **SpaceX flew 137 of the 299 orbital launches worldwide in 2026 — 46%.** It also operates the largest constellation ever built, supplies the government\'s largest constellation through Starshield, and holds the AMTI contract. The two companies meant to provide alternatives both failed this year: New Glenn in April and Vulcan in November, the latter on Amazon\'s first dedicated flight. Any statement about "Western launch capacity" is substantially a statement about one firm.',
        'The year also produced the American contribution to the debris problem. [**USA 32** broke up at 775 km on 13 September](https://thedebrief.org/mystery-surrounds-destruction-of-u-s-spy-satellite-in-orbit-as-officials-assess-possible-danger-to-spacecraft/), a 1988 reconnaissance satellite dead for decades, cause unestablished. Three months earlier a Starlink satellite had fragmented at 560 km. Nobody has explained either.'
      ]
    },
    {
      k: 'india', h: 'India', sub: '5 launches · 1 failure · a private company reaches orbit',
      card: 'The worst year the PSLV has ever had, and the best year Indian private space has ever had. Both at once.',
      sum: [
        ['Orbital launches', '5 in the window — LVM-3 (24 Dec 2025), PSLV-C62 (12 Jan), Vikram-1 (18 Jul), GSLV with EOS-05 (3 Sep), GSLV-F18 with NVS-03 (30 Oct)'],
        ['Failures', '1 — PSLV-C62 on 12 January, losing 16 payloads. The second consecutive PSLV failure after C61 in May 2025'],
        ['Notable successes', 'Skyroot\'s Vikram-1 reaching orbit on 18 July, India\'s first private orbital launch; NVS-03 restoring NavIC; GISAT-1A (EOS-05) on 3 September; LVM-3 flying commercially for AST SpaceMobile'],
        ['Notable failure', 'EOS-N1 "Anvesha", DRDO\'s hyperspectral imager, lost with fifteen co-passengers'],
        ['Achievements', '$871m of spacetech funding across 285 companies; a 12-satellite national EO constellation contracted to four startups; Digantara\'s MOSAIC tracking network; RISAT-1\'s re-entry tracked domestically'],
        ['Announced for next', 'Gaganyaan G1 uncrewed, now likely 2027; PSLV return to flight; SAMOOHA ELINT satellites; SBS-3 build-out toward 52 satellites by 2029; Skyroot commercial operations']
      ],
      body: [
        'Two things happened to Indian spaceflight in 2026 and they point in opposite directions.',
        'The first is that the PSLV broke. [**C62 failed on 12 January**](https://starlust.org/isr-os-pslv-launch-fails-after-third-stage-anomaly-16-payloads-lost/) with disturbances at the end of the third stage, taking down DRDO\'s **EOS-N1 (Anvesha)** hyperspectral imager and fifteen co-passengers. It was [the second consecutive failure](https://www.thespacereview.com/article/5140/1) after C61 in May 2025. For a vehicle sold on reliability to the global smallsat market, two in a row is a commercial problem before it is an engineering one, and the failure analysis committee\'s findings are now the most important document in Indian spaceflight.',
        'Meanwhile NavIC had quietly degraded to the point that ISRO described October\'s **NVS-03** launch as [restoring the **minimum operational configuration of four satellites**](https://www.aninews.in/news/national/general-news/isro-places-nvs-03-satellite-in-orbit-restores-navic-to-minimum-operational-configuration20261031011359/). A regional navigation system designed around seven operational satellites had been running on three. That ISRO said so plainly is to its credit; that it was true is the more important fact.',
        'The second thing is that the private sector arrived. On 18 July [**Skyroot\'s Vikram-1** placed six payloads into a 450 km orbit](https://en.wikipedia.org/wiki/Skyroot_Aerospace) — India\'s first private orbital launch — on the way past a $1.1 billion valuation, with commercial flights planned for 2027 and the first one already on the December manifest. In January, [**Pixxel, Dhruva Space, PierSight and SatSure** signed with IN-SPACe to build and operate a twelve-satellite national Earth-observation constellation](https://spacebandits.io/countries/india): not components, operational capacity. **Digantara** unveiled the MOSAIC optical tracking network in August and in December tracked RISAT-1 down.',
        'The money followed. [Indian spacetech reached about **$871 million across 285 companies**](https://india.entrepreneur.com/business-news/indias-spacetech-attracts-usd-871-mn-skyroot-leads-the-pack-tracxn-report) by mid-year on Tracxn\'s count, though government figures put cumulative private investment lower at $618 million — the gap is methodology, not dispute. Pixxel raised $100 million. Agnikul took ₹200 crore in convertible debentures for a reusable Agnibaan.',
        'On the military side, ISRO [tendered three small ELINT satellites to private industry in June under what sources call **SAMOOHA**](https://idrw.org/isro-seeks-private-industry-partners-to-build-three-elint-satellites-under-samooha-program/). **This is a separate programme from [SBS-3](https://www.business-standard.com/amp/external-affairs-defence-security/news/india-defence-satellites-sbs3-surveillance-isro-china-pakistan-iok-125063000690_1.html)**, the Defence Space Agency\'s 52-satellite constellation approved in 2023 at ₹26,968 crore for delivery by 2029, roughly half from private industry. The two are conflated constantly; they have different owners, different scopes and different timelines.',
        'And on 6 December **RISAT-1** came home. [Fourteen years in orbit, inactive since 2016, brought down by atmospheric drag over the South Atlantic](https://www.etvbharat.com/en/technology/isro-risat-1-what-is-risat-1-isro-radar-imaging-satellite-risat-1-reentry-pslv-c19-enn26120805789) — **not a planned deorbit**, whatever is being said. Several outlets tie RISAT-1 to the 2016 and 2019 strikes; [ISRO has never confirmed that](https://idrw.org/isro-risat-1-satellite-re-enters-earth-after-14-years/).'
      ]
    },
    {
      k: 'pakistan', h: 'Pakistan', sub: '0 launches · 3 satellites flown · 1 astronaut',
      card: 'No rocket of its own, five satellites in fifteen months, and the first foreign astronaut ever to board a Chinese space station.',
      sum: [
        ['Orbital launches', '0 — Pakistan has no launch vehicle. Every payload flies on a Chinese rocket'],
        ['Satellites flown', '3 in the window: PRSC-EO2 (12 Feb, Smart Dragon 3), PRSC-EO3 (25 Apr, Long March 6), plus PRSC-EO1 in January 2025 — five SUPARCO satellites in fifteen months'],
        ['Notable success', 'Muhammad Zeeshan Ali aboard Shenzhou 24 on 24 November — the first foreign astronaut to board Tiangong, and the first Pakistani in orbit'],
        ['Fleet', '13 spacecraft in orbit as of October 2026; 10 of the 13 launched on Chinese rockets'],
        ['Achievements', 'Pak-SBAS navigation augmentation announced 15 February; a Pakistani rover manifested on Chang\'e-8'],
        ['Announced for next', 'Continued Chinese multi-launch arrangements; Chang\'e-8 integration toward 2028; Space Vision 2040 as the long horizon']
      ],
      body: [
        'Pakistan did not launch a rocket in 2026 and will not launch one for years. That is the frame for everything else, and SUPARCO does not pretend otherwise.',
        'What it did do was fly. **PRSC-EO2** went up on a Chinese Smart Dragon 3 on 12 February — [SUPARCO\'s second indigenous electro-optical satellite](https://www.dawn.com/news/1995020), though sources disagree on the pad, with some placing it at the Yangjiang sea platform and others at Jiuquan. **PRSC-EO3** followed from Taiyuan on 25 April under a multi-launch arrangement with China Great Wall Industry Corporation. That makes five SUPARCO satellites in fifteen months, and [thirteen Pakistani spacecraft in orbit, ten of them launched by China](https://keeptrack.space/deep-dive/pakistans-satellites).',
        'The year\'s event, though, was human. On 24 November **Muhammad Zeeshan Ali**, a Pakistan Air Force pilot, launched on Shenzhou 24 and became [the first foreign astronaut ever to board China\'s Tiangong station](https://www.space.com/space-exploration/human-spaceflight/pakistani-astronaut-becomes-1st-international-visitor-to-chinas-tiangong-space-station-photos). He returned on Shenzhou-23 on 29 November after about five days, having run four joint experiments including microalgae and quinoa seeds. Two Pakistani candidates had been training in Beijing since a [February 2025 agreement](https://www.aljazeera.com/news/2026/11/24/pakistans-zeeshan-ali-set-for-historic-flight-to-chinas-space-station).',
        '**China chose Pakistan first, and that is the story.** Tiangong has been in orbit since 2021 and could have hosted a European, a Gulf state partner or a Belt and Road showcase nation. Giving the first foreign seat to Pakistan is a statement about who the Chinese station is for — aimed squarely at an ISS partnership that excluded both countries, and at a region where the comparison with India\'s Gaganyaan timeline writes itself.',
        'The dependency underneath is total and openly acknowledged. [Pakistan is buying access and prestige; China is demonstrating that its launch industry and its station serve partners](https://thediplomat.com/2026/05/can-pakistan-make-its-space-program-great-again/). A Pakistani rover is manifested on Chang\'e-8 around 2028. **Pak-SBAS**, a satellite-based navigation augmentation system, was announced on 15 February.',
        'The open question for 2027 is whether November was the start of a programme or a single flight. A second Pakistani astronaut would answer it.'
      ]
    },
    {
      k: 'rpo', h: 'Proximity Operations', sub: 'Four events · one without permission',
      card: 'Cooperative servicing, open inspection, a spaceplane rehearsal — and one satellite that parked beside somebody else\'s.',
      sum: [
        ['The four that mattered', 'Shijian-25/21 refuelling (China, from Jun 2025) · GSSAP handoff over Shijian-29 (US, 14-18 Mar) · spaceplane subsatellite inspection (China, Jun) · Cosmos 2612 / ICEYE-X36 (Russia, 18 Oct)'],
        ['Most capable', 'China — the only actor to have apparently transferred propellant between two satellites in geostationary orbit'],
        ['Most transparent', 'United States — GSSAP operates openly and its manoeuvres are reported by commercial trackers'],
        ['Most provocative', 'Russia — the only 2026 approach performed on another operator\'s spacecraft without consent, and on a commercial one'],
        ['Closest measured', 'Under 0.79 km at the 95th percentile (preprint); 39 m from NAZAR\'s own element-set history; 26 m reported by Militarnyi; ~1 km from Vantor imagery. The spread is method, not dispute'],
        ['Consequence', 'None. No sanction, no stated response, no norm invoked that held']
      ],
      body: [
        'Four events define this thread, and the distinction between them is consent.',
        '**Shijian-25 and Shijian-21** (from June 2025) was cooperative: two satellites belonging to the same operator, meeting deliberately, with [roughly 142 kg of hydrazine apparently transferred](https://www.china-in-space.com/p/china-appears-to-have-refueled-a). Technically the most advanced thing anyone did. Politically, unremarkable — you may do what you like with your own spacecraft.',
        'The [**GSSAP handoff over Shijian-29**](https://spacenews.com/u-s-gssap-satellites-execute-geo-handoff-to-monitor-chinas-shijian-29-spacecraft/) (14-18 March) was uninvited but distant and open. Two American inspectors took positions east and west of a Chinese pair for simultaneous viewing. Commercial trackers saw it and said so. This is observation at a range nobody calls dangerous.',
        'The [**spaceplane subsatellite**](https://thedebrief.org/a-new-cold-war-is-unfolding-in-orbit-as-china-advances-satellite-surveillance/) (June) was cooperative again, and the most instructive. Release, approach, circle, return — the complete sequence, practised on a target that was not going to object.',
        '**Cosmos 2612 against ICEYE-X36** (18 October) was the only one performed on another operator\'s satellite without permission, and the target was commercial. [41.4 hours inside 5 km, under 0.79 km at closest approach, relative velocity near 0.08 m/s](https://arxiv.org/abs/2611.29531), and a geometry the analysis says could not have arisen naturally. ICEYE reports X36 still operational. **Nothing was done about it**, and that is the precedent 2027 inherits.',
        'There is a technical lesson in this thread that anybody tracking these events should take away. **A single element set cannot reconstruct a manoeuvre.** SGP4 propagates one unperturbed mean orbit, so running a post-event element set backwards through a burn gives you where the satellite *would* have been had it never manoeuvred. NAZAR\'s own Dog-Fights page reported **471 km** for this pass from bundled elements, and **39 m** once it used the published element-set history. Same code, same satellites, same instant — four orders of magnitude apart, because of which elements were fed in.',
        'A word on vocabulary, too. [Gen. Michael Guetlein described Chinese satellites practising "dogfighting in space" in March 2025](https://breakingdefense.com/2025/03/5-chinese-satellites-practiced-dogfighting-in-space-space-force-says/), later tied to 2024 operations involving three Shiyan-24C and the Shijian-6 05A/B pair. The phrase has [no agreed technical meaning](https://www.cnn.com/2025/03/21/china/china-space-force-dogfighting-satellites-intl-hnk) and orbital dynamics are nothing like air combat. It stuck anyway, and it shapes how everything in this category now gets read.'
      ]
    },
    {
      k: 'refuel', h: 'Refuelling & Servicing', sub: 'China did it. The West scheduled it.',
      card: 'One actor has moved propellant between satellites in orbit. Everyone else is still planning the demonstration.',
      sum: [
        ['Done', 'China — roughly 142 kg of hydrazine apparently transferred from Shijian-25 to Shijian-21 in GEO, potentially extending its life by eight years. Never officially confirmed'],
        ['Flying', 'Northrop Grumman\'s Mission Robotic Vehicle (MRV-1), launched 21 July on a Falcon 9 — a life-extension servicer, not a refueller'],
        ['Scheduled', 'Tetra-5 (Astroscale APS-R with Orbit Fab, ~30 kg hydrazine in GEO plus a depot top-up) and Tetra-6 (Northrop, feeding the GAS-T tanker). Reported timing ranges from 2026 to 2028'],
        ['Standards', 'The Space Force has approved two competing docking interfaces — Orbit Fab\'s RAFTI and Northrop\'s PRM'],
        ['Why it matters', 'A refuellable satellite can manoeuvre without rationing. Every proximity operation on this page is ultimately limited by propellant']
      ],
      body: [
        'The asymmetry here is the starkest in the whole wrap-up, and it is not close.',
        '[China appears to have transferred about 142 kilograms of hydrazine between two satellites in geostationary orbit during 2025](https://www.china-in-space.com/p/china-appears-to-have-refueled-a), potentially adding eight years to Shijian-21\'s working life. The two spacecraft later separated and manoeuvred independently, which is the strongest available evidence that it worked. China has never acknowledged it, so this is an inference from publicly observable orbital behaviour — but it is an inference many independent analysts reached separately.',
        'The United States spent 2026 preparing. [**Tetra-5**](https://www.airandspaceforces.com/space-force-satellite-refueling-demos/) pairs Astroscale\'s APS-R with an Orbit Fab depot to move around 30 kg of hydrazine in geostationary orbit and then top the servicer back up; **Tetra-6** supports Northrop\'s GAS-T tanker. Reported timing has ranged across three years depending on the source, which is itself informative. Northrop\'s **Mission Robotic Vehicle** did fly, on 21 July — but MRV installs life-extension pods on existing satellites, which is a different capability from pumping fuel.',
        'Underneath the demonstrations sits a standards fight that will decide more than either. The Space Force has [approved two competing docking interfaces](https://defensescoop.com/2026/05/22/space-force-accelerating-work-to-operationalize-on-orbit-logistics-tech/): Orbit Fab\'s **RAFTI** and Northrop\'s **PRM**. Whichever becomes the default determines which servicers can reach which satellites for the next twenty years, and nobody has to lose a flight for that to be settled badly.',
        '**Why this category belongs on a page about counterspace**: propellant is the binding constraint on every manoeuvre described elsewhere here. A satellite that can be refuelled can loiter, approach, reposition and repeat without rationing. The same technology that extends a communications satellite\'s commercial life extends an inspector\'s operational one, and there is no technical distinction between the two.'
      ]
    },
    {
      k: 'gnss', h: 'Navigation', sub: 'Three constellations healthy. One nearly wasn\'t.',
      card: 'GPS completed, BeiDou at fifty, Galileo growing — and NavIC running on three satellites until October.',
      sum: [
        ['GPS', 'Complete. SV09 on 28 January and SV10 on 21 April finished the ten-satellite Block III run; SV10 is the second with a laser retroreflector array'],
        ['BeiDou', 'Five backup satellites formally entered service on 31 March. CSNO reported 50 satellites in orbit (13 Mar) and 37 in basic navigation service (14 Sep)'],
        ['Galileo', '34 launched as of 31 August (4 IOV, 30 FOC). FM33 and FM34 flew on an Ariane 62 on 17 December 2025; FM29 and FM30 were slated for December 2026'],
        ['GLONASS', 'Three replenishments — Kosmos 2619 (24 Aug), Kosmos 2620 (17 Sep), Kosmos 2621 (7 Nov). Steady maintenance, no expansion'],
        ['NavIC', 'Restored to its minimum operational configuration of four satellites by NVS-03 on 30 October — ISRO\'s own words'],
        ['QZSS', 'Michibiki 5 lost on an H3 on 22 December 2025; Michibiki 7 successfully replaced it on 10 August 2026'],
        ['Augmentation', 'China launched CentiSpace-1 LEO augmentation satellites twice (22 Mar, 17 Jun). Pakistan announced Pak-SBAS on 15 February']
      ],
      body: [
        'Navigation is the quietest category on this page and the one most people actually depend on, which is why its one near-failure deserves top billing.',
        '**NavIC spent most of 2026 below strength.** When ISRO launched NVS-03 on 30 October it described the result as [restoring the *minimum operational configuration of four satellites*](https://www.aninews.in/news/national/general-news/isro-places-nvs-03-satellite-in-orbit-restores-navic-to-minimum-operational-configuration20261031011359/) — the most candid statement any agency made about a navigation system all year. A regional constellation designed around seven operational satellites had been running on three. Four is a floor, not a constellation, and further NVS launches are now urgent rather than scheduled.',
        'Everyone else had a good year. **GPS** finished its Block III refresh with [SV09 in January and SV10 in April](https://en.wikipedia.org/wiki/GPS_Block_III), the latter carrying a laser retroreflector array that lets the orbit be determined independently of the satellite\'s own signal — a small thing with real implications for trust. **BeiDou** formally brought five backup satellites into service on 31 March, with [CSNO reporting 50 satellites in orbit and 37 providing basic navigation service](https://orbitalradar.com/navigation-constellations); the gap between those two numbers is retired BeiDou-2 hardware still aloft. **Galileo** stood at 34 launched by late summer and flew FM33 and FM34 on an Ariane 62 in December 2025. **GLONASS** replenished three times in four months, which is maintenance rather than growth, but it is maintenance that happened.',
        'Japan deserves a note for recovery speed. The [H3 lost **Michibiki 5** on 22 December 2025](https://en.wikipedia.org/wiki/Quasi-Zenith_Satellite_System) — a navigation satellite destroyed on launch, the worst outcome available — and had **Michibiki 7** successfully in orbit on the same vehicle configuration by 10 August. Eight months.',
        'The growth area is augmentation rather than core constellations. China launched **CentiSpace-1** low-orbit augmentation satellites twice in 2026, a layer that sharpens BeiDou rather than replacing it, and Pakistan announced **Pak-SBAS** in February. Rocket Lab also flew the **LEO-PNT Pathfinder A** for ESA on 28 March — Europe testing whether navigation from low orbit can supplement a medium-orbit constellation. If that works, the shape of this category changes in the 2030s.'
      ]
    },
    {
      k: 'debris', h: 'Break-ups & Debris', sub: 'Five fragmentations · zero confirmed causes',
      card: 'Five satellites came apart in eleven months. Nobody has explained a single one of them.',
      sum: [
        ['The five', 'Luch/Olymp-1 (30 Jan, ≥3 fragments, graveyard orbit) · Starlink 34343 (29 Mar, 560 km) · Yaogan 50-02 (Jul-Sep, 43 catalogued) · USA 32 (13 Sep, 775 km) · Meteor 2-7 (5 Oct, tens of fragments)'],
        ['Confirmed causes', 'None. Not one of the five'],
        ['Worst in persistence', 'Yaogan 50-02 — 600 to 1,100 km in a retrograde orbit where drag is weak and closing speeds with normal traffic are high. Decades, not years'],
        ['Common factor', 'Four of the five were derelict objects nobody was operating — the ones no manoeuvre can save and no operator is watching'],
        ['Who found them', 'Commercial trackers, mostly: LeoLabs, Aldoria, Comspoc, Vantor, KeepTrack, and in India\'s case Digantara. Governments confirmed afterwards'],
        ['The warning', 'ESA\'s 2026 Space Environment Report cautions that collisions could cascade until orbital regions become unusable']
      ],
      body: [
        'Five catalogued fragmentations in roughly eleven months. Taken one at a time each is a curiosity; taken together they are the most quietly alarming thing on this page.',
        '[**Luch/Olymp-1** came apart on 30 January](https://www.space.com/space-exploration/launches-spacecraft/russian-inspector-satellite-appears-to-break-apart-in-orbit-raising-debris-concerns), shedding at least three fragments. It had been moved to a graveyard orbit in October 2025 — **the correct disposal, done properly** — and became debris anyway. Jonathan McDowell suggested an external debris impact as one possibility.',
        '[**Starlink 34343** fragmented at about 560 km on 29 March](https://earthsky.org/space/starlink-satellite-breaks-up-debris-artemis-risk/); LeoLabs assessed an internal cause rather than a collision. With over eleven thousand Starlink satellites in orbit, the statistics guarantee more of these.',
        '[**Yaogan 50-02** is the worst of the five](https://spacedomain.substack.com/p/chinas-yaogan-50-02-space-debris). Fragments began separating around 20 July; 43 were catalogued by 4 September, with [KeepTrack\'s automated notice flagging 62](https://keeptrack.space/ktoc-notice/kt-20260904-100564-fra-yaogan-50-02-deb-fragmentation) pending confirmation. The bus kept operating and the altitude history shows no clear perturbation, which argues against a collision. The debris is [between 600 and 1,100 km in a **retrograde** orbit](https://gizmodo.com/chinese-satellite-breaks-apart-in-rare-orbit-that-could-hold-debris-for-centuries-2000808645) — weak drag, high closing speeds against everything else up there, and a residence time measured in decades.',
        '[**USA 32** broke up at 775 km on 13 September](https://thedebrief.org/mystery-surrounds-destruction-of-u-s-spy-satellite-in-orbit-as-officials-assess-possible-danger-to-spacecraft/) after thirty-eight years. Fragments were slow-moving, so not violent. [A failed pressure tank or battery is one hypothesis, a debris strike another](https://behindtheblack.com/behind-the-black/points-of-information/a-defunct-american-reconnaissance-satellite-from-the-80s-breaks-up/); no evidence supports deliberate destruction. [**Meteor 2-7** followed on 5 October](https://earthsky.org/space/another-satellite-breakup-meteor-2-7-oct-5-2026/) over Western Australia, tens of fragments, cause disputed between collision and an internal energetic source.',
        '**The pattern is the finding.** Four of the five were dead objects — nothing to command, nothing to manoeuvre, nobody monitoring. Leftover propellant, ageing batteries, decades of thermal cycling and untracked debris strikes are all plausible mechanisms and **not one has been confirmed for any of the five**. A year on, nobody has explained anything.',
        'None of this was a Kessler event, and it is worth saying so plainly. But [ESA\'s 2026 Space Environment Report warns about exactly the mechanism on display](https://en.wikipedia.org/wiki/List_of_space_debris_producing_events): fragmentations in shells where drag is too weak to clean up afterwards, adding tracked and untracked objects to orbits that already carry traffic. Five uncommanded break-ups of derelict hardware in under a year is how that story would start.'
      ]
    },
    {
      k: 'isr', h: 'Intelligence & Surveillance', sub: 'The commercial layer became the operational layer',
      card: 'When commercial radar becomes militarily useful, commercial satellites become military targets. October proved it.',
      sum: [
        ['NRO commercial radar', 'Narrowed to Capella, ICEYE US and Umbra in August — three of an original five, after modelling, simulation and on-orbit assessment'],
        ['RF geolocation', 'HawkEye 360 extended 23 months in December 2025; three more HawkEye satellites launched on an Electron on 23 October'],
        ['Largest award', 'SpaceX, $4.16bn in May, for Space-Based Airborne Moving Target Indicator — tracking aircraft from orbit'],
        ['China', 'The Yaogan 40, 49, 50, 51, 53 and 56 series plus TJS 22-27 in GEO. Volume unmatched by anyone'],
        ['India', 'SAMOOHA ELINT tendered to private industry; a 12-satellite EO constellation contracted to four startups; Digantara\'s MOSAIC tracking network'],
        ['The warning shot', 'ICEYE-X36, a commercial radar satellite, was the target of the year\'s most aggressive proximity operation']
      ],
      body: [
        'The structural change of 2026 is that commercial imaging stopped being a supplement and became part of the operational architecture — and then found out what that costs.',
        'The NRO made the shift explicit. In August it [consolidated its radar buy to **Capella, ICEYE US and Umbra**](https://www.satellitetoday.com/government-military/2026/08/05/capella-iceye-us-and-umbra-receive-nro-commercial-sar-contracts/), the three of five original providers that survived modelling, simulation and on-orbit assessment — a procurement decision made on measured performance rather than promise. [HawkEye 360\'s radio-frequency geolocation contract had been extended 23 months](https://breakingdefense.com/2025/12/nro-extends-contracts-for-4-providers-readies-new-acquisition-approach/) the previous December, and three more HawkEye satellites went up on an Electron on 23 October.',
        'The clearest signal of direction, though, is [SpaceX\'s **$4.16 billion** award in May for Space-Based Airborne Moving Target Indicator](https://newspaceeconomy.ca/2026/08/18/what-is-the-u-s-space-force-becoming-as-its-mission-budget-and-acquisition-system-expand/). Tracking aircraft in flight from orbit is a mission that used to require aircraft. Moving it to a proliferated constellation changes what air defence means.',
        '**And then October happened.** The target of the year\'s most aggressive proximity operation was [**ICEYE-X36** — a Finnish *commercial* radar satellite](https://arxiv.org/abs/2611.29531) from a company whose imagery has been used in Ukraine, and one of the three the NRO had just selected. That is not a coincidence, and the lesson is uncomfortable: when a commercial constellation becomes operationally significant, its satellites become objects of military interest, and the company carries a risk it never priced.',
        'China built volume nobody else approached. Across the window the Yaogan 40, 49, 50, 51, 53 and 56 series flew repeatedly — often three to six satellites at a time — alongside TJS 22 through 27 in geostationary orbit, a cover-designated series Western analysts read as signals intelligence and China describes as communications technology verification. Nobody is matching that launch rate for surveillance payloads.',
        'India approached the same problem from the other end: [an ELINT tender to private industry](https://idrw.org/isro-seeks-private-industry-partners-to-build-three-elint-satellites-under-samooha-program/), a [twelve-satellite EO constellation contracted to four startups](https://spacebandits.io/countries/india), and a privately built ground-based tracking network. Buying capability from your own commercial sector rather than building it in-house is now a recognisable national strategy, and three countries are running it simultaneously.'
      ]
    },
    {
      k: 'star', h: 'Starlink & Starshield', sub: '11,208 in orbit · 46% of all launch',
      card: 'One company operates the largest constellation ever built, supplies the largest government one, and flies nearly half of everything that goes up.',
      sum: [
        ['Starlink in orbit', '11,208 on 18 November 2026 (McDowell); about 13,122 launched cumulatively — the difference is deorbited and failed spacecraft'],
        ['Starshield', 'About 241 satellites for US government customers. Neither SpaceX nor the government publishes a figure; this comes from trackers'],
        ['Direct-to-cell', 'Roughly 640-650 satellites — a subset of the Starlink total, not an addition'],
        ['Authorised', 'The FCC cleared a further 7,500 Gen2 satellites, taking the approved Gen2 total to 15,000'],
        ['Launch share', 'SpaceX flew 137 of 299 orbital launches worldwide in 2026 — 46%. No operator has ever held that share'],
        ['Competition', 'Amazon Leo flew on Atlas V, Ariane 64, Falcon 9 and Vulcan; the Vulcan flight failed on 15 November. China\'s SatNet and SpaceSail launched roughly thirty times between them'],
        ['Fragmentation', 'Starlink 34343 broke up at 560 km on 29 March — internal cause, per LeoLabs']
      ],
      body: [
        'Jonathan McDowell counted [**11,208 Starlink satellites in orbit on 18 November 2026**](https://keeptrack.space/live-count/how-many-satellites-does-spacex-have), against roughly 13,122 launched since 2019; the difference is spacecraft deorbited or failed. Around **241 Starshield** satellites fly alongside them for US government customers — a figure that exists only because trackers count it, since neither SpaceX nor the government publishes one. The [NRO describes its Starshield-derived proliferated constellation as the largest government constellation in history](https://en.wikipedia.org/wiki/SpaceX_Starshield).',
        'The number that should hold attention, though, is **46%**. SpaceX flew 137 of the 299 orbital launches worldwide in 2026 — not 46% of American launch, 46% of *all* launch, by every country and operator combined. In 2025 the figure was over half. No single operator in the history of spaceflight has held anything like that share.',
        'Stack it up: the largest commercial constellation ever built, the supplier of the largest government constellation, [a $4.16 billion contract to track aircraft from orbit](https://newspaceeconomy.ca/2026/08/18/what-is-the-u-s-space-force-becoming-as-its-mission-budget-and-acquisition-system-expand/), the vehicle that carries most American national-security payloads, and Starship on top. Any sentence about "Western launch capacity" is substantially a sentence about one firm, and 2026 was the year the alternatives stumbled: **New Glenn failed in April**, **Vulcan failed in November** on Amazon\'s first dedicated flight.',
        'Competition is real but behind. **Amazon Leo** — the former Kuiper — flew at least eight times across the window on four different vehicles, which is an impressive logistics achievement and a sign of how hard it is to find capacity when SpaceX is using most of its own. China ran two constellations in parallel: **SatNet** (Guowang) reached group 30 by November, and **SpaceSail** (Qianfan) reached polar group 17, between them accounting for roughly thirty launches.',
        'The constellation also produced one of the year\'s five fragmentations. [**Starlink 34343** broke up at about 560 km on 29 March](https://earthsky.org/space/starlink-satellite-breaks-up-debris-artemis-risk/), internal cause per LeoLabs. With eleven thousand satellites aloft and thousands more authorised, the base rate for this is not zero and never will be.'
      ]
    }
  ];

  // ── launch tables ────────────────────────────────────────────────────
  var LAUNCH = {
    note: 'Counted from the Launch Library database on 14 December 2026 — 371 records across the window, of which 340 had flown. Trackers disagree on totals because they treat failed attempts, suborbital Starship flights and deep-space missions differently; these are launches that left the pad with an orbital target.',
    y2026: [
      ['United States', '171', '57%', 'SpaceX 137 of them. Four national failures: New Glenn, Vulcan and two small launchers'],
      ['China', '92', '31%', 'Two state failures (Long March 3B/E, Long March 7A) plus two commercial demo losses'],
      ['Russia', '19', '6%', 'No failures. Roscosmos counts ~60 spacecraft, which counts payloads not launches'],
      ['Europe', '8', '3%', 'Ariane 6, Vega-C, and Isar Aerospace\'s Spectrum reaching orbit on 5 September'],
      ['India', '4', '1%', 'PSLV-C62 failed; Vikram-1, EOS-05 and NVS-03 succeeded'],
      ['Japan', '4', '1%', 'KAIROS failed in March; H3 flew three times including the Michibiki 7 recovery'],
      ['South Korea', '1', '<1%', 'Nuri with five NeonSat satellites, 7 October'],
      ['<b>Total flown</b>', '<b>299</b>', '<b>100%</b>', 'To 14 December. Eight failures — a 97.3% success rate']
    ],
    dec25: [
      ['United States', '18', '44%', 'SpaceX 13'],
      ['China', '16', '39%', 'Including two reusable first flights: Zhuque-3 and Long March 12A'],
      ['Russia', '2', '5%', 'Obzor-R No.1 and the AIST-2T pair'],
      ['Europe', '2', '5%', 'Vega-C with KOMPSAT-7; Ariane 62 with Galileo FM33/FM34'],
      ['Japan / Korea / India', '3', '7%', 'Two failures (H3 with Michibiki 5, HANBIT-Nano); LVM-3 succeeded'],
      ['<b>Total</b>', '<b>41</b>', '<b>100%</b>', 'One of the busiest single months on record']
    ],
    monthly: true
  };

  // ── 2027 ─────────────────────────────────────────────────────────────
  var PRED = [
    {
      k: 'china', h: 'China', conf: 'high', cl: 'High',
      li: ['**Chang\'e-7 to the lunar south pole in early 2027** — on the published schedule, from a programme that has not missed a lunar date.',
           '**Mengzhou-1 uncrewed** and the **triple-core Long March 10 debut**, both slipped out of 2026 and now on the critical path to a crewed landing before 2030. The Long March 10A demo is already on the December manifest and likely to move.',
           '**More proximity operations, and more openly.** Refuelling, spaceplane inspection, and a reported intercept — three distinct demonstrations in two years is a cadence, not a run of one-offs.',
           '**Watch for**: whether China ever acknowledges the October test. Continued silence is itself an answer.']
    },
    {
      k: 'usa', h: 'United States & USSF', conf: 'med', cl: 'Mixed',
      li: ['**Artemis III in 2027, but redesignated** — now a crewed low Earth orbit demonstration of rendezvous and docking with commercial landers, not a landing. The first landing is Artemis IV in 2028.',
           '**Golden Dome gates continue** toward a 2028 demonstration. Funded through reconciliation rather than appropriation, which leaves it unusually exposed to a single political decision.',
           '**Tetra-5 and Tetra-6** refuelling demonstrations. If Tetra-5 transfers propellant, the US closes a gap China opened in 2025.',
           '**New Glenn and Vulcan must return to flight.** Both failed in 2026, and the concentration problem does not improve until they fly reliably.']
    },
    {
      k: 'india', h: 'India', conf: 'med', cl: 'Mixed',
      li: ['**Gaganyaan G1 uncrewed** — the chairman said December 2026 on 12 November; officials quoted on 21 November said not before February 2027. Treat 2027 as the window.',
           '**PSLV return to flight** is the single most important item on ISRO\'s calendar. Two consecutive losses is a commercial problem before it is an engineering one.',
           '**NavIC keeps rebuilding.** Four satellites is a floor; more NVS launches are not optional.',
           '**Skyroot flies commercially** — the first is already manifested for December 2026 and will likely slip into 2027. SAMOOHA and SBS-3 contracts land with private industry.']
    },
    {
      k: 'russia', h: 'Russia', conf: 'high', cl: 'High',
      li: ['**Cadence stays near 16-20 launches.** Nothing in 2026 suggests capacity to grow it.',
           '**Soyuz MS-30 in March 2027** and continued ISS rotation — the part of the relationship nothing has touched.',
           '**ROS progresses slowly.** Target modules are not expected until 2033; 2027 is hardware and ground infrastructure.',
           '**More inspector activity is likely.** Cosmos 2612 established that Russia will close on another operator\'s satellite and loiter, and nothing was done about it.']
    },
    {
      k: 'pakistan', h: 'Pakistan', conf: 'med', cl: 'Mixed',
      li: ['**More Chinese-launched satellites** under the Great Wall arrangement — the cadence has been about two a year.',
           '**No indigenous orbital launch.** Nothing announced suggests a vehicle this decade; Space Vision 2040 is the stated horizon.',
           '**Chang\'e-8 rover integration** continues toward a 2028 flight.',
           '**Watch for**: a second Pakistani astronaut. That would turn November from a gesture into a programme.']
    },
    {
      k: 'debris', h: 'The orbital environment', conf: 'low', cl: 'Directional',
      li: ['**Expect more uncommanded fragmentations.** Five in eleven months with no confirmed cause for any of them is a base rate, and the derelict population only grows.',
           '**The Yaogan 50-02 and USA 32 debris will not clear.** Retrograde at 600-1,100 km and 775 km respectively — any 2027 conjunction reporting in those shells traces back to 2026.',
           '**Attribution keeps improving.** LeoLabs, Aldoria, Slingshot, Comspoc, Vantor and now Digantara called most of this year\'s events before any government did.',
           '**Watch for**: the first confirmed cause of a 2026 break-up. A year on, nobody has explained one, and that silence is its own finding.']
    }
  ];

  window.WRAP_DATA = {
    MONTHS: MONTHS, DOSSIERS: DOSSIERS, LAUNCH: LAUNCH, PRED: PRED,
    LL: LL, W26: W26, W25: W25, NSF: NSF
  };
})();

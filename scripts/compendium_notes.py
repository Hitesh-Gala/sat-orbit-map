# compendium_notes.py — the editorial layer behind the PRC Orbital Catalog.
#
# gen_compendium.py supplies the facts a catalogue can settle on its own:
# name, NORAD and COSPAR id, launch and decay date, apogee/perigee,
# inclination, owner and launch site.  What it cannot supply is what a
# satellite is FOR, which for most of the interesting Chinese programmes is
# not announced and has to be read off orbit, launch vehicle, cadence and
# whatever the analyst community has published.
#
# So every assessment here carries its ground.  Where an attribution is
# inferred rather than confirmed, it says so — "assessed", "reported",
# "consistent with" — and where the open sources disagree, the remark says
# that too rather than picking a side.  A catalogue that states a guess as a
# fact is worse than one that admits the gap.
#
# Named open sources used, and what each is good for:
#   Jonathan McDowell, GCAT / "Space Activities" annual (planet4589.org)
#       — orbital reality, class attributions for TJS and other cover names.
#   Gunter's Space Page (space.skyrocket.de)  — bus lineage, series grouping.
#   SpaceNews, Andrew Jones                   — launch reporting and context.
#   ISR University (isruniversity.com)        — GEO manoeuvre and RPO watch.
#   WMO OSCAR (space.oscar.wmo.int)           — instrument specs, data policy.
#   eoPortal (ESA)                            — civil/dual-use mission detail.
#   USCC, "China's Space and Counterspace Capabilities" (uscc.gov)
#       — the institutional picture: who tasks what.
#   CelesTrak SATCAT                          — the catalogue itself.

MIL = "<span class='flag flag-mil'>MIL</span>"
DUAL = "<span class='flag flag-dual'>DUAL</span>"
CIV = "<span class='flag flag-civ'>CIV</span>"
COM_ = "<span class='flag flag-com'>COM</span>"

# ---------------------------------------------------------------------------
# SERIES — matched against the catalogue name in order, first hit wins.
#   pattern : regex, matched case-insensitively against the full object name
#   series  : the label shown under the satellite name
#   func    : ISR NAV COM MET RPO SCI EW OCN ENV BRD
#   note    : the remark every member of the series carries unless it has an
#             individual one in SATS below
# ---------------------------------------------------------------------------
SERIES = [
    # ---- the two megaconstellations -------------------------------------
    dict(pattern=r"^HULIANWANG DIGUI", series="Guowang (SatNet) GW", func="BRD", note=(
        DUAL + "China's state megaconstellation, catalogued under the literal Chinese "
        "<i>hulianwang digui</i> (internet, low orbit) rather than its programme name. Run by "
        "China SatNet (中国星网), a central SOE created in 2021 and reporting to SASAC, not to CASC. "
        "Two ITU-filed shells: <b>GW-A59</b>, 6,080 satellites at 500–600 km, and <b>GW-2</b>, 6,912 at "
        "~1,145 km — 12,992 in all. Deployment is batched by rocket: Long March 5B carries 10 per "
        "flight, Long March 8A and Long March 12 nine, Long March 6A five from Taiyuan. The 2026 "
        "groups have gone to two inclinations, ~50° and ~86.5°, though published tracking does not "
        "map groups to shells cleanly. Stated ramp is 310 satellites in 2026, 900 in 2027 and 3,600 a "
        "year from 2028; the counted cadence is running behind that. No broadband service had opened "
        "to subscribers as of October 2026 — the system is still in test. Military relevance is "
        "structural rather than declared: a sovereign, state-owned broadband layer is resilient "
        "communications infrastructure whoever the subscribers turn out to be.")),

    dict(pattern=r"^HULIANWANG JISHU SHIYAN", series="Guowang technology test", func="BRD", note=(
        DUAL + "Internet technology-test satellites — the Guowang programme's prototypes and "
        "in-orbit demonstrators rather than production spacecraft. They fly ahead of, and alongside, "
        "the <i>Hulianwang Digui</i> production batches and are the vehicles on which bus, "
        "inter-satellite link and payload choices for the operational shells are proven.")),

    # The newest Guowang batches are catalogued under the programme name
    # rather than the literal Chinese, so both spellings have to be caught or
    # the latest launches fall out of the series.
    dict(pattern=r"^GUOWANG", series="Guowang (SatNet) GW", func="BRD", note=(
        DUAL + "A Guowang production satellite, catalogued under the programme name rather than "
        "the <i>hulianwang digui</i> spelling the earlier batches carry — the same constellation, "
        "a later cataloguing convention. Run by China SatNet against ITU filings for 12,992 "
        "satellites across a 500–600 km shell and a ~1,145 km shell.")),

    dict(pattern=r"^HULIANWAN GAOGUI", series="Guowang high-orbit (GW-2)", func="BRD", note=(
        DUAL + "<i>Hulianwan gaogui</i> — internet, <b>high</b> orbit, against the <i>digui</i> "
        "(low orbit) of the main batches. These are the prototypes for Guowang's upper shell, the "
        "~1,145 km GW-2 layer, where a smaller number of satellites covers the same ground at the "
        "cost of latency.")),

    dict(pattern=r"^(QIANFAN|THOUSAND SAILS|SPACESAIL)", series="Qianfan (Thousand Sails) G60",
         func="BRD", note=(
        COM_ + "Thousand Sails (千帆), the Shanghai-backed commercial answer to Starlink, run by "
        "Spacesail (Shanghai Yuanxin Satellite Technology) out of the G60 science-and-technology "
        "corridor and funded substantially by the Shanghai municipal government. Filed for ~15,000 "
        "satellites; the flat-panel stackable bus is built on a production line explicitly modelled "
        "on Starlink's. Distinct from Guowang in ownership and intent — Spacesail has signed "
        "overseas distribution agreements (Brazil, Kazakhstan, Malaysia among them), which makes it "
        "the outward-facing half of China's LEO broadband push. The satellites are notably bright, "
        "and the constellation has drawn the same astronomical objections as its Western analogue.")),

    # ---- the cover-name programmes --------------------------------------
    dict(pattern=r"^TJS", series="TJS (Tongxin Jishu Shiyan)", func="EW", note=(
        MIL + "<i>Tongxin Jishu Shiyan</i> (通信技术试验卫星, 'communications technology experiment "
        "satellite') — a cover designation, not a mission description. CASC announces each one with "
        "near-identical boilerplate about communications, broadcasting and data-transmission "
        "technology verification, and releases nothing further. The analyst consensus, led by "
        "Jonathan McDowell's GCAT and Gunter's Space Page, is that TJS bundles at least three "
        "distinct programmes: a <b>Qianshao-3</b> SIGINT class, a <b>Huoyan-1</b> missile "
        "early-warning class, and an unclassified remainder. Attribution to a class is inferred from "
        "orbit, launch vehicle and cadence, never confirmed — Gunter's notes that satellites grouped "
        "together on those grounds may turn out to have different missions.")),

    dict(pattern=r"^(SHIJIAN|SJ)[\s-]", series="Shijian (Practice)", func="RPO", note=(
        DUAL + "<i>Shijian</i> (实践, 'practice') is China's long-running technology-demonstration "
        "line, and the label covers everything from benign materials experiments to the most "
        "closely watched spacecraft in the catalogue. Several Shijian vehicles have performed "
        "documented rendezvous and proximity operations in GEO; commercial trackers "
        "(ExoAnalytic, COMSPOC) and ISR University follow them because an inspection capability and "
        "a co-orbital counterspace capability are the same hardware pointed at different targets.")),

    dict(pattern=r"^SHIYAN", series="Shiyan (Experiment)", func="RPO", note=(
        DUAL + "<i>Shiyan</i> (试验, 'experiment') — the second of China's two generic "
        "technology-test labels. Announced purposes are given as space-environment survey and "
        "new-technology verification. The series is heterogeneous and poorly documented; orbit is "
        "usually the only clue to what an individual vehicle is doing.")),

    dict(pattern=r"^(CHUANGXIN|CX)[\s-]", series="Chuangxin (Innovation)", func="RPO", note=(
        DUAL + "<i>Chuangxin</i> (创新, 'innovation') small technology-test satellites, run largely "
        "by the Chinese Academy of Sciences' Innovation Academy for Microsatellites. Used for "
        "store-and-forward communications trials and component qualification.")),

    # ---- imaging ---------------------------------------------------------
    dict(pattern=r"^YAOGAN", series="Yaogan (Remote Sensing)", func="ISR", note=(
        MIL + "<i>Yaogan</i> (遥感, 'remote sensing') is the PLA's principal imaging-reconnaissance "
        "line, announced only as scientific experiments and land survey. Western analysis has read "
        "the series by orbit since its 2006 start: SSO sun-synchronous singles are optical or SAR "
        "imagers of the JB-series, while the triplet clusters at ~63.4° in formation are naval "
        "electronic-intelligence packages — the direct analogue of the US NOSS ocean-surveillance "
        "constellation, locating ships by time-difference-of-arrival across the three spacecraft. "
        "Yaogan is the largest single named PRC payload family in the catalogue.")),

    dict(pattern=r"^GAOFEN", series="Gaofen (CHEOS)", func="ISR", note=(
        DUAL + "<i>Gaofen</i> (高分, 'high resolution') is the space segment of CHEOS, the China "
        "High-resolution Earth Observation System, managed by SASTIND. The series splits cleanly at "
        "number 8: <b>Gaofen-1 to -7 are genuinely civil</b>, documented in eoPortal and WMO OSCAR "
        "with published instruments and open data, serving agriculture, disaster response and "
        "mapping. <b>Gaofen-8 and above have had no technical detail released at all</b>, which is "
        "itself the evidence analysts rely on — SpaceNews notes the information blackout above GF-7, "
        "and the USCC's counterspace assessment describes PRC space assets as assigned military or "
        "dual-use and mobilisable in a crisis. The civil branding is real; so is the military "
        "customer behind the higher numbers.")),

    dict(pattern=r"^(JILIN|CHANG GUANG)", series="Jilin-1 (Chang Guang)", func="ISR", note=(
        COM_ + "Jilin-1, operated by Chang Guang Satellite Technology — a spin-out of the CAS "
        "Changchun Institute and China's largest commercial imaging constellation, with video as "
        "well as still capability. Chang Guang has stated a 300-satellite goal. Commercially sold "
        "imagery with a declared revisit rate fine enough to be operationally useful, which is why "
        "the constellation appears in military-utility assessments despite its private ownership.")),

    dict(pattern=r"^(GAOJING|SUPERVIEW|SIWEI)", series="SuperView / Gaojing", func="ISR", note=(
        COM_ + "SuperView (Gaojing, 高景) — sub-metre commercial optical imaging operated by China "
        "Siwei / SpaceView. Marketed internationally against Maxar and Airbus imagery.")),

    dict(pattern=r"^(PIESAT|HONGTU)", series="PIESAT / Hongtu", func="ISR", note=(
        COM_ + "PIESAT (Hongtu, 宏图) commercial SAR, flown in close formation so the cluster can "
        "work as a distributed interferometric aperture — the configuration used for high-precision "
        "terrain deformation and digital elevation products rather than single-image spotting.")),

    dict(pattern=r"^(TIANHUI|TH)[\s-]", series="Tianhui (Space Mapping)", func="ENV", note=(
        DUAL + "<i>Tianhui</i> (天绘, 'space mapping') — stereo photogrammetric survey satellites "
        "for topographic mapping, run by the PLA's mapping and surveying establishment. Precision "
        "geodesy is a civil product and a targeting input at the same time.")),

    dict(pattern=r"^(ZIYUAN|ZY)[\s-]", series="Ziyuan (Resources)", func="ENV", note=(
        CIV + "<i>Ziyuan</i> (资源, 'resources') — land-resource survey satellites, including the "
        "long-running CBERS series built jointly with Brazil. Hyperspectral and stereo instruments; "
        "data shared internationally through the CBERS agreement.")),

    dict(pattern=r"^(HUANJING|HJ)[\s-]", series="Huanjing (Environment)", func="ENV", note=(
        CIV + "<i>Huanjing</i> (环境, 'environment') — environmental protection and disaster- "
        "monitoring satellites carrying multispectral, hyperspectral, infrared and in the later "
        "pairs SAR instruments.")),

    dict(pattern=r"^LUDI TANCE", series="Ludi Tance (L-SAR)", func="ENV", note=(
        CIV + "<i>Ludi Tance</i> (陆地探测, 'land exploration') — L-band SAR pair flown in formation "
        "for interferometric measurement of ground deformation: earthquake precursors, landslides, "
        "subsidence and infrastructure monitoring. L-band penetrates vegetation, which also makes it "
        "the band of choice for foliage-penetration applications.")),

    # ---- navigation ------------------------------------------------------
    dict(pattern=r"^(BEIDOU|BDS)", series="BeiDou (北斗)", func="NAV", note=(
        DUAL + "BeiDou is China's global navigation system and the strategic point of the whole "
        "programme: ending dependence on GPS, a system the US can degrade regionally at will. "
        "<b>BDS-3</b> was declared complete in July 2020 with a 30-satellite core — 24 in MEO at "
        "~21,500 km, 3 in inclined geosynchronous orbit (IGSO) and 3 in GEO. The IGSO and GEO "
        "components are what distinguish BeiDou's architecture from GPS: they concentrate signal "
        "strength and availability over China and the Asia-Pacific, including in urban canyons and at "
        "high latitudes where a pure MEO constellation thins out. BeiDou also carries a short-message "
        "two-way service GPS has no equivalent of. Earlier <b>BDS-2</b> spacecraft remain in the "
        "catalogue, some operational, some drifting as spares or retired; replenishment BDS-3 "
        "launches have continued past the 2020 completion date, so the catalogue count runs well "
        "above the 30-satellite nominal constellation.")),

    # LEO-PNT is its own category: BeiDou is a MEO/IGSO/GEO timing-and-
    # ranging system, CentiSpace is a low-orbit augmentation layer that rides
    # on top of it.  Grouping them hid the difference.
    dict(pattern=r"^CENTISPACE", series="CentiSpace (LEO-PNT)", func="PNT", note=(
        COM_ + "CentiSpace — a commercial LEO navigation-augmentation constellation from Beijing "
        "Future Navigation. LEO augmentation sharpens GNSS convergence time and accuracy, and a "
        "LEO signal is far harder to jam than a MEO one because it arrives much stronger.")),

    # ---- communications --------------------------------------------------
    dict(pattern=r"^(ZHONGXING|CHINASAT|CHINA SAT|APSTAR|ASIASAT)", series="ChinaSat / APSTAR GEO",
         func="COM", note=(
        DUAL + "Commercial geostationary communications satellites operated by China Satcom and "
        "APT. Published as civil broadcast and broadband capacity; the same transponders serve "
        "government and military traffic, and several of the fleet are standard dual-use "
        "assumptions in Western assessments.")),

    dict(pattern=r"^TIANLIAN", series="Tianlian (TDRS)", func="COM", note=(
        DUAL + "<i>Tianlian</i> (天链, 'space link') — China's data-relay constellation, the "
        "analogue of NASA's TDRSS. Gives continuous contact with crewed missions and with LEO "
        "spacecraft outside ground-station coverage, which is the enabling layer for near-real-time "
        "tasking and downlink of reconnaissance data.")),

    dict(pattern=r"^TIANTONG", series="Tiantong (mobile comms)", func="COM", note=(
        DUAL + "<i>Tiantong</i> (天通) — geostationary L-band mobile satellite communications, "
        "China's own Inmarsat-equivalent, providing handheld satellite telephony across China and "
        "progressively across the Belt and Road footprint and the Indian Ocean.")),

    dict(pattern=r"^(TIANQI|XINGYUN)", series="Tianqi / Xingyun IoT", func="COM", note=(
        COM_ + "Narrowband LEO constellations for machine-to-machine and internet-of-things "
        "traffic — short bursts from unattended sensors, pipelines, shipping and vehicles rather "
        "than broadband. Tianqi is operated by Guodian Gaoke, Xingyun by CASIC.")),

    dict(pattern=r"^GEESAT", series="Geespace (Geely)", func="COM", note=(
        COM_ + "Geespace, the constellation of the carmaker Geely — built for high-precision "
        "positioning and connectivity for autonomous vehicles, and one of the clearest examples of "
        "Chinese industrial capital entering the LEO business for a non-space end market.")),

    # ---- weather, ocean, science -----------------------------------------
    dict(pattern=r"^(FENGYUN|FY)[\s-]", series="Fengyun (Wind & Cloud)", func="MET", note=(
        CIV + "<i>Fengyun</i> (风云, 'wind and cloud') — China's operational meteorological "
        "satellites, in two families: odd numbers in sun-synchronous polar orbit, even numbers in "
        "geostationary. Fengyun data is distributed internationally through the WMO and is a "
        "genuine public good. The series also carries the programme's worst moment: the destruction "
        "of Fengyun-1C in the January 2007 ASAT test.")),

    dict(pattern=r"^(HAIYANG|HY)[\s-]", series="Haiyang (Ocean)", func="OCN", note=(
        DUAL + "<i>Haiyang</i> (海洋, 'ocean') — ocean colour, sea-surface temperature, salinity "
        "and sea-state satellites. The HY-2 series carries radar altimeters and microwave "
        "scatterometers; altimetry over the ocean is a civil oceanography product and a submarine- "
        "and surface-operations input at once.")),

    dict(pattern=r"^YUNHAI", series="Yunhai", func="MET", note=(
        DUAL + "<i>Yunhai</i> (云海) — atmospheric, marine and space-environment survey, announced "
        "as civil meteorology with a disaster-mitigation role. Yunhai 1-02 was struck by debris from "
        "a Russian Zenit upper stage in March 2021, one of the few confirmed in-orbit collisions.")),

    dict(pattern=r"^(TIANMU|YUNYAO)", series="Tianmu / Yunyao (GNSS-RO)", func="MET", note=(
        COM_ + "Commercial meteorological constellations built on GNSS radio occultation — "
        "profiling the atmosphere by measuring how navigation signals bend as they graze the limb. "
        "A cheap, dense way to feed numerical weather prediction, and the same technique the US "
        "buys commercially from Spire and PlanetiQ.")),

    dict(pattern=r"^(SHENZHOU|SZ)[\s-]", series="Shenzhou (crewed)", func="SCI", note=(
        CIV + "<i>Shenzhou</i> (神舟, 'divine vessel') — China's crewed spacecraft, now flying "
        "rotation missions to the Tiangong station.")),

    dict(pattern=r"^(TIANGONG|TIANHE|WENTIAN|MENGTIAN|TIANZHOU)", series="Tiangong station",
         func="SCI", note=(
        CIV + "The Tiangong space station and its elements — Tianhe core module, the Wentian and "
        "Mengtian laboratory modules, and the Tianzhou cargo freighters that resupply them.")),

    dict(pattern=r"^(CHANGE|CHANG'E|QUEQIAO|YUTU)", series="Chang'e (lunar)", func="SCI", note=(
        CIV + "<i>Chang'e</i> (嫦娥) lunar programme and its Queqiao relay satellites, which make "
        "farside operations possible by holding station beyond the Moon.")),

    dict(pattern=r"^(FSW|JIAN BING)", series="FSW (recoverable)", func="ISR", note=(
        MIL + "<i>Fanhui Shi Weixing</i> — the recoverable film-return reconnaissance capsules that "
        "were China's imaging intelligence capability from 1975 until electro-optical downlink "
        "replaced them. Of historical rather than current interest, and almost all long decayed.")),

    dict(pattern=r"^(KUAIZHOU|KZ)[\s-]", series="Kuaizhou", func="RPO", note=(
        MIL + "Payloads of the Kuaizhou ('fast vessel') solid-fuel launcher, a CASIC system derived "
        "from missile technology and built for responsive launch — the ability to put a replacement "
        "or augmentation satellite up quickly is itself the capability being demonstrated.")),

    dict(pattern=r"^(ZHUHAI|OHS|OVS)", series="Zhuhai-1 (Orbita)", func="ISR", note=(
        COM_ + "Zhuhai-1, operated by Orbita Aerospace — commercial hyperspectral and video "
        "imaging. Hyperspectral data supports material identification rather than shape "
        "recognition, which is why it appears in agricultural and in camouflage-detection contexts "
        "alike.")),

    dict(pattern=r"^(DAMPE|HXMT|INSIGHT|EINSTEIN|SVOM|TAIJI|QUESS|MICIUS|MOZI|XUNTIAN)",
         series="Science mission", func="SCI", note=(
        CIV + "A dedicated science spacecraft rather than an applications satellite. China's "
        "science line includes dark-matter particle detection (DAMPE), X-ray astronomy (Insight- "
        "HXMT, Einstein Probe), gamma-ray burst work with France (SVOM) and the Micius quantum- "
        "communications experiment, which demonstrated satellite-relayed quantum key distribution "
        "for the first time.")),

    # ---- the unclassified rows that turned out to have a story ----------
    dict(pattern=r"^PRC TEST SPACECRAFT", series="Reusable experimental spacecraft", func="RPO",
         note=(
        MIL + "China's <b>reusable experimental spacecraft</b> — an uncrewed spaceplane, launched "
        "on a Long March 2F from Jiuquan and landed horizontally, and the closest analogue to the "
        "US X-37B. Catalogued only as a test spacecraft because China announces nothing beyond "
        "verifying reusable technology and conducting space experiments. The third flight stayed up "
        "<b>267 days</b> (14-Dec-2023 to September 2024) and raised itself from about 300 km "
        "to 600 km in January. US tracking picked up an object alongside it, which Jonathan "
        "McDowell noted could be a deployed subsatellite or simply hardware ejected before de-orbit "
        "— no source settles which. A fourth flight launched on 07-Feb-2026. "
        "<a href='https://spacenews.com/chinas-secretive-reusable-spaceplane-lands-after-267-days-in-orbit/' "
        "target='_blank' rel='noopener noreferrer'>SpaceNews</a>")),

    dict(pattern=r"^DRO-", series="DRO (Earth-Moon navigation)", func="SCI", note=(
        CIV + "The Chinese Academy of Sciences' <b>distant retrograde orbit</b> experiment: DRO-A "
        "and DRO-B far beyond the Moon, with DRO-L in low Earth orbit as the third node, testing "
        "autonomous navigation across cislunar space by inter-satellite ranging rather than from "
        "the ground. It nearly did not happen — the Yuanzheng-1S upper stage failed on "
        "13-Mar-2024 and left the pair tumbling in the wrong orbit. Controllers stopped the "
        "spin using "
        "DRO-B's attitude thrusters, then flew a series of perigee kicks over four months; by "
        "August 2024 tracking showed both in the intended orbit. CAS reported the three-satellite "
        "network operating in March 2026. The salvage is the most impressive piece of flying in "
        "this catalogue. "
        "<a href='https://spacenews.com/mission-team-details-complex-rescue-of-chinese-lunar-spacecraft/' "
        "target='_blank' rel='noopener noreferrer'>SpaceNews</a>")),

    dict(pattern=r"^LONGJIANG", series="Longjiang (HIT)", func="SCI", note=(
        CIV + "Harbin Institute of Technology microsatellites. Longjiang-1 and -2 rode with the "
        "Queqiao lunar relay in May 2018 as a radio-astronomy and amateur-radio pair bound for "
        "lunar orbit; Longjiang-1 was lost on the way, Longjiang-2 reached the Moon and returned "
        "amateur-received imagery before being de-orbited onto the surface. Longjiang-3 (2023) is "
        "a separate Earth-orbiting technology satellite that shares only the name.")),

    dict(pattern=r"^LKW", series="LKW (Ludi Kance)", func="ISR", note=(
        MIL + "<i>Ludi Kance Weixing</i> (陆地勘查卫星, 'land survey satellite') — a short optical "
        "reconnaissance series flown to sun-synchronous orbit in 2017–18 and announced only as land "
        "survey. Treated in Western analysis as military imaging under a civil label, the same "
        "pattern as the higher Gaofen numbers.")),

    dict(pattern=r"^(XW-|CAS-\d)", series="XW / CAS (CAMSAT amateur radio)", func="SCI", note=(
        CIV + "CAMSAT's amateur-radio satellites, carrying linear transponders and telemetry "
        "beacons open to licensed operators worldwide. Each also holds an international OSCAR "
        "designation (CAS-n / XW-n). Genuinely open hardware in a catalogue where most of the "
        "interesting objects are not.")),

    dict(pattern=r"^(TIANYAN|XINGSHIDAI|HONGHU|DONGPO|SCS-|GJZ)", series="Commercial smallsat",
         func="OTH", note=(
        COM_ + "A Chinese commercial smallsat — the Tianyan, Xingshidai, Honghu, Dongpo, SCS and "
        "GJZ names belong to private and provincially-backed operators flying remote sensing, IoT "
        "relay and technology demonstrations. Little is published about any individual spacecraft; "
        "they are catalogued and tracked, and that is most of what is known.")),

    dict(pattern=r"^XJS", series="XJS (new-technology test)", func="RPO", note=(
        MIL + "<i>Xinjishu Shiyan</i> (新技术试验, 'new technology test') — a second cover line "
        "alongside TJS, flown to SSO rather than GEO. Announced only as technology verification; "
        "no payload detail has been released for any member of the series.")),

    dict(pattern=r"^TIANPING", series="Tianping (calibration)", func="RPO", note=(
        MIL + "<i>Tianping</i> (天平, 'balance') — radar calibration targets. Spheres and simple "
        "bodies of precisely known radar cross-section, used to calibrate ground radars and refine "
        "atmospheric-drag models. Unglamorous and quietly important: the accuracy of a space "
        "surveillance network is set by what it has to calibrate against.")),

    dict(pattern=r"^(TIANYI|XIAOXIANG)", series="Tianyi / Xiaoxiang (Spacety)", func="RPO", note=(
        COM_ + "Commercial smallsat technology demonstrators from Spacety (Changsha Tianyi), "
        "flown as rideshare testbeds for third-party payloads. Spacety was <b>sanctioned by the US "
        "Treasury in January 2023</b> for supplying SAR imagery of Ukraine to the Wagner Group — "
        "the first time a Chinese commercial space company was sanctioned over a conflict.")),

    dict(pattern=r"^HEAD", series="HEAD Aerospace", func="COM", note=(
        COM_ + "HEAD Aerospace's constellation, carrying AIS ship-tracking and ADS-B aircraft- "
        "tracking receivers alongside IoT relay — maritime and air domain awareness sold as a "
        "commercial data product.")),

    dict(pattern=r"^STTW", series="STTW (first comms satellites)", func="COM", note=(
        CIV + "<i>Shiyan Tongxin Weixing</i> — China's first communications satellites, from the "
        "1980s. Historical interest: these are the spacecraft that made a domestic satellite "
        "broadcast network possible and opened the geostationary programme.")),

    dict(pattern=r"^NINGXIA", series="Ningxia-1", func="ISR", note=(
        COM_ + "Ningxia-1, a commercial remote-sensing cluster operated out of the Ningxia "
        "autonomous region. The series is poorly documented and has attracted analyst attention "
        "mainly because its stated civil purpose sits oddly with its launch profile.")),

    dict(pattern=r"^OBJECT [A-Z]", series="Unnamed catalogue object", func="OTH", note=(
        "<span class='flag flag-unk'>UNK</span>Catalogued by the US Space Force without a name "
        "being released or identified. Objects sit in this state for two quite different reasons: "
        "they are recent deployments from a megaconstellation batch that the catalogue has not yet "
        "matched to its programme designation, or they are payloads whose operator has never "
        "announced them. Orbit and launch association are the only evidence available; the COSPAR "
        "id's launch field is the fastest way to tie one back to its flight.")),
]

# ---------------------------------------------------------------------------
# SATS — individual remarks, keyed by catalogue name (upper-case, exact).
# These override the series note.  Kept for the satellites that are
# individually significant, individually reported, or individually odd.
# ---------------------------------------------------------------------------
def A(url, text):
    """One external link, in the form the page expects.

    Every remark that makes a claim should be followable, so these are
    frequent; written out by hand the target/rel pair was getting dropped,
    and a link that navigates the reader out of the catalogue and loses
    their place is worse than no link.
    """
    return "<a href='%s' target='_blank' rel='noopener'>%s</a>" % (url, text)


# ---------------------------------------------------------------------------
# Shared prose for satellites that launched together.  A group launched on one
# rocket into one orbit has one public record, and repeating it per tail number
# would be three or six copies of the same paragraph that then drift apart when
# one of them is corrected.  The per-satellite line goes in the entry; this
# holds what they genuinely share.

_SJ30 = ("Launched 19-Nov-2025 from Jiuquan on a Long March 2C, as a set of three built by "
         "CASC's Shanghai Academy of Spaceflight Technology. "
         + A('https://www.chinadaily.com.cn/a/202511/19/WS691d5186a310d6866eb2a49f.html',
             'Chinese state media') +
         " described the mission only as space-environment survey and technology demonstration, "
         "which is the standard formula and settles nothing. Integrity ISR noted that the three "
         "sit <b>nearly co-planar with a large number of Starlink satellites</b>; that is an "
         "observation about geometry, not evidence of intent, and no purpose has been established.")

_SY27 = ("One of <b>six Shiyan-27 satellites launched together on 18-Apr-2025</b> from Taiyuan on a "
         "Long March 6A — the vehicle's first flight using wall-mounted multi-satellite "
         "deployment, with the payloads arranged around a central structure rather than stacked. "
         "They fly at roughly 1,000 km and 99.7°, grouped closely together. Chinese statements "
         "describe only space-environment study and technology testing. Integrity ISR observed that "
         "the group's orbits sit about 1° in RAAN from <b>Shiyan-6 03</b>, close enough that the "
         "older satellite could image them — a plausible inspection-target arrangement, but an "
         "inference from geometry rather than anything announced. Whether the six are intended to "
         "fly in formation is <b>not established</b>.")

_SY32 = ("One of three Shiyan-32 satellites launched 08-Nov-2025 on a <b>Long March 11 from a sea "
         "platform</b> off Haiyang, into a low 432×450 km orbit at 53° — an inclination "
         "and altitude unlike the sun-synchronous orbits most of the Shiyan series uses "
         "(" + A('https://space.skyrocket.de/doc_sdat/sy-32.htm', "Gunter's Space Page") + "). "
         "Official description: experiments in space-based technologies.")

_TP = ("Part of China's <b>Tianping</b> (天平, ‘balance’) series, which is one of the "
       "few PLA-adjacent programmes whose purpose Chinese sources state plainly: <b>calibration of "
       "ground-based radar and radar cross-section measurement</b>, with secondary use for "
       "ground-based optical imaging tests, low-orbit space-environment monitoring and the "
       "correction of orbit-prediction models "
       "(" + A('https://news.cgtn.com/news/2024-10-22/China-launches-Tianping-3-satellite-1xTRMyygN5C/p.html',
               'CGTN on the Tianping-3 launch') + "). "
       "A calibration sphere of known radar signature is how a radar network is made accurate, so "
       "these are infrastructure for the <b>space surveillance system itself</b> rather than "
       "sensors pointed at the ground. NAZAR classifies them RPO on orbital behaviour; the stated "
       "mission is the better guide here.")

_PRCTS = ("One flight of China's <b>reusable experimental spacecraft</b> — the uncrewed spaceplane "
          "widely referred to as <i>Shenlong</i>, launched from Jiuquan on a Long March 2F and landed "
          "horizontally at a runway site. Beijing publishes no specifications, no imagery and no "
          "mission description beyond ‘technology verification’; everything known about the "
          "flights comes from tracking and from Western defence reporting "
          "(" + A('https://en.wikipedia.org/wiki/Chinese_reusable_experimental_spacecraft',
                  'overview of the programme') + "). "
          "The catalogue carries the flights under placeholder names because China has never "
          "released one.")


SATS = {
    # ---- TJS, one by one where open sources say something specific -------
    "TJS-1": MIL + "First of the cover-name series, October 2015, to GEO. Retrospectively read as "
             "the start of the Huoyan-1 missile early-warning line rather than a communications "
             "test. Grouped with <b>TJS-4 and TJS-9</b> as the suspected <b>Qianshao-3</b> signals-intelligence class — an open-source grouping, not a Chinese designation (<a href='https://en.wikipedia.org/wiki/Tongxin_Jishu_Shiyan' target='_blank' rel='noopener'>Tongxin Jishu Shiyan</a>, <a href='https://space.skyrocket.de/doc_sdat/tjs-1.htm' target='_blank' rel='noopener'>Gunter’s Space Page</a>). See TJS-9 for what its station-keeping shows.",
    "TJS-2": MIL + "January 2017. Widely assessed as the first <b>Qianshao-3</b> class SIGINT "
             "platform — a geostationary electronic-intelligence collector, the role the US fills "
             "with its Advanced Orion/Mentor spacecraft.",
    "TJS-3": MIL + "December 2018, and the most-watched of the series: TJS-3 released a "
             "<b>subsatellite</b>, and the pair have since been observed manoeuvring in GEO in ways "
             "consistent with inspection or decoy behaviour. McDowell and Gunter's both place it "
             "outside the Qianshao/Huoyan classes, in an unidentified third category.",
    "TJS-5": MIL + "January 2020 to GEO. Assessed as Qianshao-3 class SIGINT.",
    "TJS-6": MIL + "February 2021. Early-warning class on orbital grounds — the Huoyan-1 "
             "infrared line, whose job is detecting missile launches from geostationary stare.",
    "TJS-10": MIL + "Launched on a Long March 7A. Public attribution is unsettled; the LM-7A "
              "profile places it in GEO with the rest of the series.",
    "TJS-11": MIL + "February 2024. Gunter's Space Page groups it tentatively with TJS-20 and "
              "TJS-23 and notes it may in fact be a SIGINT mission — the grouping is by launch "
              "vehicle and orbit, and the page is explicit that satellites grouped this way may "
              "turn out to have different missions.",
    "TJS-14": MIL + "Launched 23-Jan-2025 and stationed at <b>18.4°E</b> — a slot over Africa, well "
              "west of China. McDowell's 2026 survey records it as possibly a <b>Huoyan</b> "
              "early-warning satellite; a westward slot suits watching launch areas that are not on "
              "China's own doorstep. <b>TJS-22 and TJS-26A were given the same official mission description</b> as this satellite, yet their orbits have nothing obvious in common with it — TJS-26A sits in an inclined geosynchronous orbit at about 7°. In this series the stated purpose does not track the hardware, which is the main reason the individual entries record behaviour rather than repeating the announcement.",
    "TJS-20": MIL + "23-Oct-2025, on a <b>Long March 5</b> from Wenchang. The heavy-lift "
              "vehicle is the tell: McDowell assesses the CZ-5-launched TJS satellites as likely "
              "SIGINT, possibly replacing the Qianshao-3 class with a larger-aperture successor. A "
              "bigger antenna is the whole point of paying for a bigger rocket.",
    "TJS-21": MIL + "21-Nov-2025, Long March 3B from Xichang. CASC gave the standard "
              "communications-test boilerplate, but the launch went to a <b>high inclination</b> "
              "and SpaceNews reported it as heading for a <b>Molniya-type</b> orbit rather than the "
              "geostationary belt the series normally occupies. A Molniya orbit buys long dwell "
              "over high latitudes — the regime used for northern early warning and for "
              "communications above the GEO horizon.",
    "TJS-23": MIL + "Long March 5 from Wenchang. Grouped with TJS-20 as a probable large SIGINT "
              "platform on launch-vehicle and orbit evidence.",
    "TJS-25": MIL + "11-Jun-2026, Long March 5. The fourth of the heavy-lift TJS flights, "
              "consistent with a continuing build-out of the larger SIGINT class.",

    # ---- Gaofen, where the series splits at number 8 ---------------------
    "GAOFEN-1": CIV + "First CHEOS satellite, April 2013. 2 m panchromatic / 8 m multispectral "
                "plus a 16 m wide-field camera giving a four-day revisit — the combination that set "
                "the civil pattern for the series. Fully documented in eoPortal; data distributed "
                "for agriculture, land use and disaster response.",
    "GAOFEN-2": CIV + "August 2014. <b>0.8 m panchromatic</b> — China's first civil sub-metre "
                "optical imager, and the point at which Chinese open imagery became competitive "
                "with the Western commercial providers.",
    "GAOFEN-3": DUAL + "August 2016. C-band synthetic-aperture radar with twelve imaging modes "
                "down to 1 m in spotlight — all-weather, day-and-night. Chinese researchers have "
                "published <b>SAR ground-moving-target indication</b> results from its dual-channel "
                "mode: detecting and measuring moving vehicles and ships from orbit, which is a "
                "civil traffic-monitoring technique and a targeting technique in the same breath.",
    "GAOFEN-4": DUAL + "December 2015, and the odd one out: a <b>geostationary</b> optical imager "
                "at 50 m resolution. Coarse by the series' standards, but a GEO stare never leaves "
                "its hemisphere, so it gives persistent minute-by-minute watch of a whole region "
                "rather than a twice-daily strip — the orbit choice is the capability.",
    "GAOFEN-5 01": CIV + "Hyperspectral observation with atmospheric trace-gas instruments; built "
                   "for pollution monitoring and mineral survey, with published WMO instrument "
                   "specifications.",
    "GAOFEN-6": CIV + "June 2018. Wide-field agricultural monitoring, paired in orbit with "
                "Gaofen-1 to tighten the revisit.",
    "GAOFEN-7 01": CIV + "November 2019. Stereo mapping to 1:10,000 scale with a laser altimeter for "
                "height control. <b>The last Gaofen with openly published technical detail</b>.",
    "GAOFEN-8": DUAL + "June 2015 — and the point the series goes dark. No resolution, no "
                "instrument description and no imagery have been released for Gaofen-8 or for any "
                "higher number. SpaceNews has noted the blackout above GF-7 explicitly; the silence "
                "is the evidence, not a published claim.",
    "GAOFEN-11 01": DUAL + "July 2018. Optical, and assessed as the sharpest in the Chinese "
                    "inventory — a Chinese geodesy journal has been cited as crediting it with "
                    "imagery on the order of <b>10 cm</b>. That is reconnaissance resolution, and "
                    "nothing about the satellite has been released officially.",
    "GAOFEN-13 01": DUAL + "October 2020, to <b>geostationary</b> orbit at about 15 m resolution. "
                    "WMO OSCAR lists it for high-resolution land observation and disaster "
                    "monitoring and tags its data access as <b>dual-use (military-civilian)</b> — "
                    "one of the few places the dual-use label is applied in an official database "
                    "rather than inferred. Its imagery is not openly distributed.",
    "GAOFEN-14 01": DUAL + "December 2020. Stereo mapping with dual line-array cameras, a "
                    "hyperspectral camera and a ranging laser, at roughly 0.6 m panchromatic, "
                    "described in a 2023 technical paper as built for high-precision positioning "
                    "and 1:10,000-scale mapping. Precision geodesy of foreign terrain is the input "
                    "a cruise missile's terrain-matching guidance runs on.",

    # ---- the RPO spacecraft that matter ----------------------------------
    "SHIJIAN-17 (SJ-17)": DUAL + "Shijian-17, 2016, to GEO. One of the first Chinese spacecraft observed making "
             "deliberate close approaches to other satellites in the geostationary belt, tracked by "
             "commercial SSA operators. Officially an electric-propulsion and space-debris "
             "observation technology test. One of the Chinese GEO spacecraft whose manoeuvring drew sustained US attention; <a href='https://spacenews.com/an-in-orbit-game-of-cat-and-mouse-close-approaches-prompt-calls-for-communications-and-norms/' target='_blank' rel='noopener'>SpaceNews on the close-approach pattern in the belt</a> and the <a href='https://aerospace.csis.org/space-threat-assessment-2025/' target='_blank' rel='noopener'>CSIS Space Threat Assessment</a> both set it in that context.",
    "SHIJIAN-20 (SJ-20)": DUAL + "Shijian-20 — the DFH-5 heavy GEO bus demonstrator, China's largest "
             "communications platform, flown to prove the bus that later commercial and government "
             "payloads would use.",
    "SHIJIAN-21 (SJ-21)": DUAL + "Shijian-21, January 2022, and the single most consequential RPO event in the "
             "catalogue: it <b>docked with the defunct BeiDou-2 G2</b> satellite and towed it from "
             "the geostationary belt into a graveyard orbit several hundred kilometres above, then "
             "returned. Presented as debris mitigation, and it genuinely is one — but a vehicle "
             "that can grapple and move another country's satellite without consent is a "
             "counterspace capability, and it is cited as such in every serious assessment since. "
             "It has a second act: from mid-2025 it was the <b>target</b> of Shijian-25's "
             "servicing rendezvous, docked for several months and separating on 29-Nov-2025, "
             "in what is assessed \u2014 not confirmed \u2014 to have been a GEO refuelling. Further reading on the 2022 tow: <a href='https://space4peace.org/chinas-shijian-21-towed-dead-satellite-to-a-high-graveyard-orbit/' target='_blank' rel='noopener'>a contemporaneous account of the BeiDou-2 G2 relocation</a>, and <a href='https://space.skyrocket.de/doc_sdat/sj-21.htm' target='_blank' rel='noopener'>Gunter’s Space Page on the spacecraft</a>. The Secure World Foundation’s <a href='https://swfound.org/counterspace/' target='_blank' rel='noopener'>annual counterspace assessment</a> is the standing reference for how this and comparable operations are read.",
    # Found by scripts/audit_compendium_notes.py --news, which is the point of
    # that script: the orbit was in our own data all along (MOL, 1,985-39,904 km)
    # and still read as an unremarkable Shijian.
    "SHIJIAN-31 (SJ-31)": DUAL + "Launched 16-Jun-2026 into an orbit ComSpOC described as one it "
             "had never seen before. It is a <b>Molniya-type ellipse with its apogee placed over "
             "the equator</b> rather than over the northern hemisphere, which is what the shape is "
             "normally for: at roughly 39,900 km the spacecraft is some 4,000 km above the "
             "geostationary belt and moving slowly, so it drifts along the belt looking down at it. "
             "Reporting puts the period near 12.5 hours and a full circuit of the belt at about "
             "23 days, which would make it a <b>survey of every geostationary satellite there is</b>, "
             "flown from a vantage no one has to station-keep for. Integrity ISR flagged the orbit "
             "from Space-Track elements within ten days of launch; SpaceNews and <a href='https://keeptrack.space/space-brief/space-brief-2026-07-23' target='_blank' rel='noopener'>KeepTrack</a> "
             "followed. CASC describes the satellite as space-environment research. The orbit is a "
             "matter of public record and is not in dispute; what the spacecraft carries, and "
             "whether it has closed on anything, is not known.",
    "SHIJIAN-29A (SJ-29A)": DUAL + "One of a pair launched to GEO on 30-Dec-2025 and settled near "
             "73\u00b0E. Their interest is less what they have done than who is watching: in March "
             "2026 two US Space Force <b>GSSAP</b> inspectors, USA 324 and USA 325, took turns "
             "station-keeping on the pair, one reportedly closing to about 63 km (<a href='https://spacenews.com/chinese-spacecraft-begin-rendezvous-and-proximity-operations-in-geostationary-orbit/' target='_blank' rel='noopener'>SpaceNews</a>). "
             "The geostationary belt now has surveillance spacecraft watching surveillance "
             "spacecraft, and this pair is one of the clearer examples.",
    "SHIJIAN-29B (SJ-29B)": DUAL + "The second of the 30-Dec-2025 GEO pair near 73\u00b0E, shadowed with "
             "its twin by US Space Force GSSAP inspectors in March 2026 (<a href='https://spacenews.com/chinese-spacecraft-begin-rendezvous-and-proximity-operations-in-geostationary-orbit/' target='_blank' rel='noopener'>SpaceNews</a>). See "
             "Shijian-29A.",
    "SHIJIAN-23 (SJ-23)": DUAL + "Shijian-23, launched with two smaller companions. Subsequent manoeuvres in "
             "GEO have been followed closely by commercial trackers.",
    "SHIJIAN-25 (SJ-25)": DUAL + "Shijian-25, launched January 2025 to demonstrate <b>on-orbit refuelling and "
             "life extension</b>. Through the first half of 2025 it was observed closing on "
             "Shijian-21 in GEO in a long, carefully staged approach \u2014 the first Chinese "
             "satellite-servicing rendezvous between two of its own spacecraft, and watched by "
             "Western trackers for exactly the dual-use reason that refuelling hardware and "
             "grappling hardware are the same hardware. Trackers assess that the two <b>docked</b> "
             "in late June or early July 2025 and stayed mated for months, and COMSPOC observed "
             "them <b>separating on 29-Nov-2025</b>, both manoeuvring under their own power "
             "afterwards (<a href='https://spacenews.com/chinas-shijian-spacecraft-separate-after-pioneering-geosynchronous-orbit-refueling-tests/' target='_blank' rel='noopener'>SpaceNews</a>). That last detail is the substance of the claim: a "
             "spacecraft that can still manoeuvre after months docked is consistent with having "
             "been refuelled. No Chinese statement confirms a transfer took place, and the "
             "inference rests on tracking data alone.",

    # Shiyan-33 is the reason this page needed a per-satellite note at all: the
    # series prose calls Shiyan "heterogeneous and poorly documented", which was
    # still on screen for the one Shiyan that is the most reported Chinese space
    # event of the year.
    "SHIYAN-33": MIL + "Launched 27-Mar-2026 from Jiuquan on a Long March 2C and described by "
             "Chinese state media as a space-environment experiment. In December 2026 <b>Reuters</b> "
             "reported, citing anonymous sources, that Shiyan-33 had released a <b>kinetic "
             "projectile at a missile launched from inside China</b> in late October \u2014 what "
             "would be the first publicly known test of a <b>space-based missile interceptor</b> (<a href='https://www.twz.com/space/this-chinese-satellite-just-fired-a-space-based-anti-missile-interceptor-report' target='_blank' rel='noopener'>The War Zone's account of the Reuters report</a>). "
             "Reuters could not establish whether it hit. Jonathan McDowell matched a missile "
             "launch from <b>Taiyuan</b> at roughly 05:00 UTC on 31-Oct-2026 to a Shiyan-33 "
             "overflight of the target area about fifteen minutes later; those overlapping ground "
             "tracks are the only public circumstantial evidence, and the link is unconfirmed. "
             "Adm. Samuel Paparo, commanding US forces in the Pacific, in <a href='https://www.twz.com/space/new-details-on-chinas-orbital-missile-interceptor-test-from-americas-top-pacific-general' target='_blank' rel='noopener'>later remarks</a> called it "
             "the first Chinese use of a weapon from space and said the shot had been masked as a "
             "surface-to-air launch. Earlier Chinese midcourse-defence tests are reported to have "
             "flown the target from Taiyuan and the interceptor from Korla; what is said to be new "
             "is that the interceptor came from orbit. Vantor (formerly Maxar) has published "
             "imagery of the spacecraft, which is assessed as highly manoeuvrable. "
             "<b>Treat the engagement as reported and uncorroborated</b>: Beijing has acknowledged "
             "nothing, no imagery of the intercept itself has been released, and no independent "
             "source has confirmed that anything was struck.",

    # ---- added by the December 2026 news pass -----------------------------
    # Every entry below was written from reporting published after the
    # catalogue facts, and every URL in it was fetched and checked.  NSSDCA
    # deep links and ISR University issue pages are deliberately absent: the
    # first answers HTTP 200 with a page titled 'Errors and Messages', and
    # the second 404s, so both are cited in prose instead.
    "SHIJIAN-24 (SJ-24)": DUAL + "Launched 18-Nov-2026 (22:51 UTC; 19-Nov Beijing time) from <b>Taiyuan</b> on a Long "
                 "March 2D into a sun-synchronous orbit of roughly 640–650 km at 97.8°. China named the "
                 "satellite and said it reached its preset orbit, and has disclosed <b>nothing else</b> — "
                 "no mission, no manufacturer, no imagery (<a href='https://interestingengineering.com/space/china-shijian-24-mystery-satellite-launch' "
                 "target='_blank' rel='noopener'>Interesting Engineering</a>). Commentators note that a "
                 "sun-synchronous orbit suits work needing consistent lighting, which is true of optical "
                 "imaging and of a great deal else; treat it as <b>undeclared</b> rather than as inferred "
                 "imaging.",
    "SHIJIAN-26 (SJ-26)": DUAL + "Launched 29-May-2025 from Jiuquan on a Long March 4B into a ~700 km sun-synchronous "
                 "orbit. Unusually for this series the <b>developers are named</b>: Harbin Institute of "
                 "Technology, CAST's Aerospace Dongfanghong, and the Chinese Academy of Sciences' "
                 "Changchun Institute of Optics, Fine Mechanics and Physics — an optics institute, which "
                 "is the most substantive public clue to the payload (<a href='https://www.chinadaily.com.cn/a/202505/29/WS6837ee66a310a04af22c23c7.html' "
                 "target='_blank' rel='noopener'>China Daily</a>). CASC describes it as remote sensing for "
                 "land survey and environmental protection; <a href='https://spacenews.com/china-launches-classified-shijan-26-satellite-with-long-march-4b-rocket/' "
                 "target='_blank' rel='noopener'>SpaceNews</a> calls it secretive. Both can be true, and "
                 "the catalogue records the stated purpose without endorsing it as the whole of it.",
    "SHIJIAN-28 (SJ-28)": DUAL + "Launched 30-Nov-2025 from <b>Wenchang</b> on a Long March 7A to geostationary orbit, "
                 "where it sits near 35,788 km at about 4.1° inclination. Neither CASC nor state media "
                 "gave any description of the payload at all, which is rare even for a classified Chinese "
                 "launch; <a href='https://space.skyrocket.de/doc_sdat/sj-28.htm' target='_blank' "
                 "rel='noopener'>Gunter's Space Page</a> guesses an experimental communications satellite "
                 "and says so as a guess. The launch is notable on its own terms: CASC used a <b>new "
                 "mobile launch platform</b> for the first time and cut the campaign from 35 days to 19 "
                 "(<a href='https://spacenews.com/china-launches-classified-shijian-28-spacecraft-reusable-zhuque-3-rocket-faces-delay/' "
                 "target='_blank' rel='noopener'>SpaceNews</a>). It followed within days of the "
                 "Shijian-21/25 separation, and <b>no link between them has been established</b>.",
    "SHIJIAN-19 (SJ-19)": CIV + "<b>China's first reusable satellite</b>, as distinct from the recoverable FSW capsules "
                 "that preceded it. Launched 27-Sep-2024 from Jiuquan on a Long March 2D and recovered at "
                 "the Dongfeng site in Inner Mongolia at 10:39 Beijing time on <b>11-Oct-2024</b> after "
                 "about two weeks in orbit (<a href='https://spacenews.com/shijian-19-reusable-satellite-lands-after-2-weeks-in-space/' "
                 "target='_blank' rel='noopener'>SpaceNews</a>). CNSA said it met its targets for "
                 "reusability, payload ratio and re-entry; the capsule was recovered for study and "
                 "possible refurbishment. Pre-flight descriptions put it at up to <b>15 flights</b> and "
                 "about 500 kg of recoverable payload (<a href='https://space.skyrocket.de/doc_sdat/sj-19.htm' "
                 "target='_blank' rel='noopener'>Gunter's Space Page</a>). It carried space-breeding "
                 "experiments, technology validation payloads and several international payloads. The "
                 "mission had slipped from a planned 2019.",
    "SHIJIAN-30A (SJ-30A)": DUAL + _SJ30,
    "SHIJIAN-30B (SJ-30B)": DUAL + _SJ30,
    "SHIJIAN-30C (SJ-30C)": DUAL + _SJ30,
    "TJS-9": MIL + "Launched 29-Dec-2021 from Xichang on a Long March 3B, on a CAST DFH-4-family bus. "
                 "Grouped with TJS-1 and TJS-4 as the suspected <b>Qianshao-3</b> signals-intelligence "
                 "class (<a href='https://en.wikipedia.org/wiki/Tongxin_Jishu_Shiyan' target='_blank' "
                 "rel='noopener'>Tongxin Jishu Shiyan</a>). The SIGINT label is an <b>open-source guess "
                 "that the catalogues themselves mark as a guess</b>, and nothing has confirmed it. What "
                 "can be measured is behaviour: KeepTrack found its element sets over 89 days held a "
                 "semi-major axis band <b>under 3 km wide</b>, which is deliberate, regular "
                 "station-keeping rather than drift (<a href='https://keeptrack.space/satellite-of-the-day/sotd-2026-11-21' "
                 "target='_blank' rel='noopener'>KeepTrack, 21-Nov-2026</a>) — a satellite being actively "
                 "flown, and held precisely where its operator wants it.",
    "TJS-13": MIL + "Launched 03-Dec-2024 and <b>the first TJS satellite not placed in geostationary "
                 "orbit</b>: a Molniya-type ellipse of roughly 1,688×38,676 km at 63.4°, per US Space "
                 "Force tracking (<a href='https://spacenews.com/china-expands-secretive-satellite-series-with-launch-of-tjs-15/' "
                 "target='_blank' rel='noopener'>SpaceNews</a>). COMSPOC reports that TJS-13 "
                 "<b>synchronised that orbit with Shiyan-10 01 and 02</b>, aligning inclination and "
                 "argument of perigee (<a href='https://comspoc.com/videos/tjs-13-sy-10-01-02' "
                 "target='_blank' rel='noopener'>COMSPOC analysis of TJS-13 and SY-10</a>), and Integrity "
                 "ISR notes SY-10 01 manoeuvred unusually in the week before TJS-13 launched. A 63.4° "
                 "Molniya orbit loiters over high northern latitudes, which fits <b>missile early "
                 "warning</b> — the leading open-source assessment — with Arctic communications as the "
                 "alternative. Neither is confirmed.",
    "TJS-16": MIL + "Launched 29-Mar-2025 to geostationary orbit. Grouped with TJS-17 and TJS-19 by a "
                 "behaviour all three share: Integrity ISR reports they have <b>not performed north–south "
                 "station-keeping</b>, so their inclinations are growing under solar and lunar "
                 "perturbation rather than being corrected. North–south control is the expensive half of "
                 "holding a GEO slot, and declining to spend it is a choice about mission life or about "
                 "what the satellite needs to do — it is not a malfunction. See <a href='https://www.integrityisr.com/' "
                 "target='_blank' rel='noopener'>Integrity ISR</a>; the underlying newsletter issues are "
                 "not durably linkable.",
    "TJS-17": MIL + "Launched 10-Apr-2025 to geostationary orbit. Like TJS-16 and TJS-19 it is reported by "
                 "Integrity ISR to be flying <b>without north–south station-keeping</b>, letting its "
                 "inclination grow rather than correcting it. Chinese statements describe the TJS series "
                 "only in communications-technology terms; the programme is widely read as military, and "
                 "Beijing announces airspace closures the day before each launch and says little "
                 "afterwards (<a href='https://en.wikipedia.org/wiki/Tongxin_Jishu_Shiyan' target='_blank' "
                 "rel='noopener'>Tongxin Jishu Shiyan</a>).",
    "TJS-19": MIL + "Launched 12-May-2025 to geostationary orbit. The best-documented TJS satellite in the "
                 "open record, because two independent analyses caught it moving. KeepTrack described it "
                 "on 07-Oct-2026 holding a near-circular GEO orbit of 35,761×35,814 km with its "
                 "inclination <b>drifting uncorrected</b> toward 3.10° (<a href='https://keeptrack.space/satellite-of-the-day/sotd-2026-10-07' "
                 "target='_blank' rel='noopener'>KeepTrack, 07-Oct-2026</a>). Days later an automated "
                 "KeepTrack conjunction notice recorded a <b>departure</b>: a 7.21 m/s manoeuvre detected "
                 "10-Oct-2026, leaving 141.3°E drifting <b>east at 2.54° per day</b> (<a href='https://keeptrack.space/ktoc-notice/kt-20261010-63924-dep-tjs-19-departure' "
                 "target='_blank' rel='noopener'>KTOC notice KT-20261010-63924-DEP</a>). Integrity ISR "
                 "independently reported the satellite lowered about 197 km, below the geostationary belt, "
                 "starting the same eastward drift. <b>Two caveats.</b> The KeepTrack notice is "
                 "machine-generated and marked awaiting confirmation. And the 07-Oct piece's own figures "
                 "do not reconcile — a stated 0.68°/year rate against a 0.16° change implies about three "
                 "months, not a year — so the <i>direction</i> of the inclination finding is sound and the "
                 "rate should not be quoted as precise.",
    "TJS-22": MIL + "Launched 09-Dec-2025 on a Long March 3B and parked in the geostationary belt near "
                 "<b>66.5°E</b>, over the Indian Ocean (<a href='https://www.orbitalfocus.uk/Diaries/Launches/GeoSS/geo-PRCloc.php' "
                 "target='_blank' rel='noopener'>Orbital Focus's register of Chinese GEO positions</a>). "
                 "Published inclination figures disagree between 1.1° and 1.5°, which for a satellite "
                 "under active station-keeping is the kind of spread different element-set ages produce. "
                 "Official description matches the rest of the series: communications technology "
                 "verification, with no detail.",
    "TJS-24": MIL + "Launched 26-May-2026 from <b>Wenchang</b> on a Long March 7A. CASC said it would verify "
                 "<b>multi-band, high-speed satellite communications</b> — more specific than most TJS "
                 "statements, though still not a mission. It was first tracked in a steep transfer orbit "
                 "(roughly 177 km perigee by 35,858 km apogee, e≈0.73) and subsequently circularised; "
                 "trackers now list it near 35,787 km at 0.1–0.2° inclination (<a href='https://keeptrack.space/satellite/69235' "
                 "target='_blank' rel='noopener'>KeepTrack live element sets</a>), i.e. <b>tightly "
                 "station-kept</b>, unlike TJS-16/17/19.",
    "TJS-26A": MIL + "Launched 23-Jun-2026 and reported on station in geosynchronous orbit at <b>107.5°E</b> "
                 "by 12-Jul-2026. What makes it worth a separate note is the inclination: Integrity ISR "
                 "records it placed in an <b>inclined orbit at about 7°</b>, which would be the highest of "
                 "any TJS satellite other than the Molniya-orbit ones. An inclined geosynchronous orbit "
                 "traces a daily figure-of-eight rather than hanging over one spot, giving coverage to "
                 "higher latitudes at the cost of a fixed look angle. Its official description matches "
                 "TJS-14 and TJS-22, but their orbits have nothing obvious in common — which is a reminder "
                 "that the stated purpose in this series does not track the hardware.",
    "YAOGAN-41": MIL + "Launched 15-Dec-2023 from Wenchang on a <b>Long March 5</b> — China's heavy lifter — "
                 "under an <b>18.5 m payload fairing</b>, against the 12.3 m used previously. That fairing "
                 "is the hard evidence: it was built for an unusually large spacecraft, estimated at "
                 "around 10 tonnes (<a href='https://spacenews.com/china-launches-large-classified-optical-satellite-towards-geostationary-orbit/' "
                 "target='_blank' rel='noopener'>SpaceNews</a>). Xinhua called it an optical "
                 "remote-sensing satellite for land survey and disaster reduction and released no images. "
                 "CSIS assesses that a geostationary optical satellite of this size could reach around "
                 "<b>2.5 m resolution</b> and watch the entire Indo-Pacific continuously — persistent "
                 "wide-area surveillance being something no low-orbit imager can do (<a href='https://www.csis.org/analysis/no-place-hide-look-chinas-geosynchronous-surveillance-capabilities' "
                 "target='_blank' rel='noopener'>CSIS, No Place to Hide</a>). Some analysts argue the "
                 "optical description is itself cover for a large SIGINT antenna. <b>Every capability "
                 "figure here is an outside estimate</b>; China has published no specifications.",
    "YAOGAN-47": MIL + "Launched 09-Dec-2025 from Jiuquan on a Long March 4B; about 1,500 kg. Chinese state "
                 "media give the standard civil remote-sensing description. It earns a note because of a "
                 "single contested claim: the <i>South China Morning Post</i>, citing <i>China Science "
                 "Daily</i>, reported a <b>two-metre optical aperture</b> — approaching the 2.4 m of "
                 "Hubble and of the US KH-11 — while stating plainly that it <b>could not verify that the "
                 "aperture is actually aboard Yaogan-47</b> (<a href='https://www.scmp.com/news/china/science/article/3340036/could-chinas-yaogan-47-satellite-have-lens-wide-hubble-telescope' "
                 "target='_blank' rel='noopener'>SCMP, framed as a question</a>). The headline is a "
                 "question and the catalogue keeps it as one: <b>an unverified secondary report of a "
                 "component</b>, recorded because the claim is circulating, not because it is established.",
    "YAOGAN-50 03": MIL + "Launched 23-Oct-2026 from Taiyuan on a modified Long March 6A (<a href='https://en.people.cn/n3/2026/1024/c90000-20511935.html' "
                 "target='_blank' rel='noopener'>People's Daily</a>). Xinhua gives land survey and "
                 "disaster relief; launch databases file the mission as military remote sensing of unknown "
                 "purpose, which KeepTrack notes is <b>their classification and not a Chinese "
                 "designation</b>. Its orbit is the interesting part: noticeably <b>eccentric at 920×981 "
                 "km</b> where 01 and 02 fly nearly circular 952×953 km orbits (<a href='https://keeptrack.space/deep-dive/yaogan-50' "
                 "target='_blank' rel='noopener'>KeepTrack's deep dive on the series</a>). Note the series "
                 "is <b>launched one at a time</b> — unlike the Yaogan-40 and -49 triplets, it is not a "
                 "formation.",
    "YAOGAN-50 04": MIL + "Launched 27-Nov-2026, the fourth of the series and, like the others, a <b>single "
                 "satellite rather than a triplet</b> (<a href='https://keeptrack.space/deep-dive/yaogan-50' "
                 "target='_blank' rel='noopener'>KeepTrack's deep dive on Yaogan-50</a>). The series "
                 "carries the standard civil remote-sensing description from Chinese state media and a "
                 "military classification in Western launch databases; the catalogue records both and "
                 "settles neither. Its sibling <b>Yaogan-50 02 broke up in orbit in September 2026</b> — "
                 "see that entry, and NAZAR's Debris Tracker.",
    "YAOGAN-50 05": MIL + "Launched <b>19-Dec-2026</b> Beijing time from Taiyuan — two days before this catalogue "
                 "was last built, and the most recent Chinese payload it carries (<a href='https://thedefensepost.com/2026/12/19/china-launches-fifth-yaogan-50-satellite-from-taiyuan/' "
                 "target='_blank' rel='noopener'>The Defense Post</a>). Fifth of the series, launched "
                 "singly like the rest. Nothing is yet known of its orbit or behaviour beyond the launch "
                 "itself; the entry exists so that the row is not left reading as though the series "
                 "stopped at 03.",
    "TIANHUI 7": DUAL + "Launched 30-Dec-2025 from Jiuquan on a Long March 4B — the 622nd Long March flight, and "
                 "the mission that <b>closed out China's record launch year</b> alongside Shijian-29. "
                 "Built by CAST, about 1,000 kg, in a sun-synchronous orbit near 515 km. Stated purpose is "
                 "geographic mapping, land-resource survey and scientific experiment (<a href='https://news.cgtn.com/news/2025-12-30/China-launches-new-mapping-satellite-1JwqSgvtG7u/p.html' "
                 "target='_blank' rel='noopener'>CGTN</a>). The Tianhui series is China's dedicated "
                 "<b>photogrammetric mapping</b> line, and precise mapping is inherently dual-use: the "
                 "same stereo geodesy that makes a civil terrain model makes targeting coordinates. No "
                 "instrument list has been published.",
    "SHIYAN-27 OBJECT A": DUAL + _SY27,
    "SHIYAN-27 OBJECT B": DUAL + _SY27,
    "SHIYAN-27 OBJECT C": DUAL + _SY27,
    "SHIYAN-27 OBJECT D": DUAL + _SY27,
    "SHIYAN-27 OBJECT E": DUAL + _SY27,
    "SHIYAN-27 OBJECT F": DUAL + _SY27,
    "SHIYAN-30 01": MIL + "First of a pair launched 29-Sep-2025 from <b>Xichang</b>. Chinese reporting describes "
                 "the Shiyan-30 satellites as testing Earth-observation technologies (<a href='https://news.cgtn.com/news/2026-03-13/China-successfully-launches-Shiyan-30-satellites-03-and-04-1LtDuMgjLk4/p.html' "
                 "target='_blank' rel='noopener'>CGTN on the 03/04 launch</a>). Tracking analysts note "
                 "that they occupy orbits <b>similar to the Yaogan-30 groups</b>, which are widely "
                 "assessed as signals intelligence, and have speculated about a follow-on SIGINT role. "
                 "That is an inference from orbital similarity and <b>not an official statement</b>.",
    "SHIYAN-30 02": MIL + "Second of a pair launched 29-Sep-2025 from <b>Xichang</b>. Chinese reporting describes "
                 "the Shiyan-30 satellites as testing Earth-observation technologies (<a href='https://news.cgtn.com/news/2026-03-13/China-successfully-launches-Shiyan-30-satellites-03-and-04-1LtDuMgjLk4/p.html' "
                 "target='_blank' rel='noopener'>CGTN on the 03/04 launch</a>). Tracking analysts note "
                 "that they occupy orbits <b>similar to the Yaogan-30 groups</b>, which are widely "
                 "assessed as signals intelligence, and have speculated about a follow-on SIGINT role. "
                 "That is an inference from orbital similarity and <b>not an official statement</b>.",
    "SHIYAN-30 03": MIL + "Launched 12-Mar-2026 from Xichang on a Long March 2D with 04, six months after the first "
                 "pair. Chinese reporting describes the Shiyan-30 satellites as testing Earth-observation "
                 "technologies (<a href='https://news.cgtn.com/news/2026-03-13/China-successfully-launches-Shiyan-30-satellites-03-and-04-1LtDuMgjLk4/p.html' "
                 "target='_blank' rel='noopener'>CGTN on the 03/04 launch</a>). Tracking analysts note "
                 "that they occupy orbits <b>similar to the Yaogan-30 groups</b>, which are widely "
                 "assessed as signals intelligence, and have speculated about a follow-on SIGINT role. "
                 "That is an inference from orbital similarity and <b>not an official statement</b>.",
    "SHIYAN-30 04": MIL + "Launched 12-Mar-2026 from Xichang on a Long March 2D with 03. Chinese reporting "
                 "describes the Shiyan-30 satellites as testing Earth-observation technologies (<a href='https://news.cgtn.com/news/2026-03-13/China-successfully-launches-Shiyan-30-satellites-03-and-04-1LtDuMgjLk4/p.html' "
                 "target='_blank' rel='noopener'>CGTN on the 03/04 launch</a>). Tracking analysts note "
                 "that they occupy orbits <b>similar to the Yaogan-30 groups</b>, which are widely "
                 "assessed as signals intelligence, and have speculated about a follow-on SIGINT role. "
                 "That is an inference from orbital similarity and <b>not an official statement</b>.",
    "SHIYAN-31": DUAL + "Launched 13-Oct-2025 on a Long March 2D. Its one concrete public detail is the payload: "
                 "a <b>GC-2 camera developed by XIOPM</b>, the Chinese Academy of Sciences' Xi'an "
                 "Institute of Optics and Precision Mechanics (<a href='https://space.skyrocket.de/doc_sdat/sy-31.htm' "
                 "target='_blank' rel='noopener'>Gunter's Space Page</a>) — which makes this an optical "
                 "mission rather than the unspecified ‘space environment’ the series label implies. "
                 "<b>Sources disagree on the launch site</b>, Xichang against Jiuquan; the catalogue's own "
                 "launch-site field is the better authority and the disagreement is noted rather than "
                 "resolved here.",
    "SHIYAN-32 01": DUAL + _SY32 + " <b>This satellite has not manoeuvred since reaching orbit and may have failed</b> — an open-source assessment from orbital behaviour, not an announcement. ",
    "SHIYAN-32 02": DUAL + _SY32 + " <b>LeoLabs recorded this satellite releasing a sub-satellite on 17-Dec-2025</b>, which is a specific, dated, independently observed event of the kind the series' own description would never have told you about. ",
    "SHIYAN-32 03": DUAL + _SY32,
    "SHIYAN-12 01 (SY-12 01)": MIL + "One of a pair launched together to <b>geostationary orbit</b> on 23-Dec-2021, officially "
                 "for space-environment detection and testing. Within weeks they were at the centre of the "
                 "most closely watched US–China encounter in GEO: the American inspection satellite <b>USA "
                 "270</b> closed on the pair, and the two Shiyan-12s <b>manoeuvred apart in opposite "
                 "directions</b>, with one moving to put the US satellite between itself and the Sun — a "
                 "sunlit viewing geometry, which is what an imaging satellite wants (<a href='https://spacenews.com/an-in-orbit-game-of-cat-and-mouse-close-approaches-prompt-calls-for-communications-and-norms/' "
                 "target='_blank' rel='noopener'>SpaceNews on the encounter</a>). Reported closest "
                 "approach figures vary from about 40 to 73 km and the <b>month is given as January or "
                 "February 2022</b> depending on the account. Afterwards the two separated and have since "
                 "patrolled a wide span of the belt. Nothing here is forbidden by space law, which is much "
                 "of why the episode is cited in the norms debate.",
    "SHIYAN-12 02 (SY-12 02)": MIL + "One of a pair launched together to <b>geostationary orbit</b> on 23-Dec-2021, officially "
                 "for space-environment detection and testing. Within weeks they were at the centre of the "
                 "most closely watched US–China encounter in GEO: the American inspection satellite <b>USA "
                 "270</b> closed on the pair, and the two Shiyan-12s <b>manoeuvred apart in opposite "
                 "directions</b>, with one moving to put the US satellite between itself and the Sun — a "
                 "sunlit viewing geometry, which is what an imaging satellite wants (<a href='https://spacenews.com/an-in-orbit-game-of-cat-and-mouse-close-approaches-prompt-calls-for-communications-and-norms/' "
                 "target='_blank' rel='noopener'>SpaceNews on the encounter</a>). Reported closest "
                 "approach figures vary from about 40 to 73 km and the <b>month is given as January or "
                 "February 2022</b> depending on the account. Afterwards the two separated and have since "
                 "patrolled a wide span of the belt. Nothing here is forbidden by space law, which is much "
                 "of why the episode is cited in the norms debate. This is the satellite reported to have "
                 "taken the sunlit vantage on USA 270.",
    "SHIYAN-10 01 (SY-10 01)": MIL + "Flies a <b>Molniya-type orbit</b>, unusual for the Shiyan series. COMSPOC reports that "
                 "<b>TJS-13, launched 03-Dec-2024, synchronised its own Molniya orbit with this pair</b>, "
                 "matching inclination and argument of perigee (<a href='https://comspoc.com/videos/tjs-13-sy-10-01-02' "
                 "target='_blank' rel='noopener'>COMSPOC on TJS-13 and SY-10 01/02</a>) — two spacecraft "
                 "from different cover-name programmes deliberately flown into the same loiter geometry "
                 "over the northern hemisphere. Integrity ISR additionally records SY-10 01 manoeuvring "
                 "unusually between 20–27-Nov-2024, in the week before TJS-13 launched. The purpose is not "
                 "established; missile early warning is the leading open-source reading.",
    "SHIYAN-10 02 (SY-10 02)": MIL + "Flies a <b>Molniya-type orbit</b>, unusual for the Shiyan series. COMSPOC reports that "
                 "<b>TJS-13, launched 03-Dec-2024, synchronised its own Molniya orbit with this pair</b>, "
                 "matching inclination and argument of perigee (<a href='https://comspoc.com/videos/tjs-13-sy-10-01-02' "
                 "target='_blank' rel='noopener'>COMSPOC on TJS-13 and SY-10 01/02</a>) — two spacecraft "
                 "from different cover-name programmes deliberately flown into the same loiter geometry "
                 "over the northern hemisphere. Integrity ISR additionally records SY-10 01 manoeuvring "
                 "unusually between 20–27-Nov-2024, in the week before TJS-13 launched. The purpose is not "
                 "established; missile early warning is the leading open-source reading.",
    "TIANPING 1A": DUAL + _TP,
    "TIANPING 1B": DUAL + _TP,
    "TIANPING 2A": DUAL + _TP,
    "TIANPING 2B": DUAL + _TP,
    "TIANPING 2C": DUAL + _TP,
    "TIANPING 3A-01": DUAL + _TP,
    "TIANPING 3B-01": DUAL + _TP,
    "TIANPING 3B-02": DUAL + _TP,
    "TIANPING-3A 02": DUAL + _TP,
    "PRC TEST SPACECRAFT": MIL + _PRCTS + " <b>First flight, 04-Sep-2020</b>, and the shortest: two days in orbit before landing. It also released a small object before returning, the first hint that these flights deploy and retrieve subsatellites. ",
    "PRC TEST SPACECRAFT 2": MIL + _PRCTS + " <b>Second flight, 04-Aug-2022.</b> Spent <b>276 days</b> in orbit, returning 08-May-2023, and manoeuvred repeatedly, releasing and re-approaching a companion object. ",
    "PRC TEST SPACECRAFT 3": MIL + _PRCTS + " <b>Third flight, 14-Dec-2023</b>, returning in September 2024 after about nine months. ",
    "PRC TEST SPACECRAFT 4": MIL + _PRCTS + " <b>Fourth flight, launched 07-Feb-2026 and, as of this catalogue build, still in orbit</b> — a US Defense Intelligence Agency report of 26-Oct-2026 assessed the mission as ongoing. It is the best-documented of the four, because the DIA published <b>a satellite photograph of the spaceplane in orbit with its payload bay doors open, docked to another spacecraft</b> (<a href='https://www.flightglobal.com/defence/2026/10/us-military-intelligence-agency-publishes-photo-of-chinese-spaceplane-in-orbit/' target='_blank' rel='noopener'>FlightGlobal on the DIA image</a>) — the first public image of the vehicle. LeoLabs tracked a new object near it in June 2026, and secondary accounts describe a re-rendezvous on 10-Sep-2026 and a recapture three days later; those last two should be treated as unconfirmed. ",

    # ---- historically important, kept even though gone -------------------
    "FENGYUN 1C": MIL + "<b>Destroyed on 11-Jan-2007</b> by a Chinese SC-19 direct-ascent "
                  "anti-satellite missile, at about 865 km — the single worst debris-generating "
                  "event in the history of spaceflight. More than 3,000 catalogued fragments, the "
                  "majority still in orbit two decades later and expected to remain for centuries. "
                  "The test is the origin point of modern counterspace policy debate and of the "
                  "international norm-setting effort against destructive ASAT testing; it is kept "
                  "in this catalogue although the satellite no longer exists, because the debris "
                  "field it created is still the defining feature of that altitude band. NAZAR's "
                  "Debris Tracker carries the fragments and a long-read on the test.",
    "SHENZHOU-5 (SZ-5)": CIV + "19-Oct-2003 — Yang Liwei's flight, which made China the third nation "
                  "to launch a human into orbit on its own.",
    "DFH 1": CIV + "China's first satellite, 24-Apr-1970, which broadcast the song it "
                        "was named after. Still in orbit; long silent.",
    "TIANGONG-1": CIV + "China's first space laboratory, 2011. Control was lost in 2016 and it made "
                  "an <b>uncontrolled re-entry</b> over the South Pacific in April 2018, an episode "
                  "that drew sustained international criticism over re-entry notification.",
    "TIANGONG-2": CIV + "Second space laboratory, 2016, and the counter-example to Tiangong-1: "
                  "deliberately de-orbited under control in July 2019.",
    "YAOGAN-50 02": MIL + "Broke up in orbit in September 2026. CelesTrak published no fragment "
                 "element sets for the event, and the debris appears in NAZAR's Debris Tracker only "
                 "through the Space-Track catalogue. The series is launched <b>one satellite at a time</b>, not as the triplets the Yaogan-40 and -49 groups use, and it now runs to 05 (19-Dec-2026). KeepTrack keeps a running analysis of the group’s orbits (<a href='https://keeptrack.space/deep-dive/yaogan-50' target='_blank' rel='noopener'>deep dive on Yaogan-50</a>).",
    "YUNHAI-1 02": DUAL + "<b>Struck by debris</b> in March 2021 — a fragment from a Russian Zenit-2 "
                   "upper stage launched in 1996 — in one of the very few confirmed, identified "
                   "satellite-debris collisions on record. The satellite survived and continued "
                   "operating.",
    "QSS (MOZI)": CIV + "Quantum Experiments at Space Scale (QUESS), 2016. Demonstrated satellite-to-"
              "ground quantum key distribution and entanglement distribution over 1,200 km — the "
              "first spacecraft to do so, and the basis of China's claim to a lead in quantum "
              "communications. Catalogued as QSS (Mozi, 墨子) after the ancient philosopher; it "
              "re-entered on 25-Jan-2026 after nine and a half years.",

    # ---- BeiDou specifics -------------------------------------------------
    "BEIDOU-2 G2": DUAL + "Failed after launch in 2009 and drifted uncontrolled through the "
                   "geostationary belt for over a decade — until <b>Shijian-21 docked with it in "
                   "January 2022</b> and towed it to a graveyard orbit. The clean-up target in the "
                   "most-studied RPO operation China has conducted. See the Shijian-21 entry for the tow itself, and <a href='https://space4peace.org/chinas-shijian-21-towed-dead-satellite-to-a-high-graveyard-orbit/' target='_blank' rel='noopener'>a contemporaneous account</a> of where it was moved to.",
}

# Flags for the status column, by what the catalogue can prove.
FLAG_CSS = {
    "MIL": "Military / PLA-tasked",
    "DUAL": "Dual-use",
    "CIV": "Civil",
    "COM": "Commercial",
}


# ---------------------------------------------------------------------------
# Further reading, per series.  The compendium is a repository, so a remark
# that makes a claim should be followed somewhere -- these are the links the
# page hangs off the series name.
#
# Keyed by the SERIES label above, exactly.  A key that does not match a
# series silently does nothing, which is the same trap SATS has; check it
# against the labels rather than against the regexes.
#
# EVERY URL HERE WAS CHECKED BY HAND.  eoPortal and Gunter's Space Page both
# use per-mission slugs that are easy to guess wrong -- gaofen-1 resolves and
# gaofen-01 does not -- and a reading list full of 404s is worse than none.
SERIES_REFS = {
    "Yaogan (Remote Sensing)": [
        ("Wikipedia: Yaogan", "https://en.wikipedia.org/wiki/Yaogan"),
        ("eoPortal mission file", "https://www.eoportal.org/satellite-missions/yaogan"),
        ("CSIS Space Threat Assessment", "https://aerospace.csis.org/space-threat-assessment-2025/"),
    ],
    "Gaofen (CHEOS)": [
        ("Wikipedia: Gaofen", "https://en.wikipedia.org/wiki/Gaofen"),
        ("eoPortal: Gaofen-1", "https://www.eoportal.org/satellite-missions/gaofen-1"),
        ("eoPortal: Gaofen-3 SAR", "https://www.eoportal.org/satellite-missions/gaofen-3"),
    ],
    "BeiDou (\u5317\u6597)": [
        ("Wikipedia: BeiDou", "https://en.wikipedia.org/wiki/BeiDou"),
        ("eoPortal mission file", "https://www.eoportal.org/satellite-missions/beidou"),
    ],
    "TJS (Tongxin Jishu Shiyan)": [
        ("Wikipedia: Tongxin Jishu Shiyan", "https://en.wikipedia.org/wiki/Tongxin_Jishu_Shiyan"),
        ("Gunter's Space Page: TJS-1", "https://space.skyrocket.de/doc_sdat/tjs-1.htm"),
        ("Secure World Foundation: counterspace", "https://swfound.org/counterspace/"),
    ],
    "Shijian (Practice)": [
        ("Wikipedia: Shijian", "https://en.wikipedia.org/wiki/Shijian"),
        ("Gunter's Space Page: SJ-21", "https://space.skyrocket.de/doc_sdat/sj-21.htm"),
        ("Secure World Foundation: counterspace", "https://swfound.org/counterspace/"),
    ],
    "Shiyan (Experiment)": [
        ("Wikipedia: Shiyan", "https://en.wikipedia.org/wiki/Shiyan_(satellite)"),
    ],
    "Fengyun (Wind & Cloud)": [
        ("Wikipedia: Fengyun", "https://en.wikipedia.org/wiki/Fengyun"),
        ("eoPortal: FY-3 polar", "https://www.eoportal.org/satellite-missions/fengyun-3"),
        ("eoPortal: FY-4 geostationary", "https://www.eoportal.org/satellite-missions/fengyun-4"),
    ],
    "Haiyang (Ocean)": [
        ("Wikipedia: Haiyang", "https://en.wikipedia.org/wiki/Haiyang"),
        ("eoPortal: HY-1C", "https://www.eoportal.org/satellite-missions/hy-1c"),
        ("eoPortal: HY-2A", "https://www.eoportal.org/satellite-missions/hy-2a"),
    ],
    "Ziyuan (Resources)": [
        ("Wikipedia: Ziyuan", "https://en.wikipedia.org/wiki/Ziyuan"),
        ("eoPortal: ZY-3", "https://www.eoportal.org/satellite-missions/zy-3"),
        ("eoPortal: ZY-1 02D", "https://www.eoportal.org/satellite-missions/zy-1-02d"),
    ],
    "Tianhui (Space Mapping)": [
        ("Wikipedia: Tianhui", "https://en.wikipedia.org/wiki/Tianhui"),
        ("eoPortal: Tianhui-1", "https://www.eoportal.org/satellite-missions/tianhui-1"),
    ],
    "Huanjing (Environment)": [
        ("Wikipedia: Huanjing", "https://en.wikipedia.org/wiki/Huanjing_(satellite)"),
        ("eoPortal mission file", "https://www.eoportal.org/satellite-missions/huanjing"),
    ],
    "Jilin-1 (Chang Guang)": [
        ("Wikipedia: Jilin-1", "https://en.wikipedia.org/wiki/Jilin-1"),
        ("eoPortal mission file", "https://www.eoportal.org/satellite-missions/jilin-1"),
    ],
    "SuperView / Gaojing": [
        ("eoPortal: SuperView-1", "https://www.eoportal.org/satellite-missions/superview-1"),
    ],
    "Tianlian (TDRS)": [
        ("Wikipedia: Tianlian", "https://en.wikipedia.org/wiki/Tianlian"),
    ],
    "Tiantong (mobile comms)": [
        ("Wikipedia: Tiantong", "https://en.wikipedia.org/wiki/Tiantong"),
    ],
    "ChinaSat / APSTAR GEO": [
        ("China Satellite Communications", "https://en.wikipedia.org/wiki/China_Satellite_Communications"),
        ("Wikipedia: APSTAR", "https://en.wikipedia.org/wiki/APSTAR"),
        ("Wikipedia: AsiaSat", "https://en.wikipedia.org/wiki/AsiaSat"),
    ],
    "Guowang (SatNet) GW": [
        ("Wikipedia: Guowang", "https://en.wikipedia.org/wiki/Guowang"),
        ("MERICS: orbital geopolitics",
         "https://merics.org/en/report/orbital-geopolitics-chinas-dual-use-space-internet"),
    ],
    "Guowang high-orbit (GW-2)": [
        ("Wikipedia: Guowang", "https://en.wikipedia.org/wiki/Guowang"),
    ],
    "Guowang technology test": [
        ("Wikipedia: Guowang", "https://en.wikipedia.org/wiki/Guowang"),
    ],
    "Qianfan (Thousand Sails) G60": [
        ("Wikipedia: Qianfan", "https://en.wikipedia.org/wiki/Qianfan"),
        ("Gunter's Space Page", "https://space.skyrocket.de/doc_sdat/qianfan.htm"),
        ("MERICS: orbital geopolitics",
         "https://merics.org/en/report/orbital-geopolitics-chinas-dual-use-space-internet"),
    ],
    "Shenzhou (crewed)": [
        ("Wikipedia: Shenzhou programme", "https://en.wikipedia.org/wiki/Shenzhou_program"),
    ],
    "Tiangong station": [
        ("Wikipedia: Tiangong", "https://en.wikipedia.org/wiki/Tiangong_space_station"),
        ("Wikipedia: Tianzhou freighter", "https://en.wikipedia.org/wiki/Tianzhou_(spacecraft)"),
    ],
    "Chang'e (lunar)": [
        ("Chinese Lunar Exploration Programme",
         "https://en.wikipedia.org/wiki/Chinese_Lunar_Exploration_Program"),
        ("Wikipedia: Queqiao-1 relay", "https://en.wikipedia.org/wiki/Queqiao-1"),
    ],
    "FSW (recoverable)": [
        ("Wikipedia: Fanhui Shi Weixing", "https://en.wikipedia.org/wiki/Fanhui_Shi_Weixing"),
    ],
    "Kuaizhou": [
        ("Wikipedia: Kuaizhou", "https://en.wikipedia.org/wiki/Kuaizhou"),
    ],
    "Geespace (Geely)": [
        ("Wikipedia: Geely", "https://en.wikipedia.org/wiki/Geely"),
    ],
    "Tianyi / Xiaoxiang (Spacety)": [
        ("Wikipedia: Spacety", "https://en.wikipedia.org/wiki/Spacety"),
    ],
    "STTW (first comms satellites)": [
        ("Wikipedia: Dongfanghong programme",
         "https://en.wikipedia.org/wiki/Dongfanghong_program"),
        ("Wikipedia: Dong Fang Hong 1", "https://en.wikipedia.org/wiki/Dong_Fang_Hong_1"),
    ],
    "Science mission": [
        ("DAMPE / Wukong", "https://en.wikipedia.org/wiki/Dark_Matter_Particle_Explorer"),
        ("QUESS / Mozi", "https://en.wikipedia.org/wiki/Quantum_Experiments_at_Space_Scale"),
        ("Einstein Probe", "https://en.wikipedia.org/wiki/Einstein_Probe"),
    ],
    "Reusable experimental spacecraft": [
        ("CSIS Space Threat Assessment", "https://aerospace.csis.org/space-threat-assessment-2025/"),
    ],
    "Unnamed catalogue object": [
        ("CelesTrak SATCAT search", "https://celestrak.org/satcat/search.php"),
        ("Why objects go unnamed (CAST)",
         "https://en.wikipedia.org/wiki/China_Academy_of_Space_Technology"),
    ],
}

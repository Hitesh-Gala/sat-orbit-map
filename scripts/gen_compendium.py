"""gen_compendium.py — build data/compendium.json for the PRC Orbital Catalog.

The page used to carry 207 hand-typed rows inline, which is why BeiDou showed
14 satellites against a real constellation of 60-odd and why whole programmes
were missing.  The facts now come from the catalogue and only the judgements
are hand-written:

  CelesTrak SATCAT (the static /pub/satcat.csv, which is not subject to the
  rate limiting that hits the dynamic endpoints) supplies every PRC payload
  ever catalogued - in orbit and decayed - plus every payload any other owner
  has launched from a Chinese site, which is what the "other-country launch"
  filter is built from.

  scripts/compendium_notes.py supplies the series attributions, the remarks
  and the per-series reading list.

  scripts/compendium_curated.json keeps the 207 original hand-written notes,
  matched back on by NORAD id so none of that work is lost; where one exists
  it wins over the generated series note.

Each row carries TWO kinds of remark, because they have different lifetimes.
`r` is the shared series prose, identical across every member of a series and
printed once per view; `x` is the flight record for that one tail number -
where it went up from, what it flew with, how long it lasted - which is
different for every satellite and so is always printed.  Keeping them apart
is what lets the page dedupe a 257-member series without losing the detail
that distinguishes its members.

Run:  python scripts/gen_compendium.py [path/to/satcat.csv]
Without an argument it downloads a fresh copy.
"""
import csv
import hashlib
import io
import json
import os
import re
import sys
import urllib.request
from collections import defaultdict
from datetime import date, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import compendium_notes as N   # noqa: E402

SATCAT_URL = "https://celestrak.org/pub/satcat.csv"
# Jiuquan, Taiyuan, Xichang, Wenchang, the Yellow Sea and South China Sea
# sea-launch areas.  A payload on this list whose OWNER is not PRC is a
# satellite China launched for somebody else.
CN_SITES = {"JSC", "TAISC", "XICLF", "WSC", "YSLA", "SEAL", "SCSLA"}
SITE_NAME = {
    "JSC": "Jiuquan", "TAISC": "Taiyuan", "XICLF": "Xichang", "WSC": "Wenchang",
    "YSLA": "Yellow Sea", "SEAL": "Sea Launch", "SCSLA": "South China Sea",
}
# What each pad is for, in one clause.  A launch site is not trivia: the
# inclination a satellite can reach is set by the latitude it left from, so
# the site explains the orbit.
SITE_NOTE = {
    "Jiuquan": "Gobi desert, 40.96°N — crewed flights and most LEO/SSO work",
    "Taiyuan": "Shanxi, 38.85°N — the sun-synchronous and polar pad",
    "Xichang": "Sichuan, 28.25°N — the low-latitude GEO and BeiDou pad",
    "Wenchang": "Hainan, 19.61°N — coastal, lowest latitude, heavy-lift",
    "Yellow Sea": "sea platform — mobile launch, flexible inclination",
    "Sea Launch": "mobile sea platform",
    "South China Sea": "sea platform off Hainan — low-latitude mobile launch",
}
OWNER_NAME = {
    "PAKI": "Pakistan", "ALG": "Algeria", "EGYP": "Egypt", "VENZ": "Venezuela",
    "TURK": "Turkey", "SAUD": "Saudi Arabia", "GER": "Germany", "SWED": "Sweden",
    "ECU": "Ecuador", "ARGN": "Argentina", "UAE": "UAE", "BRAZ": "Brazil",
    "NIG": "Nigeria", "BOL": "Bolivia", "LAOS": "Laos", "BELA": "Belarus",
    "ETH": "Ethiopia", "SUDN": "Sudan", "THAI": "Thailand", "ITSO": "Intelsat",
    "EUTE": "Eutelsat", "ABS": "ABS", "AC": "Asia-Pacific", "CHBZ": "China/Brazil",
    "USBZ": "US/Brazil", "IM": "Inmarsat", "ISRA": "Israel", "AUS": "Australia",
    "ITA": "Italy", "FR": "France", "NETH": "Netherlands", "SPN": "Spain",
    "UK": "United Kingdom", "US": "United States", "TBD": "Unassigned",
    "DEN": "Denmark", "LUXE": "Luxembourg", "CZCH": "Czechia", "POL": "Poland",
    "RWA": "Rwanda", "SING": "Singapore", "MALA": "Malaysia", "SKOR": "South Korea",
}
# CelesTrak's RCS bands, in plain words.  It is a radar measurement, not a
# ruler: a size class is evidence about how big the thing is, not its length.
RCS_NOTE = {
    "SMALL": "radar cross-section small (under 0.1 m²)",
    "MEDIUM": "radar cross-section medium (0.1–1 m²)",
    "LARGE": "radar cross-section large (over 1 m²)",
}

# Historically important objects kept whatever their fate.  Fengyun-1C is the
# reason this list exists: the satellite was destroyed in 2007 but its debris
# is still the defining feature of its altitude band.
ALWAYS_KEEP = {25730, 4382, 41731, 37820, 41765}   # FY-1C, DFH-1, Micius, Tiangong-1/-2


def fetch_satcat(path=None):
    if path:
        return io.open(path, encoding="utf-8", newline="").read()
    print("downloading", SATCAT_URL)
    req = urllib.request.Request(SATCAT_URL, headers={"User-Agent": "nazar-compendium/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8")


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def orbit_class(ap, pe, inc, period):
    """The catalogue gives apogee, perigee and inclination; the orbit regime
    the table groups by has to be derived from them."""
    if ap is None or pe is None:
        return "LEO"
    if ap > 30000 and pe > 30000:
        return "IGSO" if (inc or 0) > 5 else "GEO"
    if ap - pe > 5000:                       # a big spread is the tell
        # A Molniya is not merely elliptical.  It sits at the critical
        # inclination near 63.4 degrees, where the pull of Earth's bulge on
        # the near and far halves of the orbit cancels and the apogee stops
        # drifting - so the satellite hangs over the SAME hemisphere every
        # revolution.  That is the whole point of the orbit, and it is why
        # lumping it in with transfer ellipses lost the five Chinese
        # satellites that actually fly one.
        if 60 <= (inc or 0) <= 67 and ap > 25000 and pe < 15000:
            return "MOL"
        return "HEO" if ap > 30000 else "GTO"
    if pe > 15000:
        return "MEO"
    if 95 < (inc or 0) < 105 and ap < 2000:  # retrograde and near-circular
        return "SSO"
    return "LEO"


# A satellite that burned up and a satellite still circling as scrap are not
# the same fate, and the old two-way split called both "Retired/Decayed".
# Fengyun-1C is the case that proves it: shattered by an interceptor in 2007,
# it carries OPS_STATUS_CODE "-" and NO decay date, because the tracked parent
# object is still up there.  CelesTrak's codes separate these cleanly, so the
# catalogue is read rather than flattened.
STATUS_CODE = {
    "+": "OP",    # operational
    "P": "PAR",   # partly operational
    "B": "OP",    # backup / standby
    "S": "OP",    # spare
    "-": "DER",   # non-operational, but still in orbit: derelict
    "D": "DEC",   # re-entered
    "X": "ESC",   # no longer in Earth orbit (Chang'e-2 and the like)
}
# Destruction is CURATED, never inferred.  The tempting heuristic - a lot of
# debris under the same launch designator - is wrong: the 705 fragments on
# COSPAR 2024-140 came from the upper stage, and reading them as destruction
# would have condemned all 18 perfectly healthy Qianfan satellites that share
# that designator.
DESTROYED = {25730: "2007-01-11"}      # Fengyun-1C, Chinese ASAT intercept

# Objects the catalogue has no status code for, but whose end is not in doubt
# in any public account.  Kept deliberately short: an undated silence is UNK,
# and only a satellite whose failure is a matter of record belongs here.
KNOWN_DERELICT = {
    4382: "transmitter fell silent after 28 days when the batteries ran down",
}


def status_of(row):
    """OPS_STATUS_CODE is sparse, so the decay date does the rest of the work.

    A BLANK code is the catalogue saying nothing, which is not the same as
    saying the satellite works.  It used to fall through to "OP" - the
    parameter guarding that could never be true here, because an object with
    a decay date has already returned above - so 28 on-orbit payloads were
    asserted operational on no evidence, Dong Fang Hong 1 among them, dead
    since 1970.  Blank is UNK, and the page says the catalogue is silent."""
    norad = int(row["NORAD_CAT_ID"])
    if norad in DESTROYED:
        return "DES"
    if row["DECAY_DATE"]:
        return "DEC"
    code = (row["OPS_STATUS_CODE"] or "").strip()
    if code in STATUS_CODE:
        return STATUS_CODE[code]
    if norad in KNOWN_DERELICT:
        return "DER"
    return "UNK"


SERIES_RE = [(re.compile(s["pattern"], re.I), s) for s in N.SERIES]


def namekey(s):
    return re.sub(r"[^A-Z0-9]", "", (s or "").upper())


def classify(name):
    for rx, spec in SERIES_RE:
        if rx.search(name):
            return spec
    return None


def fallback_series(name):
    """Strip the trailing designator so unlisted satellites still group."""
    base = re.split(r"[\s-]*\(", name)[0]
    base = re.sub(r"[\s_-]*\d[\dA-Z/.-]*$", "", base).strip(" -_")
    return base.title() if base else name.title()


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


MON3 = ("Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def d_fmt(iso):
    """DD-MMM-YYYY, the convention the page prints dates in.  Only ever for
    prose that ships as written - the ISO value stays in the data, because
    that is what the table sorts on."""
    try:
        y, m, d = (iso or "").split("-")
        return "{}-{}-{}".format(d, MON3[int(m) - 1], y)
    except (ValueError, IndexError):
        return iso or ""


def span_words(d1, d2):
    """'4 years 3 months' - the phrase a reader wants for a lifetime, rather
    than a day count they have to divide in their head."""
    try:
        a = datetime.strptime(d1, "%Y-%m-%d").date()
        b = datetime.strptime(d2, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None
    days = (b - a).days
    if days < 0:
        return None
    if days < 31:
        return "{} day{}".format(days, "" if days == 1 else "s")
    months = (b.year - a.year) * 12 + b.month - a.month - (1 if b.day < a.day else 0)
    if months < 12:
        return "{} month{}".format(months, "" if months == 1 else "s")
    y, m = divmod(months, 12)
    out = "{} year{}".format(y, "" if y == 1 else "s")
    if m:
        out += " {} month{}".format(m, "" if m == 1 else "s")
    return out


def flight_record(r, orbit, group, series_rank, series_total, status):
    """The per-tail-number facts: where this ONE satellite went up from, what
    it rode with, where it sits in its own series, and how long it lasted.
    Everything here is read off the catalogue row, so it exists for all of
    them, not only for the famous ones."""
    norad = r["NORAD_CAT_ID"]
    cospar = r["OBJECT_ID"] or ""
    bits = []

    site = SITE_NAME.get(r["LAUNCH_SITE"], r["LAUNCH_SITE"] or "")
    if site:
        hint = SITE_NOTE.get(site)
        bits.append("Lifted from <b>{}</b>".format(esc(site))
                    + (" <span class='fx-dim'>({})</span>".format(esc(hint)) if hint else ""))

    # Which flight, and who else was on it.  A 9-up Guowang stack and a solo
    # GEO launch are different kinds of event, and the group size says which.
    if cospar and group:
        others = len(group) - 1
        if others > 0:
            sample = ", ".join(esc(x) for x in group[:4] if x != r["OBJECT_NAME"])
            bits.append("one of <b>{}</b> payloads on launch <span class='fx-id'>{}</span>"
                        .format(len(group), esc(cospar[:8]))
                        + (" (with {}{})".format(sample, "…" if others > 3 else "")
                           if sample else ""))
        else:
            bits.append("sole payload on launch <span class='fx-id'>{}</span>".format(esc(cospar[:8])))

    if series_total and series_total > 1 and series_rank:
        bits.append("the <b>{}</b> of {} in its series by launch date"
                    .format(ordinal(series_rank), series_total))

    period = num(r["PERIOD"])
    if period:
        if period >= 120:
            bits.append("circles once every <b>{:.1f} h</b>".format(period / 60.0))
        else:
            bits.append("circles once every <b>{:.0f} min</b>".format(period))

    if orbit == "MOL":
        bits.append("flies a <a href='https://en.wikipedia.org/wiki/Molniya_orbit' "
                    "target='_blank' rel='noopener'>Molniya orbit</a> — parked at the "
                    "critical inclination so its apogee hangs over the same hemisphere")
    elif orbit == "SSO":
        bits.append("<a href='https://en.wikipedia.org/wiki/Sun-synchronous_orbit' "
                    "target='_blank' rel='noopener'>sun-synchronous</a>, so it crosses each "
                    "latitude at a fixed local solar time")

    rcs = RCS_NOTE.get((r["RCS"] or "").strip().upper())
    if rcs:
        bits.append(rcs)

    if status == "DES":
        when = DESTROYED.get(int(r["NORAD_CAT_ID"]), "")
        life = span_words(r["LAUNCH_DATE"], when) if when else None
        bits.append("<b class='fx-dead'>Destroyed on orbit{}</b>{}".format(
            " " + esc(d_fmt(when)) if when else "",
            " after {} of service — the wreck is still up there, which is why it "
            "has no re-entry date".format(life) if life else ""))
    elif r["DECAY_DATE"]:
        life = span_words(r["LAUNCH_DATE"], r["DECAY_DATE"])
        bits.append("<b class='fx-dead'>Came down {}</b>{}"
                    .format(esc(d_fmt(r["DECAY_DATE"])),
                            " after {} in orbit".format(life) if life else ""))
    elif status == "DER":
        life = span_words(r["LAUNCH_DATE"], date.today().isoformat())
        why = KNOWN_DERELICT.get(int(r["NORAD_CAT_ID"]))
        bits.append("<b class='fx-dead'>Derelict</b> — no longer working but still in "
                    "orbit{}{}".format(", {} after launch".format(life) if life else "",
                                       "; " + esc(why) if why else ""))
    elif status == "ESC":
        bits.append("<b class='fx-dead'>No longer in Earth orbit</b>")

    links = ("<a href='https://celestrak.org/satcat/table-satcat.php?CATNR={0}' target='_blank' "
             "rel='noopener'>catalogue record</a> · "
             "<a href='https://www.n2yo.com/satellite/?s={0}' target='_blank' "
             "rel='noopener'>live track</a>").format(esc(norad))

    # Joined with middots, not full stops: these are a list of facts, and
    # ". ".join gave a lower-case word after every sentence end.
    return ("<div class='fx'><span class='fx-k'>This tail number</span> "
            + " · ".join(bits) + " · " + links + "</div>")


def ordinal(n):
    if 10 <= n % 100 <= 20:
        suf = "th"
    else:
        suf = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return "{}{}".format(n, suf)


def reading_list(series):
    """Curated further reading for the series, as links the reader can
    follow.  Only URLs that were checked by hand are in the table."""
    refs = getattr(N, "SERIES_REFS", {}).get(series)
    if not refs:
        return ""
    out = " · ".join("<a href='{}' target='_blank' rel='noopener'>{}</a>"
                          .format(u, esc(t)) for t, u in refs)
    return "<span class='rd'><span class='rd-k'>Further reading</span> " + out + "</span>"


def main():
    raw = fetch_satcat(sys.argv[1] if len(sys.argv) > 1 else None)
    rows = list(csv.DictReader(io.StringIO(raw)))

    # The 207 hand-typed rows carried NORAD ids that pointed at the wrong
    # object 153 times out of 207 - Russian satellites, spent rocket bodies,
    # other people's debris - so none of their orbital data or identifiers is
    # carried over.  Only the prose is, matched on a normalised name.
    curated = {}
    cur_path = os.path.join(HERE, "compendium_curated.json")
    if os.path.exists(cur_path):
        for rec in json.load(io.open(cur_path, encoding="utf-8")):
            if rec.get("notes"):
                curated[namekey(rec.get("name", ""))] = rec

    keep = []
    for r in rows:
        if r["OBJECT_TYPE"] != "PAY":
            continue
        owner, site = r["OWNER"], r["LAUNCH_SITE"]
        norad = int(r["NORAD_CAT_ID"])
        foreign = owner != "PRC" and site in CN_SITES
        if owner != "PRC" and not foreign and norad not in ALWAYS_KEEP:
            continue
        keep.append((r, foreign, norad))

    # Who flew with whom.  Everything sharing a COSPAR launch id went up on
    # the same rocket, which is the only co-manifest evidence the catalogue
    # carries.
    launches = defaultdict(list)
    for r, _f, _n in keep:
        lid = (r["OBJECT_ID"] or "")[:8]
        if lid:
            launches[lid].append(r["OBJECT_NAME"])

    # Where each satellite falls in its own series, chronologically.  The
    # page orders constellations by their debut and members by launch date,
    # so both numbers are settled here rather than re-derived in the browser.
    prelim = []
    for r, foreign, norad in keep:
        spec = classify(r["OBJECT_NAME"] or "")
        cur = curated.get(namekey(r["OBJECT_NAME"] or ""))
        series = ((spec or {}).get("series") or (cur or {}).get("series")
                  or fallback_series(r["OBJECT_NAME"] or ""))
        prelim.append((r, foreign, norad, spec, cur, series))

    by_series = defaultdict(list)
    for item in prelim:
        by_series[item[5]].append(item)
    rank, total, debut = {}, {}, {}
    for series, members in by_series.items():
        members.sort(key=lambda it: (it[0]["LAUNCH_DATE"] or "9999", it[2]))
        total[series] = len(members)
        debut[series] = members[0][0]["LAUNCH_DATE"] or ""
        for i, it in enumerate(members, 1):
            rank[it[2]] = i

    out, counts = [], {}
    for r, foreign, norad, spec, cur, series in prelim:
        name = (r["OBJECT_NAME"] or "").strip()
        ap, pe = num(r["APOGEE"]), num(r["PERIGEE"])
        inc, period = num(r["INCLINATION"]), num(r["PERIOD"])
        orbit = orbit_class(ap, pe, inc, period)

        # Altitude: mean of apogee and perigee when they are close, the range
        # itself when they are not - an elliptical orbit has no one altitude.
        if ap is None or pe is None:
            alt = "—"
        elif ap - pe > 150:
            alt = "{:,.0f}–{:,.0f}".format(pe, ap)
        else:
            alt = "{:,.0f}".format((ap + pe) / 2)

        rec = {
            "n": name,
            "s": series,
            "f": (spec or {}).get("func") or (cur or {}).get("func") or "OTH",
            "o": orbit,
            "a": alt,
            "i": "{:.1f}°".format(inc) if inc is not None else "—",
            "l": r["LAUNCH_DATE"] or "",
            "e": r["DECAY_DATE"] or "",
            "d": str(norad),
            "c": r["OBJECT_ID"] or "",
            "t": status_of(r),
            "r": (N.SATS.get(name.upper())
                  or (cur or {}).get("notes")
                  or (spec or {}).get("note")
                  or ""),
            "sf": debut.get(series, ""),      # series debut, for constellation order
            "sq": rank.get(norad, 0),         # place within the series
            "st": total.get(series, 1),
        }
        if foreign:
            rec["fo"] = OWNER_NAME.get(r["OWNER"], r["OWNER"])
            rec["fc"] = r["OWNER"]
            rec["ls"] = SITE_NAME.get(r["LAUNCH_SITE"], r["LAUNCH_SITE"])
            if not rec["r"]:
                rec["r"] = ("<span class='flag flag-for'>FOREIGN</span>Launched by China for "
                            + rec["fo"] + " from " + rec["ls"] + ".")
        elif not rec["r"]:
            rec["r"] = ("No public technical detail has been released for this satellite, and no "
                        "series attribution is established in the open sources. Orbit, launch date "
                        "and the COSPAR launch id are the available evidence — which is itself "
                        "worth noting: an unexplained payload in a well-understood orbit is a "
                        "data point, not a gap.")
        if norad in ALWAYS_KEEP:
            rec["keep"] = 1
        # A series note is identical across every member, and Qianfan alone has
        # 257 of them.  The key lets the page print the note once and refer
        # back to it afterwards instead of repeating a paragraph 257 times.
        rec["rk"] = hashlib.sha1(rec["r"].encode("utf-8")).hexdigest()[:8]
        rec["r"] += reading_list(series)
        # The flight record is different for every tail number, so it is kept
        # out of `r` - otherwise every note would be unique and the dedupe
        # that makes a 257-member series readable would never fire.
        rec["x"] = flight_record(r, orbit, launches.get((r["OBJECT_ID"] or "")[:8], []),
                                 rec["sq"], rec["st"], rec["t"])
        counts[rec["f"]] = counts.get(rec["f"], 0) + 1
        out.append(rec)

    out.sort(key=lambda r: (r["l"] or "0000"), reverse=True)

    this_year = str(date.today().year)
    year_rows = [r for r in out if (r["l"] or "").startswith(this_year)]
    doc = {
        "built": date.today().isoformat(),
        "source": "CelesTrak SATCAT (/pub/satcat.csv), payloads only",
        "year": this_year,
        "counts": {
            "total": len(out),
            "inOrbit": sum(1 for r in out if not r["e"]),
            "decayed": sum(1 for r in out if r["e"]),
            "foreign": sum(1 for r in out if r.get("fo")),
            "curatedNotes": sum(1 for r in out if namekey(r["n"]) in curated),
            # A launch is a rocket, a satellite is a payload: nine Guowang on
            # one stack is one launch and nine satellites, and reporting only
            # the second overstates how busy the pads were.
            "satsThisYear": len(year_rows),
            "launchesThisYear": len({(r["c"] or "")[:8] for r in year_rows if r["c"]}),
            "seriesCount": len(by_series),
            "byStatus": {k: sum(1 for r in out if r["t"] == k)
                         for k in ("OP", "PAR", "DER", "DEC", "DES", "ESC", "UNK")},
            "byFunc": counts,
            "byOrbit": {k: sum(1 for r in out if r["o"] == k)
                        for k in ("SSO", "LEO", "MEO", "GEO", "IGSO", "MOL", "HEO", "GTO")},
        },
        "sats": out,
    }
    dest = os.path.join(ROOT, "data", "compendium.json")
    with io.open(dest, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
    print("wrote {} ({:,} satellites, {:,} bytes)".format(
        dest, len(out), os.path.getsize(dest)))
    for k, v in sorted(doc["counts"].items(), key=lambda kv: str(kv[0])):
        print("   ", k, v)


def notes_only():
    """Rewrite the prose of an existing data/compendium.json, in place.

    The remarks change far more often than the catalogue does -- a news pass
    rewrites paragraphs for weeks after the orbital facts have settled -- and
    the full build needs CelesTrak, which 403s repeat callers from one IP for
    hours at a time.  Refetching 3.9 MB of SATCAT to change a sentence is both
    the slow path and the one that fails when it is least convenient.

    This is sound only because the note is a pure function of the satellite's
    NAME: classify(), the curated file and compendium_notes.SATS are all keyed
    on it, and `r` is assembled from those three and nothing else.  Every
    other field is left exactly as the last full build wrote it, so this can
    never invent orbital data.  It re-derives `r` and `rk` through the same
    expressions main() uses, not a second copy of the rules.

    Run a full build when the catalogue itself needs to move.
    """
    dest = os.path.join(ROOT, "data", "compendium.json")
    doc = json.load(io.open(dest, encoding="utf-8"))

    curated = {}
    cur_path = os.path.join(HERE, "compendium_curated.json")
    if os.path.exists(cur_path):
        for rec in json.load(io.open(cur_path, encoding="utf-8")):
            if rec.get("notes"):
                curated[namekey(rec.get("name", ""))] = rec

    changed = 0
    for rec in doc["sats"]:
        name = rec.get("n") or ""
        spec = classify(name)
        cur = curated.get(namekey(name))
        series = ((spec or {}).get("series") or (cur or {}).get("series")
                  or fallback_series(name))
        r = (N.SATS.get(name.upper())
             or (cur or {}).get("notes")
             or (spec or {}).get("note")
             or "")
        if not r:
            if rec.get("fo"):
                r = ("<span class='flag flag-for'>FOREIGN</span>Launched by China for "
                     + rec["fo"] + " from " + rec.get("ls", "") + ".")
            else:
                r = ("No public technical detail has been released for this satellite, and no "
                     "series attribution is established in the open sources. Orbit, launch date "
                     "and the COSPAR launch id are the available evidence \u2014 which is itself "
                     "worth noting: an unexplained payload in a well-understood orbit is a "
                     "data point, not a gap.")
        rk = hashlib.sha1(r.encode("utf-8")).hexdigest()[:8]
        r += reading_list(series)
        if r != rec.get("r") or rk != rec.get("rk"):
            changed += 1
        rec["r"], rec["rk"] = r, rk

    doc["built"] = date.today().isoformat()
    tmp = dest + ".tmp"
    with io.open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, dest)
    print("rewrote notes in {} ({:,} satellites, {:,} changed, {:,} bytes)".format(
        dest, len(doc["sats"]), changed, os.path.getsize(dest)))


if __name__ == "__main__":
    if "--notes-only" in sys.argv[1:]:
        notes_only()
    else:
        main()

/* ──────────────────────────────────────────────────────────────────────────
   NAZAR · Sandbox
   -------------------------------------------------------------------------
   A globe you put things on, rather than one that arrives full.

   Three parts:

   1. SEARCH — one index built from every element set the site holds:
      CelesTrak's live "active" group (via tle-loader's cache + bundled
      fallback) merged with Space-Track's two daily bundles.  Those overlap
      heavily, so the merge keeps whichever copy of an object carries the
      LATEST epoch — the freshest description of where it actually is.

   2. TLE-MAKER — the inverse of every other page here.  Instead of reading
      an element set, you write one: each field is its own input, the two
      lines are assembled in their real fixed columns with real checksums,
      and the result goes through the same SGP4 propagator as the genuine
      articles.  A hypothetical object is therefore flown exactly as a real
      one is, not approximated.

   3. DEEP ZOOM — the other globes on this site frame GEO and stop; their
      camera range is about 110 to 2200 units, roughly four halvings of
      altitude, and the Earth is one fixed texture throughout, so zooming
      past a point just magnifies the same pixels.  Here the range is
      100.017 to 1200 units — 17 levels, each halving the eye height, from
      70,000 km down to about a kilometre — and below ~1200 km the single
      texture is replaced by Web-Mercator satellite imagery tiles chosen
      from the camera's own altitude, so the detail actually increases.
      That is the part that needed an outside resource: globe.gl 2.32's
      tilesData layer plus Esri's World Imagery tile service, credited
      on screen.
   ────────────────────────────────────────────────────────────────────────── */
(function () {
  'use strict';

  // ── constants ──────────────────────────────────────────────────────────
  var GLOBE_R   = 100;                 // globe.gl's world radius, in units
  var EARTH_KM  = 6371;                // mean radius; 1 unit = 63.71 km
  var EARTH_EQ  = 6378.137;            // equatorial, for apogee/perigee
  var MU        = 398600.4418;         // km^3/s^2

  // Camera range.  maxDistance 1200 frames GEO with room to spare.
  //
  // The floor used to sit at 1.07 km on the belief that the imagery had
  // nothing left below it.  That was wrong twice over.  Esri's World Imagery
  // publishes 24 levels of detail and this page was asking for at most z17
  // (1.19 m/px), because level 16 was the deepest the camera could go and
  // the altitude-to-zoom formula never got past z17 from there.  Underneath
  // sat two more levels that were already paid for and already downloadable:
  //
  //    z18  0.597 m/px   real over 18 of 20 sampled sites worldwide
  //    z19  0.299 m/px   real over the large cities, from 0.31-0.5 m source
  //
  // Esri's own metadata says so - the Bengaluru block is WorldView-2 imagery
  // at RESOLUTION 0.5 m with MaxMapLevel 19, captured 08-Jan-2026 - and the
  // bytes agree: four z19 children of a z18 tile carry 3.4-4.1x the parent's
  // bytes for 4x the pixels, which an upsample could not do.  At z18 the page
  // was UNDER-sampling half-metre imagery.
  //
  // So the floor drops to 0.267 km, which is the altitude that renders a z19
  // tile at 1:1.  Below roughly that the service genuinely has nothing, and
  // going deeper would only be magnification - which is the one thing this
  // change is not for.  Where z19 is absent the zoom stops early instead;
  // see deepestLevelHere().
  var D_MIN = 100.0042;
  var D_MAX = 1200;
  var ALT_MAX_KM = (D_MAX - GLOBE_R) * (EARTH_KM / GLOBE_R);   // ~70,080
  var LEVELS = 19;                     // 0..18, each one halving the height

  // Marker size at depth.  A blob is 1.5 units across \u2014 95 km \u2014 which reads
  // well against a whole globe and swallows a city at zoom 8.  Worse, the
  // camera passes THROUGH a LEO satellite's own altitude around zoom 7, so a
  // world-sized marker does not merely grow, it engulfs the view.  Past
  // BLOB_FROM the marker therefore stops being a thing in the world and
  // becomes a mark on the glass: scaled to a fixed size on screen, so the
  // ground magnifies under it while it does not magnify with it.  It is never
  // scaled UP, so every view above BLOB_FROM is left exactly as it was.
  var BLOB_R    = 1.5;                 // core radius in units, as drawn far out
  var BLOB_HALO = 3.1;                 // and the halo round it
  // The ramp leads in half a level early so that level 5 ITSELF is already
  // smaller.  A ramp that begins exactly at 5 is by definition doing nothing
  // at 5, which is the level the obstruction was reported at; starting at 4.5
  // costs a barely visible 17% there and caps the marker near 23 px instead
  // of letting it peak at 36.
  var BLOB_FROM = 4.5;                 // zoom level the shrink leads in at
  var BLOB_FULL = 6.5;                 // and is fully in by
  var BLOB_PX   = 6;                   // on-screen core radius once it is, in pixels
  var BLOB_DIM  = 0.78;                // core opacity there (1 at rest)
  var HALO_REST = 0.22, HALO_DIM = 0.1;

  var TILE_ON_KM = 1200;               // above this the base texture is fine
  var TILE_MAX   = 180;                // draw budget; z drops rather than exceed it
  var TILE_CACHE_MAX = 320;            // ~80 MB of video memory held at most
  var TILE_URL   = 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}';
  var TILE_Z_MIN = 2, TILE_Z_MAX = 19;

  // Esri answers a request for a tile it has no imagery for with HTTP 200 and
  // a placeholder JPEG rather than a 404.  That placeholder is byte-identical
  // everywhere - 2,521 bytes, the same SHA-256 at the poles, mid-Pacific and
  // over Delhi - which makes "is there anything here?" an exact test rather
  // than a guess about blurriness.  The service also sends
  // Access-Control-Allow-Origin: *, so the probe can read the byte length
  // from the browser, and the GET warms the HTTP cache for the texture loader
  // that is about to want the same URL.
  var EMPTY_TILE_BYTES = 2521;

  // Drag rate.  ROT_GAIN is how many canvas-heights of ground a full-height
  // drag covers; ROT_MAX caps it so the far view is untouched.  The two meet
  // at ~15,000 km.  See the rotateSpeed note in onView for the derivation.
  var ROT_GAIN = 2.5;
  var ROT_MAX  = 0.9;

  var SEARCH_MAX = 60;                 // rows rendered per query
  var PLACE_MAX  = 40;                 // objects allowed on the globe at once
  var TICK_MS    = 1000;               // position refresh

  var COLOURS = ['#67e8a4', '#ffd166', '#ff6b6b', '#67c8ff', '#c792ea',
                 '#ff9f6b', '#7ee8e8', '#f78fb3', '#b5e853', '#ffa0a0'];

  // ── small helpers ──────────────────────────────────────────────────────
  var $ = function (id) { return document.getElementById(id); };
  function clamp(v, lo, hi) { return v < lo ? lo : v > hi ? hi : v; }
  function num(el, dflt) { var v = parseFloat(el.value); return isFinite(v) ? v : dflt; }

  // ╔══════════════════════════════════════════════════════════════════════╗
  // ║  TLE FORMATTING                                                      ║
  // ╚══════════════════════════════════════════════════════════════════════╝
  // A TLE is a fixed-column record, not a list of numbers with spaces
  // between them: SGP4 parsers read columns 27-33 as the eccentricity
  // whatever happens to be sitting there.  So every field below is built to
  // its exact width, and the two lines are asserted at 69 characters before
  // they are handed to the propagator.

  // Columns 45-52 and 54-61: "±NNNNN±N", an implied 0.NNNNN mantissa with
  // its own exponent.  BSTAR 0.0001 becomes " 10000-3".
  function expField(v) {
    if (!isFinite(v) || v === 0) return ' 00000-0';
    var sign = v < 0 ? '-' : ' ', a = Math.abs(v), e = 0;
    while (a >= 1)  { a /= 10; e++; }
    while (a < 0.1) { a *= 10; e--; }
    var m = Math.round(a * 1e5);
    if (m >= 100000) { m = Math.round(m / 10); e++; }   // 0.99999... rounded up
    return sign + String(m).padStart(5, '0') + (e < 0 ? '-' : '+') + Math.abs(e);
  }

  // Columns 34-43: "±.NNNNNNNN" — leading zero omitted, decimal explicit.
  function ndotField(v) {
    if (!isFinite(v)) v = 0;
    var sign = v < 0 ? '-' : ' ', a = Math.min(Math.abs(v), 0.99999999);
    return sign + '.' + String(Math.round(a * 1e8)).padStart(8, '0');
  }

  // Columns 1-68 summed digit by digit, a minus counting as 1, mod 10.
  function checksum(line) {
    var s = 0;
    for (var i = 0; i < 68 && i < line.length; i++) {
      var c = line.charAt(i);
      if (c >= '0' && c <= '9') s += +c;
      else if (c === '-') s += 1;
    }
    return s % 10;
  }

  function ang8(v)  { return v.toFixed(4).padStart(8); }
  function cat5(v)  { return String(v).slice(0, 5).padStart(5); }

  // Epoch is "YYDDD.DDDDDDDD" — the day-of-year is zero-padded to three
  // digits, so day 1 is 001 and not a space-padded 1.
  function epoch14(yy, day) {
    var p = day.toFixed(8).split('.');
    return String(yy % 100).padStart(2, '0') + p[0].padStart(3, '0') + '.' + p[1];
  }

  function buildTLE(f) {
    var desig = (String(f.dyr % 100).padStart(2, '0') +
                 String(f.dnum).padStart(3, '0') +
                 String(f.dpc || '').toUpperCase()).slice(0, 8).padEnd(8);

    var l1 = '1 ' + cat5(f.norad) + (f.cls || 'U') + ' ' + desig + ' ' +
             epoch14(f.eyr, f.eday) + ' ' + ndotField(f.ndot) + ' ' +
             expField(f.nddot) + ' ' + expField(f.bstar) + ' 0 ' +
             String(f.elnum).slice(0, 4).padStart(4);

    var l2 = '2 ' + cat5(f.norad) + ' ' + ang8(f.inc) + ' ' + ang8(f.raan) + ' ' +
             String(Math.round(clamp(f.ecc, 0, 0.9999999) * 1e7)).padStart(7, '0') + ' ' +
             ang8(f.argp) + ' ' + ang8(f.ma) + ' ' + f.mm.toFixed(8).padStart(11) +
             String(f.rev).slice(0, 5).padStart(5);

    l1 = l1.slice(0, 68) + checksum(l1);
    l2 = l2.slice(0, 68) + checksum(l2);
    return [l1, l2];
  }

  // Mean motion and eccentricity fix the shape; this is what the panel shows
  // so the numbers being typed mean something before the object is placed.
  function shapeOf(mm, ecc) {
    if (!(mm > 0)) return null;
    var T = 86400 / mm;                             // seconds
    var a = Math.cbrt(MU * T * T / (4 * Math.PI * Math.PI));
    return { a: a, T: T / 60, pe: a * (1 - ecc) - EARTH_EQ, ap: a * (1 + ecc) - EARTH_EQ };
  }

  // ╔══════════════════════════════════════════════════════════════════════╗
  // ║  GLOBE                                                               ║
  // ╚══════════════════════════════════════════════════════════════════════╝
  var globe, controls;

  function initGlobe() {
    // A logarithmic depth buffer is the price of the zoom range.  The near
    // plane has to fall to ~80 m for the deepest levels (see onView) while
    // the star background sits at 50,000 units, and a near/far ratio that
    // wide tears a normal depth buffer apart.  It can only be asked for when
    // the renderer is built, never switched on afterwards.
    globe = Globe({ rendererConfig: { logarithmicDepthBuffer: true, antialias: true } })
      .globeImageUrl('//unpkg.com/three-globe/example/img/earth-blue-marble.jpg')
      .bumpImageUrl('//unpkg.com/three-globe/example/img/earth-topology.png')
      .backgroundImageUrl('//unpkg.com/three-globe/example/img/night-sky.png')
      .showAtmosphere(true)
      .atmosphereAltitude(0.13)
      // Placed objects.  objectsData (not htmlElementsData) for the same
      // reason the rest of the site uses it — see CLAUDE.md.
      .objectsData([])
      .objectLat(function (d) { return d.lat; })
      .objectLng(function (d) { return d.lon; })
      .objectAltitude(function (d) { return d.alt / EARTH_KM; })
      .objectThreeObject(function (d) { return d.mesh; })
      .objectLabel(function (d) {
        return '<div style="font-family:JetBrains Mono,monospace;font-size:11px;' +
               'background:rgba(6,13,23,.93);border:1px solid rgba(110,200,255,.3);' +
               'border-radius:7px;padding:7px 10px;color:#cfe8ff;max-width:260px">' +
               '<b style="color:' + d.colour + '">' + esc(d.name) + '</b><br>' +
               (d.synthetic ? '<span style="color:#ffd166">hypothetical object</span>'
                            : 'NORAD ' + esc(d.norad) + ' · ' + esc(d.src)) + '<br>' +
               d.lat.toFixed(2) + '°, ' + d.lon.toFixed(2) + '° · ' +
               Math.round(d.alt).toLocaleString() + ' km</div>';
      })
      // Orbit tracks, one sampled period each.
      .pathsData([])
      .pathPoints(function (d) { return d.pts; })
      .pathPointLat(function (p) { return p[0]; })
      .pathPointLng(function (p) { return p[1]; })
      .pathPointAlt(function (p) { return p[2] / EARTH_KM; })
      .pathColor(function (d) { return d.colour; })
      .pathStroke(0.7)
      .pathTransitionDuration(0)
      // Imagery tiles — the deep-zoom layer.
      .tilesData([])
      .tileLat(function (d) { return d.lat; })
      .tileLng(function (d) { return d.lon; })
      .tileWidth(function (d) { return d.w; })
      .tileHeight(function (d) { return d.h; })
      // tileAltitude is in EARTH RADII, not units: 0.0016 would raise the
      // imagery 10.2 km, above the camera for the deepest five levels, and
      // the globe went blank because the view was under the shell looking at
      // the back of it.  127 m clears the surface with the camera's own floor
      // (1.07 km) eight times above it; z-fighting is handled by the
      // material's polygon offset instead of by a physical gap.
      .tileAltitude(0.00002)
      .tileCurvatureResolution(4)
      .tileMaterial(function (d) { return tileMaterial(d); })
      .tilesTransitionDuration(0)
      ($('globe'));

    controls = globe.controls();
    controls.autoRotate = false;
    controls.enableDamping = true;
    controls.dampingFactor = 0.12;
    controls.enablePan = false;        // the altitude maths below assumes the
                                       // orbit target stays at Earth's centre
    controls.zoomSpeed = 1.1;
    controls.minDistance = D_MIN;
    controls.maxDistance = D_MAX;

    globe.pointOfView({ lat: 20, lng: 78, altitude: 2.4 });
    fitGlobe();
    controls.addEventListener('change', onView);
    window.addEventListener('resize', function () { fitGlobe(); onView(); });
    onView();
  }

  // globe.gl defaults its canvas to window.innerWidth/innerHeight, not to the
  // element it was given.  With a 352 px panel down the left that makes the
  // canvas 352 px wider than its box: it keeps its left edge, overflows the
  // right, and the globe is drawn half a panel-width right of the space it
  // actually has.  The container's own rect is what it should have used.
  function fitGlobe() {
    var r = $('globe').getBoundingClientRect();
    if (!(r.width > 0 && r.height > 0)) return;
    globe.width(r.width).height(r.height);
    // Pin the centre mark and the loading chip to the canvas's measured box
    // rather than to a CSS inset.  styles.css gives the globe a different
    // box on narrow screens, and a crosshair that marks anything other than
    // the point the camera is aimed at is worse than none.
    ['sb-cross', 'sb-loading', 'sb-frozen'].forEach(function (cls) {
      var el = document.querySelector('.' + cls);
      if (!el) return;
      el.style.left = r.left + 'px';
      el.style.top = r.top + 'px';
      el.style.width = r.width + 'px';
      el.style.height = r.height + 'px';
      el.style.right = 'auto';
      el.style.bottom = 'auto';
    });
  }

  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  // ── imagery tiles ──────────────────────────────────────────────────────
  // One entry per (z, x, y): the texture, its material, the data object the
  // globe is handed, and a stamp for eviction.  Holding ONE data object per
  // tile matters as much as holding the texture - globe.gl's tile layer
  // joins on object identity, so handing it a freshly built object for a
  // tile that is already on screen makes it tear the mesh down and build
  // another.  Panning at depth did exactly that: twelve small moves left
  // 497 orphaned geometries and 137 textures behind, none of them freed.
  var tiles = Object.create(null);
  var tileUse = 0, loader = null;

  function tileEntry(z, x, y) {
    var key = z + '/' + x + '/' + y, e = tiles[key];
    if (e) { e.used = ++tileUse; return e; }
    if (!loader) loader = new THREE.TextureLoader();
    var tex = loader.load(TILE_URL.replace('{z}', z).replace('{x}', x).replace('{y}', y));
    tex.colorSpace = THREE.SRGBColorSpace;
    tex.generateMipmaps = false;         // a 256px tile is replaced by a
    tex.minFilter = THREE.LinearFilter;  // deeper one rather than minified
    e = tiles[key] = {
      key: key, tex: tex, used: ++tileUse,
      // Unlit: the imagery already carries the sun's own shading, and a lit
      // material would darken whichever half of the globe faces away.
      mat: tagTile(new THREE.MeshBasicMaterial({
        map: tex, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2
      })),
      data: null
    };
    return e;
  }

  function tagTile(m) { m.userData.nazarTile = true; return m; }

  function tileMaterial(d) { return tiles[d.key] ? tiles[d.key].mat : null; }

  // globe.gl's tile layer takes a mesh out of its group when the tile leaves
  // the view, but leaves the mesh's geometry allocated: 70 pans at depth ran
  // the count to 2,996 against 100 tiles actually on screen.  Each one is a
  // 12-vertex patch, so it is a slow leak rather than a fast one - but it is
  // unbounded, and the whole point of capping the texture cache is that
  // nothing here grows without limit.  Sweep the group after every update
  // and free whatever is no longer attached to it.
  var tileGroup = null, tileGeo = new Set();

  function sweepTileGeometries() {
    if (!tileGroup) {
      globe.scene().traverse(function (o) {
        if (!tileGroup && o.isMesh && o.material && o.material.userData &&
            o.material.userData.nazarTile && o.parent) {
          tileGroup = o.parent;
        }
      });
      if (!tileGroup) return 0;
    }
    var now = new Set(), freed = 0;
    for (var i = 0; i < tileGroup.children.length; i++) {
      var g = tileGroup.children[i].geometry;
      if (g) now.add(g);
    }
    tileGeo.forEach(function (g) { if (!now.has(g)) { g.dispose(); freed++; } });
    tileGeo = now;
    return freed;
  }

  // Nothing here is ever reloaded cheaply - every eviction is a fresh trip to
  // the tile server if the view comes back - so the cache is generous.  But
  // it cannot be unbounded: at 256 KB of video memory per 256x256 tile,
  // exploring at the deepest levels would otherwise climb past a gigabyte.
  function evictTiles(live) {
    var keys = Object.keys(tiles);
    if (keys.length <= TILE_CACHE_MAX) return 0;
    keys.sort(function (a, b) { return tiles[a].used - tiles[b].used; });
    var drop = keys.length - TILE_CACHE_MAX, n = 0;
    for (var i = 0; i < keys.length && n < drop; i++) {
      if (live[keys[i]]) continue;              // never evict what is on screen
      var e = tiles[keys[i]];
      e.tex.dispose();
      e.mat.dispose();
      delete tiles[keys[i]];
      n++;
    }
    return n;
  }

  // Web Mercator, both directions.
  function lon2x(lon, z) { return Math.floor((lon + 180) / 360 * Math.pow(2, z)); }
  function lat2y(lat, z) {
    var r = lat * Math.PI / 180;
    return Math.floor((1 - Math.log(Math.tan(r) + 1 / Math.cos(r)) / Math.PI) / 2 * Math.pow(2, z));
  }
  function y2lat(y, z) {
    var n = Math.PI - 2 * Math.PI * y / Math.pow(2, z);
    return 180 / Math.PI * Math.atan(0.5 * (Math.exp(n) - Math.exp(-n)))
  }

  // Altitude -> tile zoom.  156543 m/px is the equatorial resolution at
  // z = 0; the camera's ~50 degree field of view puts roughly 0.93 x altKm
  // of ground across the viewport, so matching a 256 px tile to 256 screen
  // pixels gives z = log2(168326 / altKm).
  //
  // The guard used to floor altKm at 0.5 km, which never mattered while the
  // camera stopped at 1.07 km.  With the floor at 0.267 km it silently cost
  // the deepest level: 0.267 km clamped to 0.5 gives z18 where the geometry
  // asks for z19, so the last level would have drawn a magnified z18 - the
  // exact failure this work set out to avoid.  It is now 0.2, matching the
  // floor levelForAlt already used, and sits below the camera's own minimum
  // so it bounds nothing in normal use.
  function zoomForAlt(altKm) {
    return clamp(Math.round(Math.log2(168326 / Math.max(altKm, 0.2))), TILE_Z_MIN, TILE_Z_MAX);
  }

  var lastTileKey = '';

  // ── is there actually imagery down there? ──────────────────────────────
  //
  // Coverage is uneven and the unevenness is not academic: of twenty sampled
  // sites, eleven carry z19, seven stop at z18 and two - Kourou and Baikonur
  // - stop at z17.  Several of those are places this site cares about, so
  // Sriharikota and Byalalu hold at z18 while Bengaluru and Hyderabad go to
  // z19.  Letting the camera descend anyway would hand back a magnified z18,
  // which is precisely the blur this change exists to avoid.
  //
  // So: probe ONE tile - the one under the crosshair - per level, and cache
  // the verdict by tile key.  Neighbouring views reuse it because they land
  // on the same tile, and a verdict is never discarded, so panning around a
  // city costs a handful of 2.5-20 KB GETs in total.  Tri-state on purpose:
  // undefined means "not asked yet" and must not be read as "no".
  var tileHas = Object.create(null);     // 'z/x/y' -> true | false
  var probing = Object.create(null);

  function probeTile(z, x, y, then) {
    var k = z + '/' + x + '/' + y;
    if (k in tileHas) return tileHas[k];
    if (probing[k]) return undefined;
    probing[k] = 1;
    fetch(TILE_URL.replace('{z}', z).replace('{x}', x).replace('{y}', y))
      .then(function (r) { return r.ok ? r.arrayBuffer() : null; })
      .then(function (buf) {
        // A failed request is NOT evidence of absence - a dropped connection
        // would otherwise permanently brand a tile as empty - so only a
        // clean read decides, and anything that is not the placeholder counts
        // as real imagery.
        if (buf) tileHas[k] = buf.byteLength !== EMPTY_TILE_BYTES;
        else delete probing[k];
        if (buf && then) then();
      })
      .catch(function () { delete probing[k]; });
    return undefined;
  }

  // The deepest zoom level the imagery under the crosshair can actually
  // support, used to stop the camera rather than to blur the ground.  Levels
  // not yet probed are treated as available, so the view is never held back
  // by a probe that has not come home; if it comes home empty the cap
  // tightens and onView pulls the camera up to it.
  var levelCap = LEVELS - 1;

  function refreshLevelCap(pov) {
    var cap = LEVELS - 1;
    for (var L = LEVELS - 1; L > 0; L--) {
      var z = zoomForAlt(altForLevel(L));
      if (z <= TILE_Z_MIN) break;
      var x = lon2x(pov.lng, z), y = lat2y(clamp(pov.lat, -85, 85), z);
      var v = probeTile(z, x, y, function () { onView(); });
      if (v === false) cap = L - 1; else break;   // first level with data wins
    }
    levelCap = cap;
    return cap;
  }

  function updateTiles(pov, altKm) {
    if (altKm > TILE_ON_KM) {
      if (lastTileKey) {
        lastTileKey = '';
        globe.tilesData([]);
        sweepTileGeometries();
        setImgLabel('base texture');
      }
      return;
    }

    var z = zoomForAlt(altKm), box, span;
    // Cover rather more ground than is strictly visible, so a small drag
    // does not expose bare texture; drop a level rather than blow the budget.
    for (;;) {
      span = 1.6 * altKm;
      var dLat = clamp((span / 2) / 111.32, 0.0001, 85);
      var dLon = clamp(dLat / Math.max(Math.cos(pov.lat * Math.PI / 180), 0.02), 0.0001, 180);
      var y0 = lat2y(clamp(pov.lat + dLat, -85, 85), z), y1 = lat2y(clamp(pov.lat - dLat, -85, 85), z);
      var x0 = lon2x(pov.lng - dLon, z), x1 = lon2x(pov.lng + dLon, z);
      var n = Math.pow(2, z);
      if (x1 - x0 + 1 > n) { x0 = 0; x1 = n - 1; }
      var count = (x1 - x0 + 1) * (y1 - y0 + 1);
      if (count <= TILE_MAX || z <= TILE_Z_MIN) {
        box = { x0: x0, x1: x1, y0: y0, y1: y1, n: n };
        break;
      }
      z--;
    }

    // Having settled z on the draw budget, drop it again past any level the
    // service has no imagery for. Only a verdict of exactly false moves it:
    // an unprobed level is drawn and corrected when its answer arrives.
    var guard = 0;
    while (z > TILE_Z_MIN && guard++ < 8 &&
           probeTile(z, lon2x(pov.lng, z), lat2y(clamp(pov.lat, -85, 85), z),
                     function () { lastTileKey = ''; onView(); }) === false) {
      z--;
      var nn = Math.pow(2, z);
      var dLat2 = clamp((1.6 * altKm / 2) / 111.32, 0.0001, 85);
      var dLon2 = clamp(dLat2 / Math.max(Math.cos(pov.lat * Math.PI / 180), 0.02), 0.0001, 180);
      box = { x0: lon2x(pov.lng - dLon2, z), x1: lon2x(pov.lng + dLon2, z),
              y0: lat2y(clamp(pov.lat + dLat2, -85, 85), z),
              y1: lat2y(clamp(pov.lat - dLat2, -85, 85), z), n: nn };
      if (box.x1 - box.x0 + 1 > nn) { box.x0 = 0; box.x1 = nn - 1; }
    }

    var key = z + ':' + box.x0 + ',' + box.x1 + ',' + box.y0 + ',' + box.y1;
    if (key === lastTileKey) return;        // same patch — don't rebuild the layer
    lastTileKey = key;

    var out = [], live = Object.create(null), w = 360 / box.n;
    for (var y = Math.max(box.y0, 0); y <= Math.min(box.y1, box.n - 1); y++) {
      var top = y2lat(y, z), bot = y2lat(y + 1, z);
      for (var x = box.x0; x <= box.x1; x++) {
        var xi = ((x % box.n) + box.n) % box.n;         // wrap across the date line
        var e = tileEntry(z, xi, y);
        // Same tile, same object, every time it is asked for - which is what
        // lets the layer keep the mesh it already built.
        if (!e.data) {
          e.data = { key: e.key, z: z, x: xi, y: y,
                     lon: (xi / box.n) * 360 - 180 + w / 2,
                     lat: (top + bot) / 2, w: w, h: top - bot };
        }
        live[e.key] = 1;
        out.push(e.data);
      }
    }
    globe.tilesData(out);
    sweepTileGeometries();
    evictTiles(live);
    // Naming the resolution rather than only the level, because 0.30 m/px is
    // the fact a reader wants and 'z19' is not.
    var mpp = 156543.03 * Math.cos(pov.lat * Math.PI / 180) / Math.pow(2, z);
    setImgLabel('tiles z' + z + ' \u00b7 ' + out.length + ' \u00b7 ' +
                (mpp < 1 ? (mpp * 100).toFixed(0) + ' cm/px' : mpp.toFixed(1) + ' m/px'));
  }

  function setImgLabel(s) { $('sb-img').textContent = s; }

  // ── zoom control ───────────────────────────────────────────────────────
  // Level 0 is the top of the range and each step halves the eye height, so
  // the level is just log2 of the ratio.  Moving the camera by altitude
  // alone leaves lat/lng untouched, which is what keeps the point under the
  // crosshair there while the user keeps zooming.
  function altForLevel(L) { return ALT_MAX_KM / Math.pow(2, clamp(L, 0, LEVELS - 1)); }
  function levelForAlt(km) { return clamp(Math.log2(ALT_MAX_KM / Math.max(km, 0.2)), 0, LEVELS - 1); }

  var sliderBusy = false;      // set while onView writes the slider, so the
                               // echo of that write is not read back as input
  var capRecovering = false;   // set while easing back up to a tightened cap

  function goToLevel(L, ms) {
    var pov = globe.pointOfView();
    // Held to whatever the ground under the crosshair can actually show. The
    // cap only ever comes from a tile the service answered as empty, so this
    // stops the camera at the last level with real detail instead of letting
    // it carry on magnifying one.
    L = Math.min(L, refreshLevelCap(pov));
    globe.pointOfView({ lat: pov.lat, lng: pov.lng,
                        altitude: altForLevel(L) / EARTH_KM }, ms || 0);
    // A transition drives the camera over several frames and OrbitControls
    // only fires 'change' for its own input, so refresh the read-outs here.
    if (ms) setTimeout(onView, ms + 30); else onView();
  }

  function stepZoom(dir) {
    goToLevel(Math.round(levelForAlt(globe.pointOfView().altitude * EARTH_KM)) + dir, 260);
  }

  // ── the zoom read-out, and taming the drag at depth ────────────────────
  var viewLevel = 0;        // continuous zoom level, read by the blob scaler

  function onView() {
    var pov = globe.pointOfView();
    var altKm = pov.altitude * EARTH_KM;
    var d = GLOBE_R * (1 + pov.altitude);        // camera distance, in units
    var level = clamp(Math.round(Math.log2(ALT_MAX_KM / Math.max(altKm, 0.2))), 0, LEVELS - 1);

    // The denominator is what this VIEW can reach, not the abstract maximum:
    // reading "16 / 18" over Kourou while the zoom refuses to move would be
    // the page lying about why.  When the cap bites it says so.
    var cap = refreshLevelCap(pov);
    $('sb-zl').textContent = level + ' / ' + cap +
      (cap < LEVELS - 1 ? ' \u00b7 no deeper imagery here' : '');
    $('sb-alt').textContent = altKm < 10  ? altKm.toFixed(2) + ' km'
                            : altKm < 999 ? Math.round(altKm) + ' km'
                                          : Math.round(altKm).toLocaleString() + ' km';
    $('sb-centre').textContent = fmtLat(pov.lat) + ' ' + fmtLon(pov.lng);

    // Close enough that the flight is over.  The last fraction of the tween
    // is dropped onto the typed value rather than left a few ten-thousandths
    // short, so the line and the read-out agree and the number the user
    // asked for is the number they get.
    if (pendingGoto &&
        Math.abs(pov.lat - pendingGoto.lat) < 0.002 &&
        Math.abs(wrapLon(pov.lng) - pendingGoto.lon) < 0.002) {
      var t = pendingGoto;
      pendingGoto = null;
      globe.pointOfView({ lat: t.lat, lng: t.lon, altitude: pov.altitude }, 0);
      arrived({ lat: t.lat, lng: t.lon });
    }

    var exact = levelForAlt(altKm);
    viewLevel = exact;
    var sl = $('sb-zslider');
    sliderBusy = true;
    sl.value = exact;
    sl.style.setProperty('--fill', (exact / (LEVELS - 1) * 100).toFixed(1) + '%');
    sliderBusy = false;
    $('sb-zin').disabled = exact >= cap - 0.02;
    $('sb-zout').disabled = exact <= 0.02;

    var cam = globe.camera();

    // OrbitControls turns a drag into an angle without reference to how far
    // away the camera is: the same inch of mouse travel sweeps the same
    // degrees at 70,000 km as at 1 km, and on the ground a degree is 111 km
    // either way.  A 0.35 power of altitude was not nearly enough - it slows
    // the rate 21x across a 65,000x range of altitude, so a 100 px drag
    // moved a third of a screen at the top and 224 screens at the bottom.
    //
    // What the hand expects is to drag the GROUND rather than the globe: a
    // pixel of cursor travel should move the surface about a pixel.  Feed
    // that through OrbitControls' own conversion - a drag of the full canvas
    // height sweeps 2*pi*rotateSpeed radians - and it comes out as
    //
    //     rotateSpeed = altitude * tan(fov/2) / (pi * R)
    //
    // which is LINEAR in altitude, not a fractional power of it, and is
    // independent of the window size (the canvas height cancels).  ROT_GAIN
    // lifts it above a literal 1:1 so the drag reads as responsive rather
    // than sticky, and it is chosen so the ceiling is reached at about
    // 15,000 km - the altitude the page opens at.  Above that the far view
    // keeps exactly the feel it always had; below it every level now drags
    // at that same feel instead of accelerating into chaos.
    controls.rotateSpeed = clamp(
      ROT_GAIN * altKm * Math.tan(cam.fov * Math.PI / 360) / (Math.PI * EARTH_KM),
      1e-6, ROT_MAX);

    // globe.gl builds its camera with near = 0.1 units, which is 6.4 km: at
    // the bottom of this range the whole Earth falls inside the near plane
    // and is clipped away, and the screen goes blank.  No amount of
    // minDistance fixes that - the frustum is the real floor on how close a
    // globe.gl globe can get, and the other globes here never meet it
    // because they stop 637 km up.  So the near plane descends with the
    // camera, held at the stock 0.1 for ordinary altitudes.
    var near = clamp((d - GLOBE_R) * 0.08, 0.00002, 0.1);
    if (cam.near !== near) { cam.near = near; cam.updateProjectionMatrix(); }

    // A verdict can arrive after the camera has already descended past it -
    // the probe is asynchronous and the wheel is not.  Rather than leave the
    // user parked on a magnified tile, ease back up to the last level that
    // has real detail.  Guarded so this cannot fight the tween it starts.
    if (exact > cap + 0.02 && !capRecovering) {
      capRecovering = true;
      globe.pointOfView({ lat: pov.lat, lng: pov.lng,
                          altitude: altForLevel(cap) / EARTH_KM }, 300);
      setTimeout(function () { capRecovering = false; onView(); }, 340);
    }

    updateTiles(pov, altKm);
  }

  // ── where the crosshair is pointing ────────────────────────────────────
  // Four decimal places throughout, matching the input step: that is about
  // 11 m at the equator, which is roughly what the deepest zoom resolves.
  function fmtLat(v) { return Math.abs(v).toFixed(4) + '\u00b0' + (v < 0 ? 'S' : 'N'); }
  function fmtLon(v) { return Math.abs(wrapLon(v)).toFixed(4) + '\u00b0' + (wrapLon(v) < 0 ? 'W' : 'E'); }

  // The camera's longitude accumulates as the globe is spun, so after a few
  // turns pointOfView reports 437 degrees rather than 77.
  function wrapLon(v) { return ((((v + 180) % 360) + 360) % 360) - 180; }

  var pendingGoto = null, gotoFallback = null;

  // Always reports where the camera actually IS, so the line cannot claim a
  // place the flight stopped short of.  On arrival the two are the same.
  function arrived(pov) {
    pendingGoto = null;
    clearTimeout(gotoFallback);
    $('sb-ll-msg').textContent = 'Centred on ' + fmtLat(pov.lat) + ' ' + fmtLon(pov.lng) + '.';
  }

  function gotoPlace() {
    var la = $('sb-lat'), lo = $('sb-lon');
    var lat = parseFloat(la.value), lon = parseFloat(lo.value);
    var badLat = !isFinite(lat) || lat < -90 || lat > 90;
    var badLon = !isFinite(lon) || lon < -180 || lon > 180;
    la.classList.toggle('bad', badLat);
    lo.classList.toggle('bad', badLon);
    if (badLat || badLon) {
      $('sb-ll-msg').innerHTML = '<span class="sb-warn">' +
        (badLat && badLon ? 'Latitude must be −90 to 90 and longitude −180 to 180.'
         : badLat ? 'Latitude must be between −90 and 90.'
                  : 'Longitude must be between −180 and 180.') + '</span>';
      return false;
    }
    // Altitude is left alone: going to a place should not also change how
    // far away you are standing from it.
    globe.pointOfView({ lat: lat, lng: lon, altitude: globe.pointOfView().altitude }, 900);
    // The flight takes about a second, and longer again when the tab is in
    // the background and its frames are throttled, so the arrival is
    // reported by onView when the camera is actually there rather than
    // asserted here while it is still halfway.
    pendingGoto = { lat: lat, lon: lon };
    $('sb-ll-msg').textContent = 'Going to ' + fmtLat(lat) + ' ' + fmtLon(lon) + '\u2026';
    setTimeout(onView, 950);
    // If the flight is interrupted, or the tween settles a hair short, the
    // line would otherwise read "Going to" for ever.
    clearTimeout(gotoFallback);
    gotoFallback = setTimeout(function () {
      if (pendingGoto) arrived(globe.pointOfView());
    }, 4000);
    return true;
  }

  function readCentre() {
    var pov = globe.pointOfView();
    $('sb-lat').value = pov.lat.toFixed(4);
    $('sb-lon').value = wrapLon(pov.lng).toFixed(4);
    $('sb-lat').classList.remove('bad');
    $('sb-lon').classList.remove('bad');
    $('sb-ll-msg').textContent = 'Read from the crosshair.';
  }

  // ╔══════════════════════════════════════════════════════════════════════╗
  // ║  CATALOGUE                                                           ║
  // ╚══════════════════════════════════════════════════════════════════════╝
  // One entry per object: { norad, name, intl, src, l1, l2, epoch }.
  var cat = [], byId = Object.create(null);

  // TLE epoch as a sortable number — the merge needs to compare two copies
  // of the same object and keep the one describing the later moment.
  function tleEpoch(l1) {
    var yy = parseInt(l1.substring(18, 20), 10);
    var dd = parseFloat(l1.substring(20, 32));
    if (!isFinite(yy) || !isFinite(dd)) return -1;
    return (yy < 57 ? 2000 + yy : 1900 + yy) * 1000 + dd;
  }

  function intlOf(l1) {
    var d = l1.substring(9, 17).trim();
    if (!d) return '';
    var yy = parseInt(d.substring(0, 2), 10);
    if (!isFinite(yy)) return d;
    return (yy < 57 ? 2000 + yy : 1900 + yy) + '-' + d.substring(2).trim();
  }

  // Latest epoch wins; a tie keeps what is already there.
  function offer(name, l1, l2, src) {
    if (!l1 || !l2 || l1.length < 60 || l2.length < 60) return;
    // catalogNumber decodes Alpha-5 too, so A1228 and 101228 are one object
    // rather than two entries that never merge.
    var n = window.Argos.catalogNumber(l1.substring(2, 7));
    if (!isFinite(n)) return;
    var id = String(n);
    var ep = tleEpoch(l1), had = byId[id];
    if (had && had.epoch >= ep) return;
    var nm = (name || '').trim() || ('OBJECT ' + id);
    // The lower-cased search key is set here, with the record, rather than in
    // a pass afterwards: built later it is absent for every entry until the
    // last bundle lands, and anything searching before that throws on it.
    var rec = {
      norad: id, name: nm, key: nm.toLowerCase(),
      intl: intlOf(l1), src: src, l1: l1, l2: l2, epoch: ep
    };
    if (had) { for (var k in rec) had[k] = rec[k]; return; }
    byId[id] = rec;
    cat.push(rec);
  }

  function readBundle(doc, src) {
    var a = (doc && doc.sats) || [];
    for (var i = 0; i < a.length; i++) {
      var s = a[i];
      if (s && s.t && s.t.length >= 2) offer(s.n, s.t[0], s.t[1], src);
    }
    return a.length;
  }

  async function loadCatalogue() {
    var ctLabel = '—';

    // CelesTrak first (live, cached or bundled — the loader decides), then
    // the Space-Track bundles on top.  Both are wanted even though they
    // overlap: CelesTrak's "active" set is usually fresher, Space-Track's
    // two bundles carry ~20,000 objects CelesTrak leaves out of it.
    var jobs = [
      window.Argos.fetchTLEs().then(function (r) {
        ctLabel = r.source;
        for (var i = 0; i < r.tles.length; i++) {
          offer(r.tles[i].name, r.tles[i].l1, r.tles[i].l2, 'CelesTrak');
        }
      }).catch(function () { ctLabel = 'unavailable'; }),

      fetch('data/spacetrack-gp.json', { cache: 'no-cache' })
        .then(function (r) { return r.json(); })
        .then(function (d) { readBundle(d, 'Space-Track'); })
        .catch(function () {}),

      fetch('data/spacetrack-other.json', { cache: 'no-cache' })
        .then(function (r) { return r.json(); })
        .then(function (d) { readBundle(d, 'Space-Track'); })
        .catch(function () {})
    ];
    await Promise.all(jobs);

    cat.sort(function (a, b) { return a.name < b.name ? -1 : a.name > b.name ? 1 : 0; });

    $('sb-q').disabled = false;
    $('sb-count').innerHTML = '<b>' + cat.length.toLocaleString() + '</b> objects indexed · ' +
                              'CelesTrak (' + esc(ctLabel) + ') + Space-Track';
    $('sb-loading').hidden = true;
    if (!cat.length) {
      $('sb-count').innerHTML = '<span class="sb-warn">No element sets could be loaded. ' +
                                'Check the connection and reload.</span>';
    }
  }

  // ── search ─────────────────────────────────────────────────────────────
  var hits = [], picked = null;

  function search(q) {
    q = q.trim().toLowerCase();
    if (!q) return [];
    var digits = /^[0-9]+$/.test(q);
    // The scan below gives up once it has enough rows, and the catalogue is
    // ordered by name, so an exact catalogue number can sit past the cut-off
    // and never be reached.  Take it from the index instead of hoping.
    var exact = [], starts = [], has = [];
    if (digits && byId[q]) exact.push(byId[q]);
    for (var i = 0; i < cat.length; i++) {
      var r = cat[i];
      if (digits) {
        if (r.norad === q) continue;               // already taken from byId
        else if (r.norad.indexOf(q) === 0) starts.push(r);
        else if (r.key.indexOf(q) >= 0 || r.intl.toLowerCase().indexOf(q) >= 0) has.push(r);
      } else {
        var p = r.key.indexOf(q);
        if (p === 0) starts.push(r);
        else if (p > 0) has.push(r);
        else if (r.intl.toLowerCase().indexOf(q) >= 0) has.push(r);
      }
      if (exact.length + starts.length + has.length > SEARCH_MAX * 4) break;
    }
    return exact.concat(starts, has).slice(0, SEARCH_MAX);
  }

  function renderResults() {
    var ul = $('sb-results');
    ul.innerHTML = '';
    if (!hits.length) { $('sb-place').disabled = true; return; }
    hits.forEach(function (r, i) {
      var li = document.createElement('li');
      if (picked === r) li.className = 'sel';
      li.innerHTML = '<span class="nm">' + esc(r.name) + '</span>' +
                     '<span class="meta">' + esc(r.norad) +
                     (r.intl ? ' · ' + esc(r.intl) : '') + ' · </span>' +
                     '<span class="src">' + esc(r.src) + '</span>';
      li.addEventListener('click', function () {
        picked = r; renderResults(); $('sb-place').disabled = false;
      });
      if (i === 0 && !picked) { picked = r; li.className = 'sel'; }
      ul.appendChild(li);
    });
    $('sb-place').disabled = !picked;
  }

  // ╔══════════════════════════════════════════════════════════════════════╗
  // ║  PLACING THINGS                                                      ║
  // ╚══════════════════════════════════════════════════════════════════════╝
  var placed = [], nextColour = 0;

  // ── the clock ──────────────────────────────────────────────────────────
  // Every reading of "now" on this page goes through nowDate(), so freezing
  // is one variable rather than a flag each caller has to remember.  An
  // object placed while frozen therefore appears where it is at the frozen
  // instant, not where it is at the instant the button happened to be
  // pressed, and its orbit track is sampled from the same moment.
  var frozenAt = null;

  function nowDate() { return frozenAt ? new Date(frozenAt.getTime()) : new Date(); }
  function isFrozen() { return !!frozenAt; }

  function stampUTC(d) {
    return d.toISOString().replace('T', ' ').slice(0, 19) + ' UTC';
  }

  function setFrozen(on) {
    if (on === isFrozen()) return;
    frozenAt = on ? new Date() : null;
    renderClock();
    // Nothing has moved, but the cones have to be re-measured against the
    // instant that is now being held.
    window.SandboxCone.sync(placed);
    coneValues();
  }

  function renderClock() {
    var btn = $('sb-freeze'), held = $('sb-held'), badge = $('sb-frozen');
    var on = isFrozen();
    btn.disabled = !placed.length;
    btn.classList.toggle('on', on);
    btn.innerHTML = on ? '\u25b6 UNFREEZE' : '\u23f8 FREEZE';
    btn.title = on ? 'Let the clock run again'
                   : 'Hold the clock still so cones can be set without the satellites drifting';
    held.classList.toggle('idle', !on);
    held.textContent = on ? 'Held at ' + stampUTC(frozenAt)
                     : placed.length ? 'Running live.'
                     : 'Running live \u2014 nothing placed yet.';
    badge.hidden = !on;
    // Time only on the badge: the full date is on the line under the button,
    // and a long chip collides with the back link on a narrow globe.
    if (on) $('sb-frozen-t').textContent = stampUTC(frozenAt).slice(11);
  }

  function makeMesh(colour) {
    var g = new THREE.Group();
    // transparent from the start even at full opacity: flipping the flag at
    // run time recompiles the shader, and this one is animated every frame.
    var core = new THREE.Mesh(
      new THREE.SphereGeometry(BLOB_R, 14, 14),
      new THREE.MeshBasicMaterial({ color: colour, transparent: true, opacity: 1 })
    );
    var halo = new THREE.Mesh(                  // halo, so it reads at distance
      new THREE.SphereGeometry(BLOB_HALO, 14, 14),
      new THREE.MeshBasicMaterial({ color: colour, transparent: true, opacity: HALO_REST })
    );
    g.add(core, halo);

    // Scales the two meshes rather than their group, so globe.gl keeps sole
    // ownership of the group's transform.  Hung on BOTH of them because the
    // renderer sorts the transparent pass and either may be reached first;
    // whichever it is does the work for the pair, and three.js rebuilds a
    // model-view matrix from matrixWorld after onBeforeRender, so a scale set
    // here lands on this frame.
    var wp = new THREE.Vector3();
    var fit = function (renderer, scene, cam) {
      var t = clamp((viewLevel - BLOB_FROM) / (BLOB_FULL - BLOB_FROM), 0, 1);
      var k = 1;
      if (t > 0) {
        core.getWorldPosition(wp);
        // World radius that subtends BLOB_PX pixels at this distance, from
        // the camera's own field of view and the canvas's real height, so it
        // comes out the same size on any screen.
        var h = renderer.domElement.clientHeight || 800;
        var want = cam.position.distanceTo(wp) *
                   Math.tan(cam.fov * Math.PI / 360) * 2 * BLOB_PX / h;
        // Geometric, not linear: a scale is multiplicative, and easing it
        // linearly towards a target that is itself collapsing as the camera
        // closes made the marker SWELL through 5.5-6 before dropping. k**t
        // is 1 at t=0 and the full target at t=1, and falls monotonically
        // on screen in between, which is what reads as graceful.
        k = Math.pow(Math.min(1, want / BLOB_R), t);
      }
      core.scale.setScalar(k); core.updateMatrixWorld();
      halo.scale.setScalar(k); halo.updateMatrixWorld();
      core.material.opacity = 1 + (BLOB_DIM - 1) * t;
      halo.material.opacity = HALO_REST + (HALO_DIM - HALO_REST) * t;
    };
    core.onBeforeRender = fit;
    halo.onBeforeRender = fit;
    return g;
  }

  // One period of sub-points, for the orbit line.
  function trackOf(satrec, when) {
    var mm = satrec.no * 1440 / (2 * Math.PI);          // rev/day
    if (!(mm > 0)) return [];
    var periodMs = 86400000 / mm, pts = [], N = 180;
    for (var i = 0; i <= N; i++) {
      var p = window.Argos.propagate(satrec, new Date(when.getTime() + periodMs * i / N));
      if (p && isFinite(p.lat) && isFinite(p.lon)) pts.push([p.lat, p.lon, p.alt]);
    }
    return pts;
  }

  function place(rec) {
    if (placed.length >= PLACE_MAX) {
      flash('The globe is holding ' + PLACE_MAX + ' objects already — remove one first.');
      return false;
    }
    // Names repeat across the catalogue - there are dozens of OBJECT A - so
    // the number is what separates two of them, not the name.
    var uid = rec.uid || rec.norad;
    if (placed.some(function (p) { return p.uid === uid; })) {
      flash(rec.name + ' is already on the globe.');
      return false;
    }

    var satrec;
    try { satrec = satellite.twoline2satrec(rec.l1, rec.l2); }
    catch (e) { satrec = null; }
    if (!satrec || satrec.error) {
      flash('SGP4 rejected that element set' + (satrec ? ' (error ' + satrec.error + ')' : '') + '.');
      return false;
    }
    var now = nowDate(), p = window.Argos.propagate(satrec, now);
    if (!p || !isFinite(p.lat) || !isFinite(p.lon) || !isFinite(p.alt)) {
      flash('That element set propagates to nowhere — it is probably too old to use.');
      return false;
    }

    var colour = COLOURS[nextColour++ % COLOURS.length];
    placed.push({
      uid: uid, name: rec.name, norad: rec.norad, src: rec.src,
      synthetic: !!rec.synthetic, satrec: satrec, colour: colour,
      mesh: makeMesh(colour), lat: p.lat, lon: p.lon, alt: p.alt,
      pts: trackOf(satrec, now)
    });
    redraw();
    globe.pointOfView({ lat: p.lat, lng: p.lon }, 700);
    return true;
  }

  function remove(uid) {
    placed = placed.filter(function (p) { return p.uid !== uid; });
    redraw();
  }

  function redraw() {
    globe.objectsData(placed.slice());
    globe.pathsData(placed.filter(function (p) { return p.pts.length > 1; })
                          .map(function (p) { return { pts: p.pts, colour: p.colour }; }));
    // Before the list, so each row knows whether its object still has a cone.
    window.SandboxCone.sync(placed);
    renderPlaced();
    conePanel();
    // A held clock over an empty globe is a state with nothing in it and a
    // disabled button to leave it by, so emptying the globe lets time run.
    if (!placed.length) frozenAt = null;
    renderClock();
  }


  // ── sensor cones ───────────────────────────────────────────────────────
  // sandbox-cone.js owns the geometry; this owns the panel that edits it and
  // the toggle beside each object.  The module is the only thing that knows
  // where a cone points, so every reading here is asked of it rather than
  // kept in step with it.

  function coneOf(uid) { return window.SandboxCone.find(uid); }
  function sel() { return window.SandboxCone.selected(); }

  var nudge = 1;            // degrees a +/- press moves a field

  // Mark whichever row the panel is editing.  By class rather than by
  // re-rendering the list, for the reason tick() gives: rebuilding the rows
  // would rebuild every button under whatever the pointer is over.
  function markSel() {
    var c = sel();
    placed.forEach(function (p) {
      if (p.rowEl) p.rowEl.classList.toggle('sel', !!c && c.uid === p.uid);
    });
  }

  // Which cone the panel edits.  Chips rather than a dropdown: the colour is
  // the only thing tying a row of numbers to a shape on the globe, and a
  // <select> cannot show one.
  function coneStructure() {
    var list = window.SandboxCone.list(), c = sel();
    $('sb-cone-none').hidden = !!c;
    $('sb-cone-ui').hidden = !c;
    var box = $('sb-cone-chips');
    box.innerHTML = '';
    list.forEach(function (k) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'sb-chip' + (c && c.uid === k.uid ? ' on' : '') + (k.stare ? ' lock' : '');
      b.title = k.stare ? k.name + ' \u2014 holding on ' + k.stare.lat.toFixed(3) + ', ' +
                          k.stare.lng.toFixed(3) : k.name;
      b.innerHTML = '<i style="background:' + k.colour + '"></i><span></span>';
      b.querySelector('span').textContent = k.name;
      b.addEventListener('click', function () {
        window.SandboxCone.select(k.uid);
        conePanel();
      });
      box.appendChild(b);
    });
    box.hidden = list.length < 2;
    markSel();
  }

  function setSlider(el, v) {
    el.value = v;
    var lo = parseFloat(el.min), hi = parseFloat(el.max);
    el.style.setProperty('--fill', ((v - lo) / (hi - lo) * 100).toFixed(1) + '%');
  }

  function deg2(v) { return Math.abs(v).toFixed(2) + '\u00b0'; }

  function coneRead(c) {
    var s = c.stats;
    if (!s) return '';
    if (s.miss) return '<span class="warn">The cone is not touching the Earth.</span>';
    var a = s.areaKm2, area = a >= 1e6 ? (a / 1e6).toFixed(2) + ' million km\u00b2'
                                      : Math.round(a).toLocaleString() + ' km\u00b2';
    var out = '<span class="k">covers</span> <b>' + area + '</b><br>' +
              '<span class="k">widest span</span> <b>' +
                Math.round(s.acrossKm).toLocaleString() + ' km</b><br>' +
              '<span class="k">centred</span> <b>' +
                deg2(s.lat) + (s.lat < 0 ? 'S' : 'N') + ', ' +
                deg2(wrapLon(s.lng)) + (wrapLon(s.lng) < 0 ? 'W' : 'E') + '</b>';
    out += s.rangeKm !== null
      ? '<br><span class="k">slant range</span> <b>' +
          Math.round(s.rangeKm).toLocaleString() + ' km</b>' +
        '<br><span class="k">elevation there</span> <b>' + s.elevationDeg.toFixed(1) + '\u00b0</b>'
      : '<br><span class="warn">The centreline has passed the horizon \u2014 ' +
          'what is left of the patch is clipped at the limb.</span>';
    if (c.stare) {
      out += c.stareOk
        ? '<br><span class="k">holding on</span> <b>' + deg2(c.stare.lat) +
            (c.stare.lat < 0 ? 'S' : 'N') + ', ' + deg2(wrapLon(c.stare.lng)) +
            (wrapLon(c.stare.lng) < 0 ? 'W' : 'E') + '</b>'
        : '<br><span class="warn">The point it is holding has gone over the horizon.</span>';
    }
    return out;
  }

  var msgTimer = null;
  function coneMsg(text, good) {
    var el = $('sb-cone-msg');
    el.textContent = text || '';
    el.className = 'sb-cone-msg' + (text ? (good ? ' good' : ' bad') : '');
    clearTimeout(msgTimer);
    if (text) msgTimer = setTimeout(function () { coneMsg(''); }, 7000);
  }

  // Writing a number into a field the user is typing in would fight them for
  // the caret, so a focused field is left alone and catches up on blur.
  function putNum(id, v, dp) {
    var el = $(id);
    if (document.activeElement === el) return;
    el.value = v.toFixed(dp);
  }

  // The read-out is rebuilt as HTML, so a 60 Hz drag is throttled to ~10 Hz
  // with a trailing call \u2014 the figures the hand stops on are the ones that
  // matter, and they must not be the ones that get skipped.
  var coneLast = 0, coneWait = null;
  function coneValues() {
    var c = sel();
    if (!c) return;
    setSlider($('sb-cone-half'), c.half);
    setSlider($('sb-cone-tilt'), c.tilt);
    setSlider($('sb-cone-az'), c.az);
    putNum('sb-cone-half-n', c.half, 2);
    putNum('sb-cone-tilt-n', c.tilt, 2);
    putNum('sb-cone-az-n', c.az, 2);
    var box = $('sb-cone-stare');
    if (document.activeElement !== box) box.checked = !!c.stare;

    // Ahead of the throttle: this one is a line of text and a button's
    // enabled state, and a disabled "remove" that lags a tenth of a second
    // behind the click that filled it is a button that looks broken.
    swatheRead(c);

    var now = Date.now();
    if (now - coneLast < 100) {
      if (!coneWait) coneWait = setTimeout(function () { coneWait = null; coneValues(); }, 110);
      return;
    }
    coneLast = now;
    $('sb-cone-read').innerHTML = coneRead(c);
  }

  // What is painted, and whether the top band is still following the sliders.
  // Only the newest band is live; the ones under it keep the numbers they
  // were painted with, which is the whole point of being able to paint twice.
  function swatheRead(c) {
    var el = $('sb-swathe-read');
    if (!el) return;
    var n = window.SandboxCone.swatheCount(c);
    $('sb-cone-unpaint').disabled = !n;
    if (!n) { el.innerHTML = 'Nothing painted yet.'; return; }
    el.innerHTML = '<b>' + n + '</b> band' + (n === 1 ? '' : 's') + ' painted \u00b7 ' +
      '<span class="live">the newest follows the sliders</span>';
  }

  function conePanel() { coneStructure(); coneValues(); }

  function toggleCone(p) {
    if (coneOf(p.uid)) window.SandboxCone.drop(p.uid);
    else window.SandboxCone.add(p);
    renderPlaced();
    conePanel();
  }

  // The target fields, shared by "aim there" and the stare lock.
  function readTarget() {
    var la = parseFloat($('sb-cone-tlat').value), lo = parseFloat($('sb-cone-tlon').value);
    if (!isFinite(la) || !isFinite(lo) || la < -90 || la > 90 || lo < -180 || lo > 180) return null;
    return { lat: la, lng: lo };
  }

  function whyNot(sol) {
    if (sol.why === 'horizon') return 'That point is over the satellite\u2019s horizon right now.';
    if (sol.why === 'limit')   return 'That would lean the cone past 85\u00b0 off nadir.';
    return 'The cone could not be aimed there.';
  }

  function doAim(keepStaring) {
    var c = sel(), t = readTarget();
    if (!c) return;
    if (!t) { coneMsg('Give a latitude between \u221290 and 90 and a longitude between \u2212180 and 180.'); return; }
    var sol = keepStaring ? window.SandboxCone.setStare(c, t.lat, t.lng)
                          : window.SandboxCone.aimAt(c, t.lat, t.lng);
    if (!sol.ok) {
      $('sb-cone-stare').checked = !!c.stare;
      coneMsg(whyNot(sol));
      return;
    }
    conePanel();
    coneMsg((keepStaring ? 'Holding on ' : 'Aimed at ') + t.lat.toFixed(4) + ', ' + t.lng.toFixed(4) +
            ' \u2014 ' + c.tilt.toFixed(2) + '\u00b0 off nadir, bearing ' +
            String(Math.round(c.az) % 360).padStart(3, '0') + '\u00b0.', true);
  }

  function renderPlaced() {
    var ul = $('sb-placed');
    ul.innerHTML = '';
    $('sb-placed-empty').style.display = placed.length ? 'none' : '';
    $('sb-clear').disabled = !placed.length;
    placed.forEach(function (p) {
      var li = document.createElement('li');
      li.innerHTML = '<span class="dot" style="background:' + p.colour + '"></span>' +
                     '<span class="nm" title="' + esc(p.name) + '">' + esc(p.name) + '</span>' +
                     '<span class="pos">' + Math.round(p.alt).toLocaleString() + ' km</span>';
      p.posEl = li.querySelector('.pos');
      p.rowEl = li;

      var on = !!coneOf(p.uid);
      var cb = document.createElement('button');
      cb.type = 'button'; cb.className = 'cone' + (on ? ' on' : '');
      cb.textContent = '◢';
      cb.title = (on ? 'Take the sensor cone off ' : 'Put a sensor cone on ') + p.name;
      cb.addEventListener('click', function () { toggleCone(p); });
      li.appendChild(cb);

      var b = document.createElement('button');
      b.type = 'button'; b.textContent = '×'; b.title = 'Remove ' + p.name;
      b.addEventListener('click', function () { remove(p.uid); });
      li.appendChild(b);
      ul.appendChild(li);
    });
  }

  // Positions only — the orbit lines are fixed in the Earth-fixed frame for
  // one period and do not need re-sampling every second.
  function tick() {
    if (!placed.length || isFrozen()) return;    // frozen: nothing to advance
    var now = nowDate(), moved = false;
    for (var i = 0; i < placed.length; i++) {
      var p = placed[i], s = window.Argos.propagate(p.satrec, now);
      if (s && isFinite(s.lat) && isFinite(s.lon)) {
        p.lat = s.lat; p.lon = s.lon; p.alt = s.alt; moved = true;
      }
    }
    if (!moved) return;
    globe.objectsData(placed.slice());
    // The apex rides with the satellite, so the cone and its patch are rebuilt
    // from the new position — not translated from the old one.
    window.SandboxCone.sync(placed);
    coneValues();
    // Only the altitude figure changes each second.  Re-rendering the list
    // would rebuild every remove button a second at a time, under whatever
    // the pointer happens to be over.
    for (var j = 0; j < placed.length; j++) {
      if (placed[j].posEl) {
        placed[j].posEl.textContent = Math.round(placed[j].alt).toLocaleString() + ' km';
      }
    }
  }

  var flashTimer = null;
  function flash(msg) {
    var el = $('sb-count');
    el.innerHTML = '<span class="sb-warn">' + esc(msg) + '</span>';
    clearTimeout(flashTimer);
    flashTimer = setTimeout(function () {
      el.innerHTML = '<b>' + cat.length.toLocaleString() + '</b> objects indexed · ' +
                     'CelesTrak + Space-Track';
    }, 4200);
  }

  // ╔══════════════════════════════════════════════════════════════════════╗
  // ║  TLE-MAKER                                                           ║
  // ╚══════════════════════════════════════════════════════════════════════╝
  var MK = ['name', 'norad', 'class', 'elnum', 'dyr', 'dnum', 'dpc', 'eyr', 'eday',
            'inc', 'raan', 'ecc', 'argp', 'ma', 'mm', 'rev', 'bstar', 'ndot', 'nddot'];

  var PRESETS = {
    leo:     { inc: 53,    raan: 120, ecc: 0.0008,  argp: 90,  ma: 0,   mm: 15.18, bstar: 0.0001,  name: 'SANDBOX-LEO' },
    sso:     { inc: 97.75, raan: 20,  ecc: 0.001,   argp: 90,  ma: 0,   mm: 14.78, bstar: 0.00008, name: 'SANDBOX-SSO' },
    iss:     { inc: 51.64, raan: 120, ecc: 0.0005,  argp: 90,  ma: 0,   mm: 15.50, bstar: 0.0003,  name: 'SANDBOX-ISS' },
    meo:     { inc: 55,    raan: 60,  ecc: 0.001,   argp: 0,   ma: 0,   mm: 2.0057, bstar: 0,      name: 'SANDBOX-MEO' },
    geo:     { inc: 0.05,  raan: 95,  ecc: 0.0002,  argp: 0,   ma: 0,   mm: 1.00271, bstar: 0,     name: 'SANDBOX-GEO' },
    molniya: { inc: 63.4,  raan: 300, ecc: 0.72,    argp: 270, ma: 0,   mm: 2.0057, bstar: 0,      name: 'SANDBOX-MOLNIYA' }
  };

  function readFields() {
    return {
      name:  $('mk-name').value.trim() || 'SANDBOX',
      norad: ($('mk-norad').value.trim() || '99001').toUpperCase(),
      cls:   $('mk-class').value,
      elnum: Math.round(num($('mk-elnum'), 999)),
      dyr:   Math.round(num($('mk-dyr'), 26)),
      dnum:  Math.round(num($('mk-dnum'), 500)),
      dpc:   $('mk-dpc').value.trim(),
      eyr:   Math.round(num($('mk-eyr'), 26)),
      eday:  num($('mk-eday'), 1),
      inc:   num($('mk-inc'), 0),
      raan:  num($('mk-raan'), 0),
      ecc:   num($('mk-ecc'), 0),
      argp:  num($('mk-argp'), 0),
      ma:    num($('mk-ma'), 0),
      mm:    num($('mk-mm'), 15),
      rev:   Math.round(num($('mk-rev'), 1)),
      bstar: num($('mk-bstar'), 0),
      ndot:  num($('mk-ndot'), 0),
      nddot: num($('mk-nddot'), 0)
    };
  }

  // Everything the inputs cannot catch on their own.  `min`/`max` on a
  // number input is advisory — typing straight into it happily goes past
  // them — so the ranges are re-checked here, and a perigee inside the
  // Earth is called out because SGP4 will accept it and then produce
  // nonsense rather than an error.
  function validate(f) {
    var bad = [];
    if (!(f.inc >= 0 && f.inc <= 180))     bad.push('Inclination must be 0–180°.');
    if (!(f.raan >= 0 && f.raan <= 360))   bad.push('RAAN must be 0–360°.');
    if (!(f.ecc >= 0 && f.ecc < 1))        bad.push('Eccentricity must be 0 to under 1.');
    if (!(f.argp >= 0 && f.argp <= 360))   bad.push('Argument of perigee must be 0–360°.');
    if (!(f.ma >= 0 && f.ma <= 360))       bad.push('Mean anomaly must be 0–360°.');
    if (!(f.mm > 0.05 && f.mm <= 18))      bad.push('Mean motion must be 0.05–18 rev/day.');
    if (!(f.eday >= 1 && f.eday < 367))    bad.push('Epoch day must be 1–366.');
    if (!/^[0-9A-Z]{1,5}$/.test(f.norad))  bad.push('NORAD number must be 1–5 digits (or an Alpha-5 code).');

    var sh = shapeOf(f.mm, f.ecc);
    if (sh && sh.pe < 0) {
      bad.push('Perigee is ' + Math.round(Math.abs(sh.pe)).toLocaleString() +
               ' km below the surface — that mean motion and that eccentricity ' +
               'do not describe an orbit around the Earth.');
    } else if (sh && sh.pe < 90) {
      bad.push('Perigee is ' + Math.round(sh.pe) + ' km — inside the atmosphere, so SGP4 ' +
               'will return nonsense rather than refuse it.');
    }
    return bad;
  }

  function refreshMaker() {
    var f = readFields(), sh = shapeOf(f.mm, f.ecc), out = $('mk-out'), err = $('mk-err');

    if (sh) {
      $('sb-d-pe').textContent  = Math.round(sh.pe).toLocaleString() + ' km';
      $('sb-d-ap').textContent  = Math.round(sh.ap).toLocaleString() + ' km';
      $('sb-d-per').textContent = sh.T < 600 ? sh.T.toFixed(1) + ' min'
                                             : (sh.T / 60).toFixed(2) + ' h';
    } else {
      $('sb-d-pe').textContent = $('sb-d-ap').textContent = $('sb-d-per').textContent = '—';
    }

    var bad = validate(f);
    if (bad.length) {
      out.className = 'sb-tle-out bad';
      out.textContent = '(fix the fields below)';
      err.textContent = bad[0];
      $('mk-place').disabled = true;
      return null;
    }

    var lines = buildTLE(f);
    out.className = 'sb-tle-out';
    out.textContent = f.name + '\n' + lines[0] + '\n' + lines[1];
    // A line that is not 69 characters means a field overflowed its columns
    // and the propagator would silently read the wrong numbers.
    if (lines[0].length !== 69 || lines[1].length !== 69) {
      err.textContent = 'Internal: the generated lines are ' + lines[0].length + '/' +
                        lines[1].length + ' characters, not 69. Not safe to place.';
      $('mk-place').disabled = true;
      return null;
    }
    err.textContent = '';
    $('mk-place').disabled = false;
    return { name: f.name, lines: lines };
  }

  function nowEpoch() {
    var d = new Date();
    var start = Date.UTC(d.getUTCFullYear(), 0, 1);
    var day = (d.getTime() - start) / 86400000 + 1;
    $('mk-eyr').value = d.getUTCFullYear() % 100;
    $('mk-eday').value = day.toFixed(8);
    refreshMaker();
  }

  function applyPreset(k) {
    var p = PRESETS[k];
    if (!p) return;
    Object.keys(p).forEach(function (f) { $('mk-' + f).value = p[f]; });
    nowEpoch();                            // a preset is only useful "now"
  }

  // Dragging by the title bar.  Pointer events so a touch drag works too.
  function makeDraggable(panel, handle) {
    var ox = 0, oy = 0, active = false;
    handle.addEventListener('pointerdown', function (e) {
      if (e.target.closest('button')) return;
      var r = panel.getBoundingClientRect();
      // The panel may still be positioned by its CSS transform (the phone
      // rule centres it that way); pin it to real pixels before moving it.
      panel.style.transform = 'none';
      panel.style.left = r.left + 'px';
      panel.style.top = r.top + 'px';
      ox = e.clientX - r.left; oy = e.clientY - r.top;
      active = true;
      handle.classList.add('dragging');
      handle.setPointerCapture(e.pointerId);
    });
    handle.addEventListener('pointermove', function (e) {
      if (!active) return;
      var w = panel.offsetWidth, h = panel.offsetHeight;
      panel.style.left = clamp(e.clientX - ox, 4, window.innerWidth - w - 4) + 'px';
      panel.style.top  = clamp(e.clientY - oy, 4, window.innerHeight - 40) + 'px';
    });
    function stop(e) {
      if (!active) return;
      active = false;
      handle.classList.remove('dragging');
      try { handle.releasePointerCapture(e.pointerId); } catch (_) {}
    }
    handle.addEventListener('pointerup', stop);
    handle.addEventListener('pointercancel', stop);
  }

  // ╔══════════════════════════════════════════════════════════════════════╗
  // ║  WIRING                                                              ║
  // ╚══════════════════════════════════════════════════════════════════════╝
  var madeCount = 0;

  function boot() {
    initGlobe();

    // search
    var t = null;
    $('sb-q').addEventListener('input', function () {
      clearTimeout(t);
      t = setTimeout(function () {
        picked = null;
        hits = search($('sb-q').value);
        renderResults();
      }, 110);
    });
    $('sb-q').addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && picked) place(picked);
    });
    $('sb-place').addEventListener('click', function () { if (picked) place(picked); });

    // zoom control
    $('sb-zslider').addEventListener('input', function () {
      if (sliderBusy) return;
      goToLevel(parseFloat(this.value), 0);
    });
    $('sb-zin').addEventListener('click', function () { stepZoom(1); });
    $('sb-zout').addEventListener('click', function () { stepZoom(-1); });

    // go to a location
    $('sb-goto').addEventListener('click', gotoPlace);
    $('sb-here').addEventListener('click', readCentre);
    ['sb-lat', 'sb-lon'].forEach(function (id) {
      $(id).addEventListener('keydown', function (e) { if (e.key === 'Enter') gotoPlace(); });
      $(id).addEventListener('input', function () { this.classList.remove('bad'); });
    });
    $('sb-clear').addEventListener('click', function () { placed = []; redraw(); });

    // freeze
    $('sb-freeze').addEventListener('click', function () { setFrozen(!isFrozen()); });

    // sensor cones
    window.SandboxCone.init({
      globe: globe, controls: controls, container: $('globe'),
      globeR: GLOBE_R, earthKm: EARTH_KM,
      lookup: function (uid) {
        for (var i = 0; i < placed.length; i++) if (placed[i].uid === uid) return placed[i];
        return null;
      },
      // The drag is the module's; the panel has to follow it rather than lead.
      // It can drop a stare lock, so the chips are rebuilt too.
      onChange: function () { conePanel(); }
    });

    var FIELDS = [['half', 0.5, 80], ['tilt', 0, 85], ['az', 0, 360]];

    FIELDS.forEach(function (f) {
      var name = f[0], lo = f[1], hi = f[2];
      var slider = $('sb-cone-' + name), box = $('sb-cone-' + name + '-n');

      slider.addEventListener('input', function () {
        window.SandboxCone.set(sel(), name, parseFloat(this.value));
        conePanel();
      });

      // Typing commits on Enter or on leaving the field, never per keystroke:
      // "4" on the way to "45" would otherwise snap the cone to 4 degrees.
      var commit = function () {
        var v = parseFloat(box.value);
        if (!isFinite(v)) { coneValues(); return; }
        window.SandboxCone.set(sel(), name, Math.min(hi, Math.max(lo, v)));
        conePanel();
      };
      box.addEventListener('change', commit);
      box.addEventListener('keydown', function (e) { if (e.key === 'Enter') { commit(); box.blur(); } });

      box.closest('.sb-cone-f').querySelectorAll('.sb-num button').forEach(function (b) {
        b.addEventListener('click', function () {
          var c = sel();
          if (!c) return;
          var step = b.classList.contains('up') ? nudge : -nudge;
          // Bearing wraps; the other two stop at their ends.
          var v = name === 'az' ? c.az + step : Math.min(hi, Math.max(lo, c[name] + step));
          window.SandboxCone.set(c, name, v);
          conePanel();
        });
      });
    });

    $('sb-cone-step').addEventListener('click', function (e) {
      var b = e.target.closest('button[data-step]');
      if (!b) return;
      nudge = parseFloat(b.dataset.step);
      [...this.querySelectorAll('button')].forEach(function (x) { x.classList.toggle('on', x === b); });
      // The number fields' own arrow keys should move by the same amount.
      ['half', 'tilt', 'az'].forEach(function (n) { $('sb-cone-' + n + '-n').step = nudge; });
    });

    $('sb-cone-fit').addEventListener('click', function () {
      var c = sel(), want = parseFloat($('sb-cone-swath').value);
      if (!c) return;
      if (!(want > 0)) { coneMsg('Give the width you want the patch to be, in kilometres.'); return; }
      var r = window.SandboxCone.fitSpan(c, want);
      conePanel();
      if (!r) { coneMsg('That cone could not be fitted.'); return; }
      if (r.hit === 'max') {
        coneMsg('Even at 80\u00b0 the patch only reaches ' + Math.round(r.got).toLocaleString() +
                ' km across from this altitude.');
      } else if (r.hit === 'min') {
        coneMsg('Even at 0.5\u00b0 the patch is ' + Math.round(r.got).toLocaleString() + ' km across.');
      } else {
        coneMsg(Math.round(r.got).toLocaleString() + ' km across at ' + r.half.toFixed(3) +
                '\u00b0 half-angle.', true);
      }
    });

    $('sb-cone-aim').addEventListener('click', function () { doAim($('sb-cone-stare').checked); });
    $('sb-cone-stare').addEventListener('change', function () {
      var c = sel();
      if (!c) return;
      if (!this.checked) { window.SandboxCone.clearStare(c); conePanel(); coneMsg('Lock released.', true); return; }
      doAim(true);
    });

    $('sb-cone-centre').addEventListener('click', function () {
      var pov = globe.pointOfView();
      $('sb-cone-tlat').value = pov.lat.toFixed(4);
      $('sb-cone-tlon').value = wrapLon(pov.lng).toFixed(4);
      coneMsg('Took the point under the crosshair. Press \u201caim there\u201d to use it.', true);
    });

    // Paint lays the band down at the clock the page is showing, which is the
    // frozen instant when FREEZE is on - so a swathe painted while frozen is
    // the one belonging to the moment being studied, not to wall-clock now.
    $('sb-cone-paint').addEventListener('click', function () {
      var c = sel();
      if (!c) return;
      var r = window.SandboxCone.paintSwathe(c, nowDate().getTime());
      conePanel();
      if (!r.ok) {
        coneMsg(r.why === 'nothing'
          ? 'Nothing to paint \u2014 the sensor reaches no ground along this orbit.'
          : 'That satellite is no longer on the globe.', false);
        return;
      }
      coneMsg('Painted the swathe for one revolution \u2014 ' +
              Math.round(r.spanMin) + ' minutes of track. Move the sliders and it redraws.', true);
    });

    $('sb-cone-unpaint').addEventListener('click', function () {
      var c = sel();
      if (!c) return;
      var n = window.SandboxCone.clearSwathes(c);
      conePanel();
      coneMsg(n ? 'Took off ' + n + ' painted band' + (n === 1 ? '' : 's') + '.'
                : 'There was nothing painted on this one.', !!n);
    });

    $('sb-cone-nadir').addEventListener('click', function () {
      var c = sel();
      if (!c) return;
      window.SandboxCone.clearStare(c);
      window.SandboxCone.set(c, 'tilt', 0);
      conePanel();
    });

    $('sb-cone-copy').addEventListener('click', function () {
      var c = sel();
      if (!c) return;
      var list = window.SandboxCone.list(), n = 0;
      list.forEach(function (k) { if (k !== c) { window.SandboxCone.set(k, 'half', c.half); n++; } });
      conePanel();
      coneMsg(n ? 'Gave ' + n + ' other cone' + (n === 1 ? '' : 's') + ' a ' + c.half.toFixed(2) +
                  '\u00b0 half-angle.' : 'This is the only cone on the globe.', !!n);
    });

    $('sb-cone-off').addEventListener('click', function () {
      var c = sel();
      if (!c) return;
      window.SandboxCone.drop(c.uid);
      renderPlaced();
      conePanel();
    });

    conePanel();
    renderClock();

    // TLE-Maker
    var maker = $('sb-maker');
    $('sb-open-maker').addEventListener('click', function () {
      maker.classList.add('open');
      refreshMaker();
    });
    $('sb-mk-close').addEventListener('click', function () { maker.classList.remove('open'); });
    makeDraggable(maker, $('sb-mk-head'));

    MK.forEach(function (f) {
      var el = $('mk-' + f);
      if (el) el.addEventListener('input', refreshMaker);
    });
    $('mk-class').addEventListener('change', refreshMaker);
    $('mk-now').addEventListener('click', nowEpoch);
    $('sb-presets').addEventListener('click', function (e) {
      var b = e.target.closest('button[data-preset]');
      if (b) applyPreset(b.dataset.preset);
    });

    $('mk-copy').addEventListener('click', function () {
      var r = refreshMaker();
      if (!r) return;
      navigator.clipboard.writeText(r.name + '\n' + r.lines[0] + '\n' + r.lines[1])
        .then(function () { $('mk-err').textContent = 'Copied.'; })
        .catch(function () { $('mk-err').textContent = 'The browser refused clipboard access.'; });
    });

    $('mk-place').addEventListener('click', function () {
      var r = refreshMaker();
      if (!r) return;
      // A made-up object needs a key of its own: two hypotheticals may well
      // share a catalogue number, and the real catalogue may already hold it.
      var ok = place({
        uid: 'mk' + (++madeCount), name: r.name, norad: '—',
        src: 'TLE-Maker', synthetic: true, l1: r.lines[0], l2: r.lines[1]
      });
      if (ok) $('mk-err').textContent = 'Placed. Change a field and place it again to compare.';
    });

    // epoch defaults to this moment, so the first thing placed is where it
    // would actually be rather than wherever 1 January was
    nowEpoch();

    setInterval(tick, TICK_MS);
    loadCatalogue();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }

  // Read-only test handle, in the idiom the other pages use.
  window.__sb = {
    cat: function () { return cat; },
    placed: function () { return placed; },
    cones: function () { return window.SandboxCone.list(); },
    frozen: isFrozen,
    freeze: function (on) { setFrozen(!!on); return isFrozen(); },
    frozenAt: function () { return frozenAt; },
    cone: function (uid) { return window.SandboxCone.find(uid); },
    addCone: function (uid) {
      for (var i = 0; i < placed.length; i++) {
        if (placed[i].uid === uid) { var c = window.SandboxCone.add(placed[i]); conePanel(); return c; }
      }
      return null;
    },
    setCone: function (uid, field, v) {
      var c = window.SandboxCone.find(uid);
      if (c) { window.SandboxCone.set(c, field, v); coneValues(); }
      return c;
    },
    search: search,
    buildTLE: buildTLE,
    checksum: checksum,
    expField: expField,
    ndotField: ndotField,
    shapeOf: shapeOf,
    zoomForAlt: zoomForAlt,
    levels: LEVELS,
    pov: function () { return globe && globe.pointOfView(); },
    // A harness cannot wheel-scroll 17 levels of zoom, so it sets the camera
    // and then asks for the tile pass by hand (the controls' own change
    // event does not fire for a programmatic move with no transition).
    setPov: function (v) { globe.pointOfView(v, 0); onView(); return globe.pointOfView(); },
    tiles: function () { return globe && globe.tilesData(); },
    tileCache: function () { return Object.keys(tiles).length; },
    sweepTileGeometries: sweepTileGeometries,
    camera: function () { return globe && globe.camera(); },
    scene: function () { return globe && globe.scene(); },
    globe: function () { return globe; },
    place: place,
    goToLevel: goToLevel,
    stepZoom: stepZoom,
    levelForAlt: levelForAlt,
    altForLevel: altForLevel,
    gotoPlace: gotoPlace,
    readCentre: readCentre,
    wrapLon: wrapLon,
    fitGlobe: function () { fitGlobe(); return $('globe').getBoundingClientRect(); },
    readFields: readFields,
    refreshMaker: refreshMaker
  };
})();

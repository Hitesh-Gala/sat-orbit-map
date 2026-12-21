// launch-map.js — a world globe of launch sites, agency HQs, GNSS ground
// stations, observatories, ICBM ranges and more.  A main globe (realistic /
// political) plus a right-side launcher of ~11 pop-up globe STYLES (textured
// and data-driven), each re-plotting the same site data.
(function () {
  'use strict';

  var IMG = 'https://unpkg.com/three-globe@2.31.1/example/img/';
  var BLUE = IMG + 'earth-blue-marble.jpg';
  var TOPO = IMG + 'earth-topology.png';
  var NIGHT = IMG + 'night-sky.png';
  var DARK = IMG + 'earth-dark.jpg';
  var WATER = IMG + 'earth-water.png';
  var G = 'data/globes/';

  var CAT = {
    launch:      { label: 'Launch site',            color: '#ff7a3c', icon: '🚀' },
    agency:      { label: 'Space agency HQ',        color: '#67c8ff', icon: '🏛' },
    training:    { label: 'Astronaut training',     color: '#ff6f9c', icon: '🧑‍🚀' },
    ground:      { label: 'Ground station',         color: '#ffcf5c', icon: '📡' },
    facility:    { label: 'Mission control / R&D',  color: '#4a90e2', icon: '🏢' },
    gnss:        { label: 'GNSS ground station',    color: '#58d68d', icon: '🛰' },
    observatory: { label: 'Observatory',            color: '#c9a0ff', icon: '🔭' },
    icbm:        { label: 'ICBM / missile test',    color: '#ff4d4d', icon: '⚠️' },
  };
  var ORDER = ['launch', 'ground', 'agency', 'training', 'facility', 'gnss', 'observatory', 'icbm'];
  var PAL = ['#2e4a6b', '#3a5a54', '#5a4a6b', '#6b5a3a', '#3a6b5a', '#6b3a4a', '#43536b', '#5a6b3a'];

  // Pop-up globe styles. `layer` selects a data-driven look; otherwise textured.
  var STYLES = [
    { key: 'blue', icon: '🌍', name: 'Blue Marble', desc: 'Realistic satellite view + terrain relief', img: BLUE, bump: TOPO, bg: NIGHT, atmo: '#5aa9ff' },
    { key: 'night', icon: '🌃', name: 'Night lights', desc: 'City lights of the human world', img: G + 'globe-night.jpg', bg: NIGHT, atmo: '#3a6bd0' },
    { key: 'relief', icon: '⛰️', name: 'Topographic relief', desc: 'SRTM shaded elevation of the land', img: G + 'globe-elevation.jpg', bg: '#000000', atmo: null },
    { key: 'ocean', icon: '🌊', name: 'Land & ocean', desc: 'Simplified blue-planet mask', img: WATER, bg: '#04101c', atmo: '#4aa3ff' },
    { key: 'political', icon: '🏛️', name: 'Political', desc: 'Countries in colour · hover for names', img: DARK, bg: '#020610', layer: 'political', atmo: null },
    { key: 'choropleth', icon: '📊', name: 'Launch sites by country', desc: 'Countries shaded by number of launch sites', img: DARK, bg: '#020610', layer: 'choropleth', atmo: null },
  ];

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  var fmt = function (n) { return Number(n).toLocaleString('en-US'); };
  function polyName(f) { return (f.properties && (f.properties.NAME || f.properties.name || f.properties.ADMIN)) || ''; }
  function fillColor(f) {
    var n = polyName(f), h = 0;
    for (var i = 0; i < n.length; i++) h = (h * 31 + n.charCodeAt(i)) >>> 0;
    return PAL[h % PAL.length];
  }

  function row(k, v) { return '<span class="k">' + k + '</span><span class="v">' + v + '</span>'; }
  function tip(d) {
    var t = CAT[d.t] || CAT.facility, rows = [];
    rows.push(row('Altitude', d.el != null ? fmt(d.el) + ' m' : '—'));
    if (d.ar != null) rows.push(row('Area', fmt(d.ar) + ' km²'));
    // Ground stations carry the two facts that decide what a site can work with.
    if (d.ant) rows.push(row('Antennas', esc(d.ant)));
    if (d.bd) rows.push(row('Bands', esc(d.bd)));
    // The figure is The Space Devs' catalogued count for that location, not an
    // all-time total - the old suborbital ranges flew far more than it shows.
    if (d.t === 'launch' && d.la != null) rows.push(row('Launches', fmt(d.la) + ' <span style="color:#7d93ab">(Launch Library)</span>'));
    if (d.t === 'icbm' && d.la != null) rows.push(row('Test launches', '≈ ' + fmt(d.la)));
    if (d.est) rows.push(row('Established', d.est));
    if (d.op) rows.push(row('Operator', esc(d.op)));
    return '<div class="lm-tip">' +
      // the pad as the Launch Library API has it, linked from their servers
      (d.img ? '<img class="lm-shot" src="' + esc(d.img) + '" alt="" loading="lazy" onerror="this.remove()">' : '') +
      '<div class="name">' + esc(d.n) + '</div>' +
      '<div class="type" style="color:' + t.color + '">' + t.icon + ' ' + t.label + ' · ' + esc(d.cty) + '</div>' +
      '<div class="rows">' + rows.join('') + '</div>' +
      // What the place actually does, and what else is on the site.
      (d.fn ? '<div class="fn">' + esc(d.fn) + '</div>' : '') +
      (d.nb ? '<div class="note">' + esc(d.nb) + '</div>' : '') +
      (d.co ? '<div class="co"><b>Shares the site with</b> ' + esc(d.co) + '</div>' : '') +
      (d.img && d.imgCredit ? '<div class="cred">📷 ' + esc(d.imgCredit) + '</div>' : '') +
    '</div>';
  }

  // Arrow marker — a slim shaft with a head that points down at the site.
  //
  // This replaced a solid cone 1.64 units across. On a globe of radius 100
  // that is 105 km wide, which is simply bigger than the thing it marks: the
  // two Lucknow sites are 6.9 km apart and drew as one lump. The arrow is
  // 0.60 units across the head, and because the head tapers to a point at the
  // surface the position it claims is a point rather than a blob.
  //
  // Built once and shared. 274 markers each holding their own geometry and
  // material is 548 GPU objects that never change; cloning a mesh reuses both.
  // Measured rather than guessed: at 0.30 the head drew 2 px across at the
  // opening view, which is too small to tell two fanned arrows apart - the
  // splay was there and could not be seen. 0.42 puts it near 3 px far out
  // and ~19 px (2% of the viewport) at the deepest zoom, which is visible
  // without sitting on the site. The old cone was 105 km wide and drew 5.5 px
  // there, so this is still well under half of what was called ungainly.
  // A head is read as bulky by its ASPECT, not its length: at radius 0.42 over
  // a height of 1.15 the cone was wider than half its length and sat on the
  // site like a blob. Narrowing it and lengthening it at the same time keeps
  // the mark just as easy to see while turning it into a dart - 0.30 over
  // 1.55 is 2.6 : 1 where the old one was 1.4 : 1 - so it reads as something
  // pointing at the place rather than something covering it.
  var ARROW_HEAD_R = 0.30, ARROW_HEAD_H = 1.55;
  var ARM_LEN = 3.50;                       // tip to the end of the shaft
  var _geoHead = null, _geoShaft = null, _geoHit = null, _geoTint = null, _mats = {};

  function arrowGeometry() {
    if (_geoHead) return;
    // ConeGeometry points at +Y. The marker's +Y is radially outward, so the
    // head is flipped to aim back down at the ground and lifted until its tip
    // sits exactly on the surface - the tip is the marker's actual position.
    _geoHead = new THREE.ConeGeometry(ARROW_HEAD_R, ARROW_HEAD_H, 14);
    _geoHead.rotateX(Math.PI);
    _geoHead.translate(0, ARROW_HEAD_H / 2, 0);
    // The shaft is what makes a fanned cluster legible: the head of a leaning
    // arrow barely moves (it sits at the tip end, which is the pivot), so it
    // is the length of the shaft that turns a lean into a visible direction.
    _geoShaft = new THREE.CylinderGeometry(0.055, 0.055, 1.95, 8);
    _geoShaft.translate(0, ARROW_HEAD_H + 0.975, 0);
    _geoHit = new THREE.SphereGeometry(1, 10, 7);
    // A unit disc lying in the ground plane: CircleGeometry is built in XY
    // with its normal along +Z, so it is tipped onto its back to put the
    // normal along +Y, which is what the site's own quaternion then maps to
    // the local vertical.
    _geoTint = new THREE.CircleGeometry(1, 44);
    _geoTint.rotateX(-Math.PI / 2);
  }

  // The marker is a few pixels across, and a few pixels is not a target a
  // hand can hit - which is why hovering a site to read what it does was
  // mostly luck. Every marker therefore carries an invisible sphere that is
  // held at a constant HIT_PX on screen whatever the zoom, so the thing you
  // aim at stays the same size even as the arrow shrinks. It writes no
  // colour and no depth, so it can never be seen and can never occlude;
  // the raycaster does not care about either, which is the whole trick.
  var HIT_PX = 26;
  var _hitMat = null;
  function hitMaterial() {
    if (!_hitMat) _hitMat = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false });
    return _hitMat;
  }

  function arrowMaterial(col) {
    if (!_mats[col]) {
      _mats[col] = new THREE.MeshLambertMaterial({
        color: col, emissive: col, emissiveIntensity: 0.45
      });
    }
    return _mats[col];
  }

  // The marker used to be a fixed size in world units, so it grew with the
  // globe: the gap between two sites and the markers covering them enlarged
  // together and zooming in never parted them. Scaling by camera distance is
  // what makes a zoom useful. The exponent is the whole point - at 1.0 the
  // marker would hold an exactly constant pixel size, which leaves a far view
  // as cluttered as before, and at 0 it is the old behaviour. 0.65 sits
  // between: markers shrink in world terms as you close in, while a distant
  // globe still reads as a globe with dots on it rather than a sphere of pins.
  var SIZE_REF = 240;      // camera-to-surface distance at the default view
  // The exponent decides what happens to the marker ON SCREEN as you close
  // in. Apparent size goes as dist^(SIZE_POW - 1), so below 1.0 the marker
  // GROWS across the view as you zoom: at 0.65 the arrowhead went from 0.3%
  // of the viewport at the default view to 7.6% at the deepest zoom, sitting
  // on top of the place it was supposed to be pointing at. Above 1.0 it
  // shrinks away to nothing instead. 0.80 leaves a marker that is still
  // clearly there at depth - roughly 2% of the view - while the ground under
  // it opens up. The ramp pivots on SIZE_REF, so whatever the exponent, the
  // default view is unchanged.
  var SIZE_POW = 0.80;
  // The floor decides how far a zoom can pull two markers apart. At 0.12 the
  // head is ~2.3 km across, which parts the two Lucknow sites; the old 52 km
  // cone needed them 105 km apart. Lower still buys nothing - 69 pairs sit at
  // literally the same coordinates and no scaling can part those.
  // The floor has to clear the deepest zoom, not just the middle of the
  // range. At level 16 the camera is ~1.07 km up and about a kilometre of
  // ground is in view, so a floor of 0.12 - a 4.6 km arrowhead - does not
  // merely look large, it covers the whole screen and hides the thing it is
  // marking. DIST_MIN is the matching half of it: clamping dist at 1 unit
  // (64 km) stopped the formula shrinking anything below that altitude, so
  // the floor was doing all the work for the last four levels.
  // The floor has to sit below whatever the formula asks for at the closest
  // the camera can get, or it quietly takes over and undoes the exponent:
  // at 0.0015 the last few levels were all floor, which is the behaviour
  // the exponent was changed to fix.
  var SIZE_MIN = 0.0002, SIZE_MAX = 1.45;
  var DIST_MIN = 0.01;
  var _wp = new THREE.Vector3();

  // ── which way is up, and which way does this one lean ──────────────────
  // globe.gl is told objectFacesSurface(false), so it positions the marker
  // group and leaves its orientation alone - the group's axes stay the
  // WORLD's. An arrow built along +Y therefore pointed at the north pole
  // from wherever it stood: 270 of the 274 markers were more than 20 degrees
  // off their own local vertical, the median was 59 degrees and the worst
  // was 168, which is upside down through the planet. The old cone was 105 km
  // wide and hid it; a thin arrow cannot. Worse, two neighbours came out as
  // two PARALLEL strokes lying across the ground rather than two pins
  // standing at two points, which is most of why they read as one marker.
  //
  // So each marker's orientation is set here rather than left to globe.gl.
  // It goes on the MESHES, not the group, for the same reason the scale
  // does: the group's transform belongs to globe.gl.
  var UP_Y = new THREE.Vector3(0, 1, 0);
  var _r = new THREE.Vector3(), _t1 = new THREE.Vector3(), _t2 = new THREE.Vector3();
  var _lean = new THREE.Vector3(), _axis = new THREE.Vector3();
  var _qUp = new THREE.Quaternion(), _qFan = new THREE.Quaternion();

  // Returns the whole local frame, because three different parts of the
  // marker want different pieces of it: the arrow wants the leaning
  // quaternion, the ground tint wants the upright one (a tint that leaned
  // with its arrow would not be lying on the ground), and the hit sphere
  // wants the direction the arrow actually points so it can sit on it.
  function orientationFor(d) {
    var c = globe.getCoords(d.lat, d.lon, 0);
    _r.set(c.x, c.y, c.z).normalize();
    _qUp.setFromUnitVectors(UP_Y, _r);            // stand it on its own site
    var up = _qUp.clone(), rad = _r.clone();
    if (!d._tilt) return { lean: up, up: up, axis: rad.clone(), radial: rad };

    // A tangent frame at the site. Which one is east and which north does
    // not matter - the fan only needs the members of a cluster to lean in
    // DIFFERENT directions, consistently.
    _t1.crossVectors(UP_Y, _r);
    if (_t1.lengthSq() < 1e-8) _t1.set(1, 0, 0);  // at the poles, pick any
    _t1.normalize();
    _t2.crossVectors(_r, _t1).normalize();
    _lean.copy(_t2).multiplyScalar(Math.cos(d._az))
         .addScaledVector(_t1, Math.sin(d._az)).normalize();
    _axis.crossVectors(_r, _lean).normalize();
    _qFan.setFromAxisAngle(_axis, d._tilt);
    var lean = _qFan.multiply(_qUp).clone();
    return { lean: lean, up: up, axis: UP_Y.clone().applyQuaternion(lean), radial: rad };
  }

  // Markers that sit within FAN_KM of each other are drawn leaning apart,
  // each on its own bearing, so a cluster reads as several places rather
  // than one. The tip does not move - the rotation is about the marker's
  // own tip, which IS the site - so nothing is displaced to achieve it and
  // the hover target stays over the real coordinates. This is the honest
  // version of the old "~2 km nudge", which moved the data to fix a drawing
  // problem and was far too small to work anyway.
  //
  // 60 km because that is about what the arrowhead spans at the default
  // view: closer than that and two markers genuinely overlap on screen.
  var FAN_KM = 60, FAN_TILT = 0.70;   // ~40 degrees

  // The ground tint: when it starts, when it is fully up, how strong it ever
  // gets, how much of the viewport it spans and how far it floats above the
  // surface. TINT_MAX is deliberately low - it is there to say "here", not to
  // colour the ground, and anything heavier fights the imagery underneath it.
  var TINT_ON = 10, TINT_FULL = 11.6, TINT_MAX = 0.17;
  var TINT_FRAC = 0.13, TINT_LIFT = 0.005;   // 0.005 units = 318 m

  function assignFans(list) {
    var i, j, n = list.length, parent = [];
    for (i = 0; i < n; i++) { parent.push(i); list[i]._az = 0; list[i]._tilt = 0; }
    function find(x) { while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; }
    var dLat = FAN_KM / 111.0;
    for (i = 0; i < n; i++) {
      for (j = i + 1; j < n; j++) {
        if (Math.abs(list[i].lat - list[j].lat) > dLat) continue;
        if (haversine(list[i], list[j]) > FAN_KM) continue;
        var a = find(i), b = find(j);
        if (a !== b) parent[a] = b;
      }
    }
    var cl = {};
    for (i = 0; i < n; i++) {
      var k = find(i);
      (cl[k] || (cl[k] = [])).push(i);
    }
    var fanned = 0, clusters = 0;
    Object.keys(cl).forEach(function (k) {
      var m = cl[k];
      if (m.length < 2) return;
      clusters++;
      // Sorting by name keeps the assignment stable across reloads, so a
      // given station always leans the same way and the picture does not
      // reshuffle itself between visits.
      m.sort(function (x, y) { return list[x].n < list[y].n ? -1 : 1; });
      for (i = 0; i < m.length; i++) {
        list[m[i]]._az = (i / m.length) * Math.PI * 2;
        list[m[i]]._tilt = FAN_TILT;
        fanned++;
      }
    });
    return { clusters: clusters, fanned: fanned };
  }

  function haversine(a, b) {
    var R = 6371, p1 = a.lat * Math.PI / 180, p2 = b.lat * Math.PI / 180;
    var dp = p2 - p1, dl = (b.lon - a.lon) * Math.PI / 180;
    var x = Math.sin(dp / 2) * Math.sin(dp / 2) +
            Math.cos(p1) * Math.cos(p2) * Math.sin(dl / 2) * Math.sin(dl / 2);
    return 2 * R * Math.asin(Math.min(1, Math.sqrt(x)));
  }

  function coneMesh(d) {
    arrowGeometry();
    var col = (CAT[d.t] || CAT.facility).color;
    var mat = arrowMaterial(col);
    var g = new THREE.Group();
    var head = new THREE.Mesh(_geoHead, mat);
    var shaft = new THREE.Mesh(_geoShaft, mat);
    g.add(head);
    g.add(shaft);

    var fr = orientationFor(d);
    head.quaternion.copy(fr.lean);
    shaft.quaternion.copy(fr.lean);

    // The target the pointer actually has to find. It rides at the middle of
    // the arrow rather than on the site, so that in a fanned cluster each
    // member's target leans away with its own shaft and the neighbours stay
    // separately reachable - aiming at the arrow you can see is what picks it.
    var hit = new THREE.Mesh(_geoHit, hitMaterial());
    g.add(hit);

    // The ground tint. Past TINT_ON it lights the patch the marker is
    // pointing at, which is what keeps the place findable once the arrow is
    // too small and too close to the camera to do the job on its own. It is
    // lifted TINT_LIFT above the surface because the Esri imagery tiles sit
    // at 0.00002 earth radii (127 m) and a patch at ground level is UNDER
    // them; polygonOffset settles the remaining z-fighting.
    var tint = new THREE.Mesh(_geoTint, new THREE.MeshBasicMaterial({
      color: col, transparent: true, opacity: 0, depthWrite: false,
      side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4
    }));
    tint.quaternion.copy(fr.up);
    tint.position.copy(fr.radial).multiplyScalar(TINT_LIFT);
    g.add(tint);

    // The handler goes on the MESHES, not on the group. three.js calls
    // onBeforeRender only on renderable objects, and a Group is a transform
    // that is never drawn - hung on the group it simply never fires, and
    // every marker silently stays at scale 1. Scaling each mesh works out
    // the same, because both geometries are built about the group's origin,
    // which is the arrow's tip: scaling them scales the arrow about the
    // point it is marking rather than about its middle.
    function sizeTo(mesh) {
      mesh.onBeforeRender = function (renderer, scene, camera) {
        var dist = camera.position.distanceTo(g.getWorldPosition(_wp));
        var k = Math.pow(Math.max(dist, DIST_MIN) / SIZE_REF, SIZE_POW);
        if (k < SIZE_MIN) k = SIZE_MIN; else if (k > SIZE_MAX) k = SIZE_MAX;
        // The search's pick is lifted out of its neighbours rather than
        // merely recoloured: on a crowded globe a colour change is invisible
        // until you have already found the thing it is marking.
        if (d === picked) {
          k *= 1.85;
          mesh.material = pulseMaterial(col);
        } else if (mesh.material !== mat) {
          mesh.material = mat;
        }
        mesh.scale.setScalar(k);

        // Both extras hang off the head's handler rather than carrying their
        // own. They need the same distance, and driving them from one place
        // means they can never disagree about which frame they are in.
        if (mesh !== head) return;
        var h = (renderer.domElement && renderer.domElement.clientHeight) || 600;
        var tan = Math.tan(camera.fov * Math.PI / 360);

        // Constant on screen: the world size subtending p pixels of a viewport
        // h pixels tall, at this distance, is p * 2 * tan(fov/2) * dist / h.
        var arm = ARM_LEN * k;
        var rHit = HIT_PX * tan * dist / h;       // radius, so no factor of 2
        if (rHit < arm * 0.5) rHit = arm * 0.5;   // never smaller than the arrow
        hit.scale.setScalar(rHit);
        hit.position.copy(fr.axis).multiplyScalar(arm * 0.45);

        // The tint fades in over a level and a half rather than switching on,
        // because a patch of light appearing whole under the cursor reads as
        // a fault. Scale 0 rather than visible=false: an invisible mesh stops
        // running onBeforeRender, so it could never turn itself back on - and
        // at zero scale its bounding sphere is a point, so it also drops out
        // of the raycast, which is what keeps it from catching the pointer
        // while it is not there to be seen.
        var altKm = dist * (EARTH_KM / GLOBE_R);
        var lvl = Math.log2(ALT_MAX_KM / Math.max(altKm, 0.2));
        var f = (lvl - TINT_ON) / (TINT_FULL - TINT_ON);
        f = f < 0 ? 0 : f > 1 ? 1 : f;
        tint.material.opacity = TINT_MAX * f;
        tint.scale.setScalar(f > 0 ? TINT_FRAC * tan * dist : 0);
      };
    }
    sizeTo(head);
    sizeTo(shaft);
    return g;
  }

  // One material, handed to whichever marker is currently picked - only ever
  // one at a time. The pulse cannot go on the shared per-colour material,
  // because every marker of that colour would pulse along with it.
  var _pulseMat = null;
  function pulseMaterial(col) {
    if (!_pulseMat) {
      _pulseMat = new THREE.MeshLambertMaterial({ color: col, emissive: col });
    }
    _pulseMat.color.set(col);
    _pulseMat.emissive.set(col);
    _pulseMat.emissiveIntensity = 0.75 + 0.45 * Math.sin(Date.now() / 260);
    return _pulseMat;
  }

  // --- point-in-polygon (for the choropleth) --------------------------------
  function pointInRing(x, y, ring) {
    var inside = false;
    for (var i = 0, j = ring.length - 1; i < ring.length; j = i++) {
      var xi = ring[i][0], yi = ring[i][1], xj = ring[j][0], yj = ring[j][1];
      if (((yi > y) !== (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi)) inside = !inside;
    }
    return inside;
  }
  function pointInFeature(lon, lat, f) {
    var g = f.geometry; if (!g) return false;
    var polys = g.type === 'Polygon' ? [g.coordinates] : g.type === 'MultiPolygon' ? g.coordinates : [];
    for (var p = 0; p < polys.length; p++) if (pointInRing(lon, lat, polys[p][0])) return true;
    return false;
  }
  var choroMax = 1;
  function computeChoropleth() {
    sites.filter(function (s) { return s.t === 'launch'; }).forEach(function (s) {
      for (var i = 0; i < countries.features.length; i++) {
        if (pointInFeature(s.lon, s.lat, countries.features[i])) {
          countries.features[i].__lc = (countries.features[i].__lc || 0) + 1; break;
        }
      }
    });
    countries.features.forEach(function (f) { if (f.__lc > choroMax) choroMax = f.__lc; });
  }
  function choroColor(f) {
    var n = f.__lc || 0; if (!n) return 'rgba(38,52,72,0.72)';
    var t = Math.min(1, n / Math.max(3, choroMax));
    return 'rgba(' + Math.round(120 + 135 * t) + ',' + Math.round(150 - 60 * t) + ',' + Math.round(70 - 30 * t) + ',0.92)';
  }
  function choroLabel(f) {
    var n = f.__lc || 0;
    return '<div class="lm-country">' + esc(polyName(f)) + ' — <b>' + n + '</b> launch site' + (n === 1 ? '' : 's') + '</div>';
  }
  function hexColor(d) {
    var w = d.sumWeight || 1, t = Math.min(1, w / 6);
    return 'rgba(' + Math.round(90 + 165 * t) + ',' + Math.round(205 - 130 * t) + ',' + Math.round(190 - 130 * t) + ',0.85)';
  }

  // --- state ----------------------------------------------------------------
  // Zoom levels. These are deliberately the SANDBOX's numbers - camera range
  // 100.0168 to 1200 units, 17 levels each halving the eye height from about
  // 70,000 km - so that "level 6" means the same thing on both pages. The
  // globe already reached 64 km before any of this; what it could not do was
  // show anything there, because one Blue Marble texture has no more detail
  // to give. NazarTiles swaps in Esri imagery below ~1200 km, which is what
  // makes closing in on two stations 7 km apart worth doing.
  var EARTH_KM = 6371, GLOBE_R = 100;
  var D_MIN = 100.0168, D_MAX = 1200;
  var ALT_MAX_KM = (D_MAX - GLOBE_R) * (EARTH_KM / GLOBE_R);   // ~70,080
  var LEVELS = 17;

  var globe, gGlobe, gModal, gContainer, tiles = null;
  var countries = { features: [] }, sites = [], political = false;
  var active = {}; ORDER.forEach(function (k) { active[k] = true; });
  var picked = null;   // the site the search is pointing at, if any
  function visible() { return sites.filter(function (d) { return active[d.t]; }); }

  function setStyleMain(mode) {
    political = mode === 'political';
    if (political) globe.globeImageUrl(DARK).bumpImageUrl(null).polygonsData(countries.features);
    else globe.globeImageUrl(BLUE).bumpImageUrl(TOPO).polygonsData([]);
    // Political mode is a diagram, not a photograph: imagery tiles under the
    // country fills would be two answers to the same question at once.
    if (tiles) { if (political) tiles.clear(); onView(); }
    document.querySelectorAll('.lm-toggle button').forEach(function (b) {
      b.classList.toggle('active', b.dataset.globe === mode);
    });
  }
  function refreshMain() { globe.objectsData(visible()); }

  function buildLegend() {
    var counts = {}; ORDER.forEach(function (k) { counts[k] = sites.filter(function (d) { return d.t === k; }).length; });
    var el = document.getElementById('lm-legend');
    el.innerHTML = ORDER.map(function (k) {
      var c = CAT[k];
      return '<label class="lm-cat"><input type="checkbox" data-cat="' + k + '" checked>' +
        '<span class="sw" style="background:' + c.color + ';color:' + c.color + '"></span>' +
        '<span class="nm">' + c.icon + ' ' + esc(c.label) + '</span><b>' + counts[k] + '</b></label>';
    }).join('');
    el.addEventListener('change', function (e) {
      var cb = e.target.closest('input[data-cat]'); if (!cb) return;
      active[cb.dataset.cat] = cb.checked; refreshMain();
      document.getElementById('lm-status').textContent = visible().length + ' of ' + sites.length + ' shown';
    });
    document.getElementById('lm-all').addEventListener('click', function () { setAll(true); });
    document.getElementById('lm-none').addEventListener('click', function () { setAll(false); });
  }
  function setAll(v) {
    ORDER.forEach(function (k) { active[k] = v; });
    document.querySelectorAll('#lm-legend input[data-cat]').forEach(function (cb) { cb.checked = v; });
    refreshMain();
    document.getElementById('lm-status').textContent = visible().length + ' of ' + sites.length + ' shown';
  }

  // --- right-side style launcher + pop-up globe -----------------------------
  function buildStyleButtons() {
    var el = document.getElementById('lm-globes');
    el.innerHTML = '<div class="gh">🌐 Globe styles — open a pop-up</div>' + STYLES.map(function (s) {
      return '<button type="button" class="lm-gbtn" data-style="' + s.key + '">' +
        '<span class="gi">' + s.icon + '</span>' +
        '<span class="gt"><b>' + esc(s.name) + '</b><small>' + esc(s.desc) + '</small></span></button>';
    }).join('');
    el.addEventListener('click', function (e) {
      var b = e.target.closest('.lm-gbtn'); if (b) openStyle(b.dataset.style);
    });
    gModal = document.getElementById('lm-gmodal');
    gContainer = document.getElementById('lm-gmodal-globe');
    document.getElementById('lm-gm-close').addEventListener('click', closeStyle);
    gModal.addEventListener('click', function (e) { if (e.target === gModal) closeStyle(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !gModal.hidden) closeStyle(); });
    window.addEventListener('resize', function () { if (gGlobe && !gModal.hidden) gGlobe.width(gContainer.clientWidth).height(gContainer.clientHeight); });
  }

  function ensureGlobe() {
    if (gGlobe) return;
    gGlobe = Globe()(gContainer)
      .objectLat('lat').objectLng('lon').objectAltitude(0).objectFacesSurface(false)
      .objectThreeObject(coneMesh).objectLabel(tip).onObjectClick(openFlythrough)
      .polygonSideColor(function () { return 'rgba(0,0,0,0)'; }).polygonAltitude(0.006)
      .hexBinPointLat(function (d) { return d.lat; }).hexBinPointLng(function (d) { return d.lon; })
      .hexBinPointWeight(1).hexBinResolution(3).hexBinMerge(false)
      .hexTopColor(hexColor).hexSideColor(hexColor).hexAltitude(function (d) { return d.sumWeight * 0.012; });
  }

  function openStyle(key) {
    var s = STYLES.find(function (x) { return x.key === key; }); if (!s) return;
    document.getElementById('lm-gm-icon').textContent = s.icon;
    document.getElementById('lm-gm-title').textContent = s.name;
    document.getElementById('lm-gm-desc').textContent = s.desc;
    document.getElementById('lm-gm-legend').innerHTML = legendHtml(s);
    document.getElementById('lm-gm-cred').innerHTML = credit(s);
    gModal.hidden = false;
    setTimeout(function () {
      ensureGlobe();
      applyStyle(s);
      gGlobe.width(gContainer.clientWidth).height(gContainer.clientHeight);
      gGlobe.pointOfView({ lat: 22, lng: 8, altitude: 2.3 }, 600);
    }, 30);
  }
  function closeStyle() { gModal.hidden = true; }

  function applyStyle(s) {
    var g = gGlobe;
    if (s.bg && s.bg.charAt(0) === '#') g.backgroundImageUrl(null).backgroundColor(s.bg);
    else g.backgroundColor('#000010').backgroundImageUrl(s.bg || NIGHT);
    g.globeImageUrl(s.img).bumpImageUrl(s.bump || null);
    g.showAtmosphere(!!s.atmo).atmosphereColor(s.atmo || '#5aa9ff').atmosphereAltitude(0.16);
    g.showGraticules(!!s.graticule);
    var pol = s.layer === 'political' || s.layer === 'choropleth';
    g.polygonsData(pol ? countries.features : []);
    if (s.layer === 'choropleth') {
      g.polygonCapColor(choroColor).polygonLabel(choroLabel).polygonStrokeColor(function () { return 'rgba(180,200,220,0.22)'; });
    } else if (s.layer === 'political') {
      g.polygonCapColor(fillColor).polygonStrokeColor(function () { return 'rgba(190,210,230,0.35)'; })
        .polygonLabel(function (f) { return '<div class="lm-country">' + esc(polyName(f)) + '</div>'; });
    }
    g.hexBinPointsData(s.layer === 'density' ? visible() : []);
    g.objectsData(s.layer === 'density' ? [] : visible());
  }

  function legendHtml(s) {
    if (s.layer === 'density') return '<span class="lg"><i style="background:#5ac8be"></i>fewer</span><span class="lg"><i style="background:#ff8a4d"></i>more</span> sites per hex';
    if (s.layer === 'choropleth') return '<span class="lg"><i style="background:#263448"></i>none</span><span class="lg"><i style="background:#ff9a46"></i>most</span> launch sites · hover a country';
    return ORDER.filter(function (k) { return active[k]; }).map(function (k) {
      return '<span class="lg"><i style="background:' + CAT[k].color + '"></i>' + CAT[k].label + '</span>';
    }).join('');
  }
  function credit(s) {
    if (s.img.indexOf(G) === 0) {
      var f = s.img.slice(G.length);
      var c = (window.__globeCredits || []).find(function (x) { return x.file === f; });
      if (c) return 'Texture: ' + esc(c.author) + ', ' + esc(c.license) + ' — <a href="' + esc(c.page) + '" target="_blank" rel="noopener noreferrer">Wikimedia Commons ↗</a>';
    }
    if (s.layer) return 'Country outlines: Natural Earth (public domain)';
    return 'Texture: NASA / three-globe';
  }

  // --- fly-through pop-up: Esri satellite mini-map + Google Earth fly-in -----
  var flyMap = null, flyMarker = null;
  function openFlythrough(d) {
    if (!d) return;
    var cat = CAT[d.t] || CAT.facility;
    document.getElementById('lm-fly-title').textContent = d.n;
    document.getElementById('lm-fly-sub').innerHTML =
      '<span style="color:' + cat.color + '">' + cat.icon + ' ' + esc(cat.label) + '</span> · ' +
      esc(d.cty) + ' · ' + d.lat.toFixed(3) + '°, ' + d.lon.toFixed(3) + '°' +
      (d.el != null ? ' · ' + fmt(d.el) + ' m' : '');
    var alt = d.el != null ? d.el : 0;
    document.getElementById('lm-fly-ge').href =
      'https://earth.google.com/web/@' + d.lat + ',' + d.lon + ',' + alt + 'a,3500d,35y,0h,55t,0r';
    document.getElementById('lm-fly-gm').href =
      'https://www.google.com/maps/search/?api=1&query=' + d.lat + ',' + d.lon;
    document.getElementById('lm-fly').hidden = false;
    var z = (d.t === 'agency' || d.t === 'gnss' || d.t === 'training' || d.t === 'ground') ? 14 : 13;
    setTimeout(function () {
      var el = document.getElementById('lm-fly-map');
      if (typeof L === 'undefined') { el.innerHTML = '<div class="lm-fly-fallback">Map library didn’t load — use the buttons below to view the site.</div>'; return; }
      if (!flyMap) {
        flyMap = L.map(el, { zoomControl: true, attributionControl: true, worldCopyJump: true });
        L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
          { maxZoom: 18, attribution: 'Imagery © Esri, Maxar, Earthstar Geographics' }).addTo(flyMap);
      }
      flyMap.setView([d.lat, d.lon], z);
      if (flyMarker) flyMap.removeLayer(flyMarker);
      flyMarker = L.circleMarker([d.lat, d.lon], { radius: 9, color: '#fff', weight: 2, fillColor: cat.color, fillOpacity: 0.85 })
        .addTo(flyMap).bindTooltip(d.n, { direction: 'top' });
      flyMap.invalidateSize();
    }, 70);
  }
  function closeFlythrough() { document.getElementById('lm-fly').hidden = true; }
  function setupFlythrough() {
    var m = document.getElementById('lm-fly');
    document.getElementById('lm-fly-close').addEventListener('click', closeFlythrough);
    m.addEventListener('click', function (e) { if (e.target === m) closeFlythrough(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !m.hidden) closeFlythrough(); });
  }


  // --- search ---------------------------------------------------------------
  // Ranked rather than alphabetical: a name that starts with the query is what
  // the typist almost always means, so "tai" has to put Taiyuan above the
  // stations whose notes merely mention it. Country and operator are searched
  // too, which is what makes "emposat" or "norway" useful queries.
  var SEARCH_MAX = 24;

  // Nobody types Troms\u00f8, Cuiab\u00e1 or O\u2019Higgins with the right character,
  // so both sides of the comparison are folded to plain ASCII first. The fold is
  // deliberately **one character in, one character out**: markHit() highlights
  // the matched run by index in the original name, and a fold that changed the
  // length (the obvious NFD-and-strip-marks one does) would slice it in the
  // wrong place. \u00f8, \u00e6 and \u00df have no NFD decomposition at all and are mapped by hand.
  var FOLD_ODD = { '\u00f8': 'o', '\u00d8': 'o', '\u00e6': 'a', '\u00c6': 'a', '\u00df': 's',
                   '\u0111': 'd', '\u0110': 'd', '\u0142': 'l', '\u0141': 'l',
                   '\u2018': "'", '\u2019': "'", '\u02bc': "'", '\u201c': '"', '\u201d': '"' };
  function fold(t) {
    return String(t == null ? '' : t).replace(/[^\x00-\x7F]/g, function (c) {
      if (FOLD_ODD[c]) return FOLD_ODD[c];
      var base = c.normalize ? c.normalize('NFD').charAt(0) : c;
      return base.charCodeAt(0) < 128 ? base : c;
    }).toLowerCase();
  }

  function scoreSite(d, q) {
    var n = fold(d.n);
    if (n === q) return 0;
    if (n.indexOf(q) === 0) return 1;
    // a word inside the name, e.g. "dhawan" in "Satish Dhawan Space Centre"
    if (n.indexOf(' ' + q) >= 0 || n.indexOf('(' + q) >= 0) return 2;
    if (n.indexOf(q) >= 0) return 3;
    if (fold(d.cty).indexOf(q) >= 0) return 4;
    if (fold(d.op).indexOf(q) >= 0) return 5;
    return -1;
  }

  function searchSites(q) {
    q = fold((q || '').trim());
    if (q.length < 2) return [];
    var hits = [];
    sites.forEach(function (d) {
      var sc = scoreSite(d, q);
      if (sc >= 0) hits.push({ d: d, sc: sc });
    });
    hits.sort(function (a, b) {
      return a.sc - b.sc || a.d.n.localeCompare(b.d.n);
    });
    return hits.map(function (h) { return h.d; });
  }

  // Mark the matched run in the name so a hit in a long station name is
  // visible without reading the whole row.
  function markHit(name, q) {
    var i = fold(name).indexOf(q);
    if (i < 0) return esc(name);
    return esc(name.slice(0, i)) + '<mark>' + esc(name.slice(i, i + q.length)) +
           '</mark>' + esc(name.slice(i + q.length));
  }

  function renderResults(q) {
    var box = document.getElementById('lm-sres');
    var qq = fold((q || '').trim());
    document.getElementById('lm-qclear').hidden = !qq;
    if (qq.length < 2) { box.innerHTML = ''; return; }
    var hits = searchSites(qq);
    if (!hits.length) {
      box.innerHTML = '<div class="lm-snone">Nothing matches &ldquo;' + esc(q.trim()) + '&rdquo;.</div>';
      return;
    }
    var shown = hits.slice(0, SEARCH_MAX);
    box.innerHTML = shown.map(function (d) {
      var c = CAT[d.t] || CAT.facility;
      var meta = c.label + ' \u00b7 ' + esc(d.cty || '');
      // Say so when a category is switched off, rather than flying to a marker
      // that is not currently drawn and leaving the user looking at empty sea.
      if (!active[d.t]) meta += ' \u00b7 hidden';
      return '<button type="button" class="lm-sr" role="option" data-n="' + esc(d.n) + '">' +
             '<span class="sw" style="background:' + c.color + ';color:' + c.color + '"></span>' +
             '<span class="tx"><span class="nm">' + markHit(d.n, qq) + '</span>' +
             '<span class="mt">' + meta + '</span></span></button>';
    }).join('') +
      (hits.length > shown.length
        ? '<div class="lm-snone">&hellip; and ' + (hits.length - shown.length) + ' more \u2014 keep typing.</div>'
        : '');
  }

  // Turn the globe to a site and ring it. The category is switched on first if
  // it was off: flying to a hidden marker would otherwise land on blank ocean.
  function gotoSite(d) {
    if (!d) return;
    if (!active[d.t]) {
      active[d.t] = true;
      var cb = document.querySelector('#lm-legend input[data-cat="' + d.t + '"]');
      if (cb) cb.checked = true;
      refreshMain();
    }
    picked = d;
    globe.pointOfView({ lat: d.lat, lng: d.lon, altitude: 0.62 }, 900);
    document.getElementById('lm-status').textContent =
      d.n + ' \u2014 ' + (CAT[d.t] || CAT.facility).label.toLowerCase() +
      (d.cty ? ', ' + d.cty : '') + '. Click the ringed marker for its details.';
  }

  function setupSearch() {
    var input = document.getElementById('lm-q');
    var box = document.getElementById('lm-sres');
    input.addEventListener('input', function () { renderResults(input.value); });
    box.addEventListener('click', function (e) {
      var b = e.target.closest('.lm-sr'); if (!b) return;
      var d = sites.find(function (x) { return x.n === b.dataset.n; });
      gotoSite(d);
    });
    // Enter on the box takes the top hit, so a known name needs no mouse.
    input.addEventListener('keydown', function (e) {
      if (e.key !== 'Enter') return;
      var hits = searchSites(input.value);
      if (hits.length) { gotoSite(hits[0]); e.preventDefault(); }
    });
    document.getElementById('lm-qclear').addEventListener('click', function () {
      input.value = ''; renderResults(''); picked = null; input.focus();
    });
  }

  // --- what the crosshair is pointing at --------------------------------------
  // The camera's longitude accumulates as the globe is spun, so after a few
  // turns pointOfView reports 437 degrees rather than 77.
  function wrapLon(v) { return ((((v + 180) % 360) + 360) % 360) - 180; }
  function fmtLat(v) { return Math.abs(v).toFixed(3) + '\u00b0' + (v < 0 ? 'S' : 'N'); }
  function fmtLon(v) { var w = wrapLon(v); return Math.abs(w).toFixed(3) + '\u00b0' + (w < 0 ? 'W' : 'E'); }

  // --- zoom ------------------------------------------------------------------
  function clampL(v) { return v < 0 ? 0 : v > LEVELS - 1 ? LEVELS - 1 : v; }
  function altForLevel(L) { return ALT_MAX_KM / Math.pow(2, clampL(L)); }
  function levelForAlt(km) { return clampL(Math.log2(ALT_MAX_KM / Math.max(km, 0.2))); }

  function goToLevel(L, ms) {
    var pov = globe.pointOfView();
    globe.pointOfView({ lat: pov.lat, lng: pov.lng,
                        altitude: altForLevel(L) / EARTH_KM }, ms || 0);
    // A transition drives the camera over several frames and OrbitControls
    // only fires 'change' for its own input, so refresh the read-outs here.
    if (ms) setTimeout(onView, ms + 30); else onView();
  }

  function onView() {
    var pov = globe.pointOfView();
    var altKm = pov.altitude * EARTH_KM;
    var el = document.getElementById('lm-zl');
    if (el) el.textContent = Math.round(levelForAlt(altKm)) + ' / ' + (LEVELS - 1);
    var ae = document.getElementById('lm-zalt');
    if (ae) {
      ae.textContent = altKm < 10 ? altKm.toFixed(1) + ' km'
                     : altKm < 999 ? Math.round(altKm) + ' km'
                                   : Math.round(altKm).toLocaleString() + ' km';
    }
    // Political mode wants no imagery, but it still wants the near plane
    // walked down - clipping is a camera fault, not a texture one.
    var ce = document.getElementById('lm-centre');
    if (ce) ce.textContent = fmtLat(pov.lat) + '  ' + fmtLon(pov.lng);
    if (tiles) { if (political) tiles.tuneCamera(altKm); else tiles.update(pov, altKm); }
    var ie = document.getElementById('lm-zimg');
    if (ie && tiles) ie.textContent = political ? 'political' : (tiles.label || 'base texture');
  }

  function setupZoom() {
    var wrap = document.getElementById('lm-zoom');
    if (!wrap) return;
    wrap.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-zoom]');
      if (!b) return;
      goToLevel(Math.round(levelForAlt(globe.pointOfView().altitude * EARTH_KM)) +
                (b.dataset.zoom === 'in' ? 1 : -1), 260);
    });
  }

  // --- boot -----------------------------------------------------------------
  function boot(data, geo, creds) {
    sites = data; countries = geo || { features: [] }; window.__globeCredits = creds || [];
    if (countries.features.length) computeChoropleth();
    var el = document.getElementById('globe');
    // logarithmicDepthBuffer can only be asked for when the renderer is
    // built, and the 100.0168-to-1200 range needs it: without it the depth
    // buffer has no precision left at the near end and the imagery z-fights
    // with the globe itself.
    globe = Globe({ rendererConfig: { logarithmicDepthBuffer: true, antialias: true } })(el)
      .backgroundImageUrl(NIGHT).globeImageUrl(BLUE).bumpImageUrl(TOPO)
      .showAtmosphere(true).atmosphereColor('#5aa9ff').atmosphereAltitude(0.16)
      .objectsData(sites).objectLat('lat').objectLng('lon').objectAltitude(0)
      .objectFacesSurface(false).objectThreeObject(coneMesh).objectLabel(tip).onObjectClick(openFlythrough)
      .polygonsData([]).polygonCapColor(fillColor).polygonSideColor(function () { return 'rgba(0,0,0,0)'; })
      .polygonStrokeColor(function () { return 'rgba(190,210,230,0.35)'; }).polygonAltitude(0.006)
      .polygonLabel(function (f) { return '<div class="lm-country">' + esc(polyName(f)) + '</div>'; });
    globe.pointOfView({ lat: 25, lng: 10, altitude: 2.4 }, 0);

    var controls = globe.controls();
    controls.minDistance = D_MIN;
    controls.maxDistance = D_MAX;
    // Dolly in proportion to how close the camera already is, or the last few
    // levels take dozens of wheel clicks to cross.
    controls.zoomSpeed = 1.0;
    // Every other globe on the site damps its controls; this one did not, so
    // a drag stopped dead on mouse-up and each wheel click was a jump. The
    // factor matches the rest of the site (sandbox 0.12, the others 0.10).
    // globe.gl calls controls.update() in its own render loop, which is what
    // damping needs in order to settle.
    controls.enableDamping = true;
    controls.dampingFactor = 0.11;

    if (window.NazarTiles) {
      tiles = window.NazarTiles.attach(globe, {
        onLabel: function (t) { tiles.label = t; }
      });
      var credit = document.getElementById('lm-zcredit');
      if (credit) credit.textContent = window.NazarTiles.credit;
      controls.addEventListener('change', onView);
    }

    // Lean co-located markers apart before any of them is built: coneMesh
    // reads the fan off the datum.
    var fan = assignFans(sites);

    buildLegend();
    buildStyleButtons();
    setupFlythrough();
    setupSearch();
    setupZoom();
    onView();
    document.getElementById('lm-status').textContent =
      sites.length + ' sites plotted' +
      (fan.clusters ? ' \u00b7 ' + fan.fanned + ' in ' + fan.clusters + ' clusters, fanned apart' : '');
    document.querySelector('.lm-toggle').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (b) setStyleMain(b.dataset.globe);
    });
    window.addEventListener('resize', function () { globe.width(el.clientWidth).height(el.clientHeight); });

    window.__lm = {
      globe: globe,
      sites: function () { return sites; },
      visible: visible,
      search: searchSites,
      goto: gotoSite,
      picked: function () { return picked; },
      active: function () { return active; },
      tiles: function () { return tiles; },
      fans: function () { return sites.map(function (d) {
        return { n: d.n, az: d._az, tilt: d._tilt }; }); },
      level: function () { return levelForAlt(globe.pointOfView().altitude * EARTH_KM); },
      goToLevel: goToLevel
    };
  }

  Promise.all([
    // ?v= because the data file has no other cache-buster: Pages serves it
    // with a cache header, so without this a returning visitor keeps the
    // copy they already have and never sees a marker that was added since.
    // Bump it whenever data/launch-map.json changes. Same idiom as
    // countries-110m.geojson.
    fetch('data/launch-map.json?v=2').then(function (r) { return r.json(); }),
    fetch('data/countries-110m.geojson?v=2').then(function (r) { return r.json(); }).catch(function () { return { features: [] }; }),
    fetch('data/globes/credits.json').then(function (r) { return r.json(); }).catch(function () { return []; }),
  ]).then(function (res) { boot(res[0], res[1], res[2]); })
    .catch(function (err) {
      var s = document.getElementById('lm-status');
      if (s) s.textContent = 'Failed to load: ' + err.message;
    });
})();

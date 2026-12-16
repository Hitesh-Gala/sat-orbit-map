/* ──────────────────────────────────────────────────────────────────────────
   NAZAR · Sandbox — steerable sensor cones
   -------------------------------------------------------------------------
   A cone hung off a satellite the sandbox has placed: translucent, opening
   from the spacecraft towards the ground, with a dashed centreline you can
   take hold of and swing.  The patch it covers is drawn on the globe and
   recomputed from the cone's actual geometry, so swivelling the centreline
   moves the patch because the patch IS the cone meeting the Earth — not
   because a second, agreeing calculation was written beside it.

   WHAT IS BORROWED AND WHAT IS NEW
     Cone-Waffles already steers a cone, but its steerable one stands on the
     ground pointing up, and its satellite cone is aimed by two sliders and
     cannot be grabbed.  This is the two halves put together: the satellite
     cone's geometry (apex at the spacecraft, footprint ray-cast round the
     rim, misses clamped to the horizon) under the land cone's handling (a
     screen-pixel hit test on the axis, captured on #globe ahead of
     OrbitControls, re-aimed where the pointer ray meets a sphere about the
     apex).  The tilt/bearing convention itself comes from `cone-geometry.js`
     — ConeGeom.axisFrom, the same function Cone-Waffles and One-Hour Lead
     point their cones with — so "30° off nadir, bearing 045" means the same
     thing on every page of this site, and goes on meaning the same thing
     if that convention is ever revised.

   ONE CONE PER OBJECT, EACH STEERED SEPARATELY
     The sandbox exists to put several things on one globe and compare them,
     so a cone is a property of a placed object rather than a property of the
     page: every object can carry one, each keeps its own width and aim, and
     the drag picks whichever centreline the pointer is nearest.  The panel
     edits whichever cone was last touched.

   THE FRAME, AND WHY IT IS TAKEN FROM THE GLOBE
     East/North/Up at the sub-satellite point are read off globe.gl by finite
     differences rather than derived, for the reason Cone-Waffles gives: the
     directions then always agree with where the library actually puts
     points, so the drawing and the arithmetic describe one Earth.  globe.gl
     maps a sphere, so those directions hold at altitude too and the apex is
     just the same map at the satellite's own height.

   HEIGHT
     The cone is drawn out to the horizon distance, sqrt(|S|² − R²), and no
     further.  Every ray that can reach the Earth reaches it inside that
     length and is then hidden by the globe, so the visible cone ends on the
     surface; rays that cannot reach the Earth stop at the horizon plane,
     which is the honest place for them to stop.
   ────────────────────────────────────────────────────────────────────────── */
(function (global) {
  'use strict';

  var DEG  = Math.PI / 180;
  var RING = 96;          // samples round the cone's rim — also the footprint's edge count
  var BISECT = 16;        // halvings used to clamp a missing edge ray to the horizon
  var GRAB_PX = 11;       // how near the pointer must come to the centreline, in pixels
  var FOOT_ALT = 0.00005; // footprint height in Earth radii (~318 m) — clear of the
                          // imagery tiles at 0.00002, far under the camera's 1.07 km floor
  var HANDLE_AT = 0.97;   // where along the centreline the grab ball sits
  var MAX_TILT = 85;      // degrees off nadir; past this the cone is not pointing at Earth
  var MIN_HALF = 0.5, MAX_HALF = 80;
  var SPAN_STEP = 4;      // subsampling for the "across" figure — 24 points, 276 pairs

  var Y = new THREE.Vector3(0, 1, 0);

  // Filled by init().
  var G = null, controls = null, camera = null, canvas = null, scene = null;
  var GLOBE_R = 100, EARTH_KM = 6371, onChange = null;
  var CG = null;

  var cones = [];
  var selected = null;
  var rc = new THREE.Raycaster();
  var drag = { c: null, r: 0, last: new THREE.Vector3() };
  var hoverC = null;

  function clamp(v, lo, hi) { return v < lo ? lo : v > hi ? hi : v; }

  // ── geometry helpers ────────────────────────────────────────────────────

  // Where a ray from `o` along unit `d` first meets a sphere of radius `r`
  // about the origin; null if it misses or the sphere is behind.
  function raySphere(o, d, r) {
    var b = o.dot(d), disc = b * b - (o.lengthSq() - r * r);
    if (disc < 0) return null;
    var t = -b - Math.sqrt(disc);
    return t > 0 ? t : null;
  }

  // East-North-Up at a ground point in globe.gl's scene space, taken from the
  // globe itself so it always agrees with where the library puts points.
  // globe.gl maps a sphere, so these directions hold at any altitude.
  function sceneFrame(latDeg, lngDeg) {
    var lat = clamp(latDeg, -89.9, 89.9);
    var at = function (la, lo) { var c = G.getCoords(la, lo, 0); return new THREE.Vector3(c.x, c.y, c.z); };
    var o = at(lat, lngDeg);
    var u = o.clone().normalize();
    var n = at(lat + 0.01, lngDeg).sub(o);
    n.addScaledVector(u, -n.dot(u)).normalize();
    var e = at(lat, lngDeg + 0.01).sub(o);
    e.addScaledVector(u, -e.dot(u)).addScaledVector(n, -e.dot(n)).normalize();
    return { e: e, n: n, u: u };
  }

  // Area of the spherical triangle (a, b, c) of unit vectors, in steradians.
  // Van Oosterom & Strackee — stable for the slivers a 96-sided fan produces,
  // where the half-angle formulae lose their precision.
  var _x = new THREE.Vector3();
  function triSr(a, b, c) {
    var num = Math.abs(a.dot(_x.crossVectors(b, c)));
    var den = 1 + a.dot(b) + b.dot(c) + c.dot(a);
    return 2 * Math.atan2(num, den);
  }

  // ── building one cone ───────────────────────────────────────────────────

  function build(p) {
    var col = new THREE.Color(p.colour);

    // Unit cone, scaled per frame rather than rebuilt: the satellite's
    // altitude changes every second, and disposing geometry at 1 Hz is how
    // the tile layer on this page leaked in the first place.
    var cone = new THREE.Mesh(
      new THREE.ConeGeometry(1, 1, RING, 1, true),
      new THREE.MeshBasicMaterial({
        color: col, transparent: true, opacity: 0.17,
        side: THREE.DoubleSide, depthWrite: false
      })
    );
    cone.renderOrder = 3;

    // The centreline, from the satellite down the boresight.  A unit line
    // scaled in Y: LineDashedMaterial measures dashes in the geometry's own
    // units, so the dash COUNT stays put however long the line is drawn.
    var line = new THREE.Line(
      new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, -1, 0)]),
      new THREE.LineDashedMaterial({
        color: 0xffffff, dashSize: 1 / 44, gapSize: 1 / 66, transparent: true, opacity: 0.95
      })
    );
    line.computeLineDistances();
    line.renderOrder = 5;

    // The grab ball.  Always drawn, so the centreline is visibly a thing you
    // can take hold of; it grows while grabbable, as Cone-Waffles' does.
    var ball = new THREE.Mesh(
      new THREE.SphereGeometry(1, 16, 16),
      new THREE.MeshBasicMaterial({ color: 0xffffff, depthTest: false, transparent: true })
    );
    ball.renderOrder = 6;
    var wp = new THREE.Vector3();
    ball.onBeforeRender = function (r, s, cam) {
      ball.getWorldPosition(wp);
      var live = (drag.c === c) || (hoverC === c);
      ball.scale.setScalar(cam.position.distanceTo(wp) * (live ? 0.011 : 0.0068));
      ball.updateMatrixWorld();
    };

    var grp = new THREE.Group();
    grp.add(cone, line, ball);
    scene.add(grp);

    // Footprint.  Vertex 0 is the centre of the fan, 1..RING the rim; the
    // outline reads the same bytes through a view over the rim's slice, so
    // one pass of writes feeds both and they cannot disagree.
    var fpos = new Float32Array((1 + RING) * 3);
    var idx = new Uint16Array(RING * 3);
    for (var i = 0; i < RING; i++) {
      idx[i * 3] = 0;
      idx[i * 3 + 1] = 1 + i;
      idx[i * 3 + 2] = 1 + ((i + 1) % RING);
    }
    var fg = new THREE.BufferGeometry();
    fg.setAttribute('position', new THREE.BufferAttribute(fpos, 3));
    fg.setIndex(new THREE.BufferAttribute(idx, 1));
    var foot = new THREE.Mesh(fg, new THREE.MeshBasicMaterial({
      color: col, transparent: true, opacity: 0.3, side: THREE.DoubleSide,
      depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4
    }));
    foot.renderOrder = 2;
    foot.frustumCulled = false;
    scene.add(foot);

    var rg = new THREE.BufferGeometry();
    rg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(fpos.buffer, 12, RING * 3), 3));
    var rim = new THREE.LineLoop(rg, new THREE.LineBasicMaterial({
      color: col, transparent: true, opacity: 0.95
    }));
    rim.renderOrder = 3;
    rim.frustumCulled = false;
    scene.add(rim);

    var units = [];
    for (i = 0; i < RING; i++) units.push(new THREE.Vector3());

    var c = {
      uid: p.uid, name: p.name, colour: p.colour,
      half: 20, tilt: 0, az: 0,
      grp: grp, cone: cone, line: line, ball: ball,
      foot: foot, rim: rim, fpos: fpos, units: units,
      S: null, frame: null, nadir: null, axis: null, len: 1, hit: null,
      stats: null
    };
    return c;
  }

  function destroy(c) {
    [c.grp, c.foot, c.rim].forEach(function (o) {
      scene.remove(o);
      o.traverse(function (k) {
        if (k.geometry) k.geometry.dispose();
        if (k.material) k.material.dispose();
      });
    });
  }

  // ── aiming, and the footprint that follows from it ──────────────────────

  // Everything that depends on where the satellite is and where the cone
  // points.  Called when the aim changes AND once a second as the satellite
  // moves, which is why none of it allocates geometry.
  function aim(c, p) {
    var f = sceneFrame(p.lat, p.lon);
    var k = G.getCoords(p.lat, p.lon, p.alt / EARTH_KM);
    var S = new THREE.Vector3(k.x, k.y, k.z);
    var nadir = f.u.clone().negate();

    // A cone locked onto a ground point re-solves its own aim here, because
    // this is the one place that runs again every time the satellite moves —
    // which is the entire point of the lock.
    if (c.stare) {
      var sol = solveAim(S, f, nadir, c.stare.lat, c.stare.lng);
      c.stareOk = sol.ok;
      if (sol.ok) { c.tilt = sol.tilt; c.az = sol.az; }
    }

    var b = CG.axisFrom({ e: f.e, n: f.n, u: nadir }, c.tilt, c.az);
    var axis = new THREE.Vector3(b.x, b.y, b.z).normalize();

    c.S = S; c.frame = f; c.nadir = nadir; c.axis = axis; c.alt = p.alt;

    // Out to the horizon and no further — see the note at the head of the file.
    var graze = Math.sqrt(Math.max(1e-6, S.lengthSq() - GLOBE_R * GLOBE_R));
    var hCone = graze * 1.02;
    var rCone = hCone * Math.tan(clamp(c.half, MIN_HALF, 89) * DEG);
    c.cone.scale.set(rCone, hCone, rCone);
    c.cone.position.y = -hCone / 2;        // apex (local +Y·h/2) onto the group origin

    c.grp.position.copy(S);
    c.grp.quaternion.setFromUnitVectors(Y, axis.clone().negate());   // local −Y = boresight

    c.hit = raySphere(S, axis, GLOBE_R);
    c.len = c.hit !== null ? c.hit : graze;
    c.line.scale.y = c.len;
    c.ball.position.y = -c.len * HANDLE_AT;

    footprint(c, graze);
  }

  // Point the boresight at a place on the ground: the exact inverse of the
  // forward aim, so "aim there" and the drag cannot disagree about what a
  // tilt and a bearing mean.
  function solveAim(S, frame, nadir, lat, lng) {
    var k = G.getCoords(lat, lng, 0);
    var T = new THREE.Vector3(k.x, k.y, k.z);
    // Line of sight: the satellite has to be above the horizon AT the target.
    if (T.dot(S) <= GLOBE_R * GLOBE_R) return { ok: false, why: 'horizon' };
    var d = T.sub(S);
    if (!(d.lengthSq() > 1e-12)) return { ok: false, why: 'degenerate' };
    d.normalize();
    var tilt = Math.acos(clamp(d.dot(nadir), -1, 1)) / DEG;
    if (tilt > MAX_TILT) return { ok: false, why: 'limit' };
    var north = d.dot(frame.n), east = d.dot(frame.e);
    return { ok: true, tilt: tilt,
             az: Math.hypot(north, east) < 1e-9 ? 0 : (Math.atan2(east, north) / DEG + 360) % 360 };
  }

  var _d = new THREE.Vector3(), _t = new THREE.Vector3(), _sum = new THREE.Vector3();

  // Cast rays round the cone's rim onto the globe.  An edge ray that misses is
  // walked back towards nadir until it just grazes, which clips the patch at
  // the visible horizon instead of letting it run off into space.
  function footprint(c, graze) {
    var S = c.S, axis = c.axis, nadir = c.nadir, fp = c.fpos, u = c.units;
    var ref = Math.abs(axis.dot(c.frame.n)) < 0.9 ? c.frame.n : c.frame.e;
    var b1 = ref.clone().addScaledVector(axis, -ref.dot(axis)).normalize();
    var b2 = new THREE.Vector3().crossVectors(axis, b1);
    var spread = Math.tan(clamp(c.half, MIN_HALF, 89) * DEG);
    var surf = GLOBE_R * (1 + FOOT_ALT);
    var any = axis.angleTo(nadir) <= c.half * DEG;      // nadir itself inside the cone
    var clipped = false;

    _sum.set(0, 0, 0);
    for (var i = 0; i < RING; i++) {
      var phi = i / RING * 2 * Math.PI;
      _d.copy(axis).addScaledVector(b1, spread * Math.cos(phi))
                   .addScaledVector(b2, spread * Math.sin(phi)).normalize();
      var t = raySphere(S, _d, GLOBE_R);
      if (t !== null) {
        any = true;
      } else {
        clipped = true;
        var lo = 0, hi = 1;                              // nadir always hits; the edge does not
        for (var j = 0; j < BISECT; j++) {
          var mid = (lo + hi) / 2;
          _t.copy(nadir).multiplyScalar(1 - mid).addScaledVector(_d, mid).normalize();
          if (raySphere(S, _t, GLOBE_R) !== null) lo = mid; else hi = mid;
        }
        // Into _t first, then across: writing the blend straight back into _d
        // would overwrite the direction the same expression still has to read,
        // and every clipped ray would collapse onto nadir.
        _t.copy(nadir).multiplyScalar(1 - lo).addScaledVector(_d, lo).normalize();
        _d.copy(_t);
        t = raySphere(S, _d, GLOBE_R);
        if (t === null) t = graze;
      }
      _t.copy(S).addScaledVector(_d, t).setLength(surf);
      u[i].copy(_t).normalize();
      _sum.add(_t);
      var o = (1 + i) * 3;
      fp[o] = _t.x; fp[o + 1] = _t.y; fp[o + 2] = _t.z;
    }

    var shown = any && c.half >= MIN_HALF;
    c.foot.visible = shown;
    c.rim.visible = shown;
    // Same fields either way, so nothing reading the figures has to tell an
    // absent patch from an undefined one.
    if (!shown) {
      c.stats = { miss: true, clipped: true, areaKm2: 0, acrossKm: 0,
                  lat: null, lng: null, elevationDeg: null, rangeKm: null };
      return;
    }

    // Centre of the fan: the boresight's own ground point when it has one,
    // otherwise the rim's centroid — for a crescent clipped at the limb the
    // patch is still star-shaped about that, so the fan holds.
    var mid3 = c.hit !== null
      ? _t.copy(S).addScaledVector(axis, c.hit).setLength(surf)
      : (_sum.lengthSq() > 1e-9 ? _sum.setLength(surf) : _t.copy(S).setLength(surf));
    fp[0] = mid3.x; fp[1] = mid3.y; fp[2] = mid3.z;

    // Both attributes are views over one buffer, so the single pass above has
    // already fed them; only the upload flags differ.  No bounding sphere:
    // the patch is never frustum-culled (97 vertices) and never raycast.
    c.foot.geometry.attributes.position.needsUpdate = true;
    c.rim.geometry.attributes.position.needsUpdate = true;

    c.stats = measure(c, mid3);
  }

  function measure(c, mid3) {
    var u = c.units, mid = mid3.clone().normalize(), sr = 0;
    for (var i = 0; i < RING; i++) sr += triSr(mid, u[i], u[(i + 1) % RING]);

    var widest = 0;
    for (i = 0; i < RING; i += SPAN_STEP) {
      for (var j = i + SPAN_STEP; j < RING; j += SPAN_STEP) {
        var a = Math.acos(clamp(u[i].dot(u[j]), -1, 1));
        if (a > widest) widest = a;
      }
    }

    var g = G.toGeoCoords({ x: mid3.x, y: mid3.y, z: mid3.z });
    // How high the spacecraft rides above the horizon as seen from the middle
    // of the patch — the figure that says whether the look is a glance or a
    // stare, which the off-nadir angle alone does not.
    var look = c.S.clone().sub(mid3);
    var elev = look.lengthSq() > 1e-12
      ? Math.asin(clamp(look.normalize().dot(mid.clone().normalize()), -1, 1)) / DEG : 90;
    return {
      miss: false,
      clipped: c.hit === null,
      areaKm2: sr * EARTH_KM * EARTH_KM,
      acrossKm: widest * EARTH_KM,
      lat: g.lat, lng: g.lng,
      elevationDeg: elev,
      rangeKm: c.hit !== null ? c.hit * (EARTH_KM / GLOBE_R) : null
    };
  }

  // ── the drag ────────────────────────────────────────────────────────────

  function ndc(e) {
    var r = canvas.getBoundingClientRect();
    return new THREE.Vector2(((e.clientX - r.left) / r.width) * 2 - 1,
                             -((e.clientY - r.top) / r.height) * 2 + 1);
  }

  function toScreen(v, r) {
    var p = v.clone().project(camera);
    return { x: (p.x + 1) / 2 * r.width, y: (1 - p.y) / 2 * r.height, behind: p.z > 1 };
  }

  // Is the globe between the camera and this point?  The centreline is
  // depth-tested, so the grab has to agree with what is actually on screen.
  function inSight(S) {
    var d = S.clone().sub(camera.position), L = d.length();
    if (!(L > 0)) return false;
    var t = raySphere(camera.position, d.multiplyScalar(1 / L), GLOBE_R);
    return t === null || t >= L - 1e-6;
  }

  // Which cone's centreline is under the pointer?  Measured in screen pixels,
  // so a thin line is equally easy to grab at any zoom.
  function pick(e) {
    if (!cones.length) return null;
    var r = canvas.getBoundingClientRect();
    var mx = e.clientX - r.left, my = e.clientY - r.top;
    if (mx < 0 || my < 0 || mx > r.width || my > r.height) return null;
    var reach = e.pointerType === 'touch' ? GRAB_PX * 2 : GRAB_PX;
    var best = null, bestD = Infinity;
    for (var i = 0; i < cones.length; i++) {
      var c = cones[i];
      if (!c.S || !inSight(c.S)) continue;
      var a = toScreen(c.S, r);
      var b = toScreen(c.S.clone().addScaledVector(c.axis, c.len), r);
      if (a.behind || b.behind) continue;
      var vx = b.x - a.x, vy = b.y - a.y, l2 = vx * vx + vy * vy || 1;
      var t = clamp(((mx - a.x) * vx + (my - a.y) * vy) / l2, 0, 1);
      var d = Math.hypot(mx - (a.x + t * vx), my - (a.y + t * vy));
      if (d <= reach && d < bestD) { bestD = d; best = c; }
    }
    return best;
  }

  // How far along the centreline (0 = satellite, 1 = ball) the pointer ray
  // passes closest.  The drag pivots on that point, so nothing jumps on grab.
  function rayParam(c, ray) {
    var uu = c.axis.clone().multiplyScalar(c.len);
    var d = ray.direction, w = ray.origin.clone().sub(c.S);
    var A = uu.dot(uu), B = uu.dot(d), C = d.dot(d), D = uu.dot(w), E = d.dot(w);
    var den = A * C - B * B;
    return den > 1e-9 ? clamp((C * D - B * E) / den, 0, 1) : 1;
  }

  // Re-aim at where the pointer ray meets a sphere about the satellite: of the
  // two crossings, the one nearer the last, so the cone follows the hand even
  // as it swings away from the camera.
  function swing(e) {
    var c = drag.c;
    rc.setFromCamera(ndc(e), camera);
    var o = rc.ray.origin, d = rc.ray.direction;
    var oc = o.clone().sub(c.S), b = oc.dot(d);
    var disc = b * b - (oc.lengthSq() - drag.r * drag.r);
    var target;
    if (disc >= 0) {
      var q = Math.sqrt(disc);
      var p1 = o.clone().addScaledVector(d, -b - q);
      var p2 = o.clone().addScaledVector(d, -b + q);
      target = p1.distanceToSquared(drag.last) <= p2.distanceToSquared(drag.last) ? p1 : p2;
    } else {
      target = o.clone().addScaledVector(d, -b);     // pointer outside: the ray's nearest point
    }
    drag.last.copy(target);
    c.stare = null;                       // a hand on the centreline outranks a lock
    var a = target.sub(c.S).normalize();
    var down = a.dot(c.nadir), north = a.dot(c.frame.n), east = a.dot(c.frame.e);
    c.tilt = clamp(Math.acos(clamp(down, -1, 1)) / DEG, 0, MAX_TILT);
    if (Math.hypot(north, east) > 1e-6) c.az = (Math.atan2(east, north) / DEG + 360) % 360;
    refresh(c);
    if (onChange) onChange(c);
  }

  function endDrag() {
    if (!drag.c) return;
    drag.c = null;
    controls.enabled = true;
    canvas.style.cursor = hoverC ? 'grab' : '';
  }

  // ── the module's surface ────────────────────────────────────────────────

  var lookup = null;        // set by init(): uid -> the placed object

  function refresh(c) {
    var p = lookup(c.uid);
    if (p) aim(c, p);
  }

  function find(uid) {
    for (var i = 0; i < cones.length; i++) if (cones[i].uid === uid) return cones[i];
    return null;
  }

  function add(p) {
    var c = find(p.uid);
    if (!c) {
      c = build(p);
      cones.push(c);
      aim(c, p);
    }
    selected = c;
    return c;
  }

  function drop(uid) {
    var i = cones.findIndex(function (c) { return c.uid === uid; });
    if (i < 0) return;
    if (drag.c === cones[i]) endDrag();
    if (hoverC === cones[i]) hoverC = null;
    destroy(cones[i]);
    cones.splice(i, 1);
    if (selected && selected.uid === uid) selected = cones.length ? cones[cones.length - 1] : null;
  }

  function init(opts) {
    G        = opts.globe;
    controls = opts.controls;
    lookup   = opts.lookup;
    onChange = opts.onChange || null;
    GLOBE_R  = opts.globeR || 100;
    EARTH_KM = opts.earthKm || 6371;
    CG       = global.ConeGeom;
    scene    = G.scene();
    camera   = G.camera();
    canvas   = G.renderer().domElement;

    if (!CG) throw new Error('sandbox-cone.js needs cone-geometry.js');

    // Capture phase on the globe's container, so a grab on a centreline never
    // reaches OrbitControls and starts spinning the Earth instead.
    opts.container.addEventListener('pointerdown', function (e) {
      if (e.button !== 0) return;
      var c = pick(e);
      if (!c) return;
      e.preventDefault();
      e.stopPropagation();
      selected = c;
      rc.setFromCamera(ndc(e), camera);
      drag.c = c;
      drag.r = Math.max(0.3, rayParam(c, rc.ray)) * c.len;
      drag.last.copy(c.S).addScaledVector(c.axis, drag.r);
      controls.enabled = false;
      canvas.style.cursor = 'grabbing';
      if (onChange) onChange(c);
    }, true);

    window.addEventListener('pointermove', function (e) {
      if (drag.c) { swing(e); return; }
      var over = pick(e);
      if (over !== hoverC) {
        hoverC = over;
        canvas.style.cursor = over ? 'grab' : '';
      }
    });
    window.addEventListener('pointerup', endDrag);
    window.addEventListener('pointercancel', endDrag);
    window.addEventListener('blur', endDrag);
  }

  // Re-aim every cone and forget any whose object has left the globe.  Called
  // from the sandbox's one-second tick and after every redraw.
  function sync(list) {
    for (var i = cones.length - 1; i >= 0; i--) {
      var p = null;
      for (var j = 0; j < list.length; j++) if (list[j].uid === cones[i].uid) { p = list[j]; break; }
      if (!p) {
        if (drag.c === cones[i]) endDrag();
        if (hoverC === cones[i]) hoverC = null;
        if (selected === cones[i]) selected = null;
        destroy(cones[i]);
        cones.splice(i, 1);
      } else {
        aim(cones[i], p);
      }
    }
    if (!selected && cones.length) selected = cones[cones.length - 1];
  }

  function set(c, field, value) {
    if (!c) return;
    if (field === 'half') c.half = clamp(value, MIN_HALF, MAX_HALF);
    // Setting an angle by hand is manual control, so it drops the lock; the
    // width is not an aim and leaves it alone.
    if (field === 'tilt') { c.tilt = clamp(value, 0, MAX_TILT); c.stare = null; }
    if (field === 'az')   { c.az = ((value % 360) + 360) % 360; c.stare = null; }
    refresh(c);
  }

  // Aim one cone at a place on the ground, once.
  function aimAt(c, lat, lng) {
    var p = c && lookup(c.uid);
    if (!p) return { ok: false, why: 'gone' };
    var f = sceneFrame(p.lat, p.lon);
    var k = G.getCoords(p.lat, p.lon, p.alt / EARTH_KM);
    var sol = solveAim(new THREE.Vector3(k.x, k.y, k.z), f, f.u.clone().negate(), lat, lng);
    if (sol.ok) { c.tilt = sol.tilt; c.az = sol.az; refresh(c); }
    return sol;
  }

  // Hold the boresight on a place on the ground as the satellite travels.
  function setStare(c, lat, lng) {
    if (!c) return { ok: false, why: 'gone' };
    var first = aimAt(c, lat, lng);
    if (!first.ok) return first;
    c.stare = { lat: lat, lng: lng };
    c.stareOk = true;
    refresh(c);
    return first;
  }

  function clearStare(c) { if (c) { c.stare = null; c.stareOk = false; } }

  // Widen or narrow until the patch is the asked-for size across.  Solved
  // against the page's own measurement rather than a closed form, so the
  // figure the panel reports back is the figure it actually achieved — and
  // it stays right for a tilted cone, where no tidy formula holds.  The
  // span cannot shrink as the cone widens (a wider cone sees a superset of
  // the ground), so a bisection is sound.
  function fitSpan(c, targetKm) {
    var p = c && lookup(c.uid);
    if (!p || !(targetKm > 0)) return null;
    var span = function (h) {
      c.half = h;
      aim(c, p);
      return c.stats.miss ? 0 : c.stats.acrossKm;     // a miss covers nothing
    };
    if (span(MIN_HALF) >= targetKm) return { half: c.half, got: c.stats.acrossKm, hit: 'min' };
    if (span(MAX_HALF) <= targetKm) return { half: c.half, got: c.stats.acrossKm, hit: 'max' };
    var lo = MIN_HALF, hi = MAX_HALF;
    for (var i = 0; i < 30; i++) {
      var mid = (lo + hi) / 2;
      if (span(mid) < targetKm) lo = mid; else hi = mid;
    }
    span((lo + hi) / 2);
    return { half: c.half, got: c.stats.acrossKm, hit: null };
  }

  global.SandboxCone = {
    init: init, sync: sync, add: add, drop: drop, set: set, refresh: refresh,
    find: find, aimAt: aimAt, setStare: setStare, clearStare: clearStare, fitSpan: fitSpan,
    list:     function () { return cones.slice(); },
    selected: function () { return selected; },
    select:   function (uid) { var c = find(uid); if (c) selected = c; return c; },
    dragging: function () { return !!drag.c; },
    LIMITS: { MIN_HALF: MIN_HALF, MAX_HALF: MAX_HALF, MAX_TILT: MAX_TILT }
  };
})(window);

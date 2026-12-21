/* globe-tiles.js — deep-zoom satellite imagery for a globe.gl globe.
   ──────────────────────────────────────────────────────────────────────────
   A globe.gl globe wears one texture. That is right for framing a planet and
   useless past a point: zooming in magnifies the same pixels, so the view gets
   bigger and not better, and a zoom that resolves nothing reads as a zoom that
   has stopped working.

   This swaps the texture for Esri World Imagery tiles below a threshold
   altitude, choosing the tile zoom from the camera's own height, so the detail
   actually increases as you close in. The Sandbox page proved the approach;
   this is that code lifted into a module so a second page can have it without
   a second copy of its traps.

   Use:
       var tiles = NazarTiles.attach(globe, { onLabel: fn });
       controls.addEventListener('change', function () {
         tiles.update(globe.pointOfView(), altitudeKm);
       });

   `attach` adds the tile layer to the globe's own chain, so call it before
   anything that depends on the layer being configured. `update` is cheap to
   call on every camera change: it rebuilds nothing unless the visible patch
   has actually changed.

   Three traps, all of which bit in the original and are handled here:

     * tileAltitude is in EARTH RADII, not globe units. 0.0016 raises the
       imagery 10.2 km — above the camera for the deepest levels, so the globe
       goes blank because the view is under the shell looking at its back.
       0.00002 is 127 m, which clears the surface with room to spare; the
       z-fighting it leaves is handled by polygon offset, not by a gap.

     * globe.gl drops a tile's mesh from its group when the tile leaves view
       but leaves the geometry allocated. 70 pans at depth ran the count to
       2,996 against 100 tiles on screen — a slow leak, but unbounded, which
       defeats the point of capping the texture cache. The group is swept
       after every update.

     * globe.gl builds its camera with near = 0.1 units, which is 6.4 km.
       Below that altitude the surface - and every marker on it, and these
       tiles - falls inside the near plane and is clipped away. minDistance
       does not help: the frustum is the real floor on how close a globe.gl
       globe can get. `update` therefore walks the near plane down with the
       camera, which is why camera tuning lives in here rather than being
       left to each caller to remember.

     * Tiles are held as STABLE per-tile data objects. globe.gl's tilesData
       joins on object identity, so rebuilding the array each pan makes every
       tile free and re-upload its texture.
   ────────────────────────────────────────────────────────────────────────── */
(function (global) {
  'use strict';

  var TILE_URL = 'https://server.arcgisonline.com/ArcGIS/rest/services/' +
                 'World_Imagery/MapServer/tile/{z}/{y}/{x}';
  var CREDIT = 'Imagery \u00a9 Esri, Maxar, Earthstar Geographics';

  var DEFAULTS = {
    onKm: 1200,        // above this the base texture is fine
    maxTiles: 180,     // draw budget; the zoom drops rather than exceed it
    cacheMax: 320,     // ~80 MB of video memory held at most
    zMin: 2,
    zMax: 18,
    spread: 1.6,       // cover this much more ground than is strictly visible
    tuneCamera: true,  // walk the near plane and the drag rate down with it
    rotGain: 2.5,      // canvas-heights of ground a full-height drag covers
    rotMax: 0.9        // ...capped, so the far view keeps its stock feel
  };

  var GLOBE_R = 100, EARTH_KM = 6371;

  function clamp(v, lo, hi) { return v < lo ? lo : v > hi ? hi : v; }

  // Web Mercator tile arithmetic.
  function lon2x(lon, z) { return Math.floor((lon + 180) / 360 * Math.pow(2, z)); }
  function lat2y(lat, z) {
    var r = lat * Math.PI / 180;
    return Math.floor((1 - Math.log(Math.tan(r) + 1 / Math.cos(r)) / Math.PI) / 2 * Math.pow(2, z));
  }
  function y2lat(y, z) {
    var n = Math.PI - 2 * Math.PI * y / Math.pow(2, z);
    return 180 / Math.PI * Math.atan(0.5 * (Math.exp(n) - Math.exp(-n)));
  }

  function attach(globe, opts) {
    opts = opts || {};
    var cfg = {};
    Object.keys(DEFAULTS).forEach(function (k) {
      cfg[k] = opts[k] != null ? opts[k] : DEFAULTS[k];
    });
    var THREE = global.THREE || global.__THREE__;
    if (!THREE) throw new Error('globe-tiles: THREE is not on window');

    var tiles = Object.create(null), use = 0, loader = null;
    var lastKey = '', tileGroup = null, tileGeo = new Set();

    function label(s) { if (opts.onLabel) opts.onLabel(s); }

    // 156543 m/px is the equatorial resolution at z = 0; a ~50 degree field of
    // view puts roughly 0.93 x altKm of ground across the viewport, so matching
    // a 256 px tile to 256 screen pixels gives z = log2(168326 / altKm).
    function zoomForAlt(altKm) {
      return clamp(Math.round(Math.log2(168326 / Math.max(altKm, 0.5))), cfg.zMin, cfg.zMax);
    }

    function entry(z, x, y) {
      var key = z + '/' + x + '/' + y, e = tiles[key];
      if (e) { e.used = ++use; return e; }
      if (!loader) loader = new THREE.TextureLoader();
      var tex = loader.load(TILE_URL.replace('{z}', z).replace('{x}', x).replace('{y}', y));
      tex.colorSpace = THREE.SRGBColorSpace;
      tex.generateMipmaps = false;          // a 256px tile is replaced by a
      tex.minFilter = THREE.LinearFilter;   // deeper one rather than minified
      var mat = new THREE.MeshBasicMaterial({
        // Unlit: the imagery already carries the sun's own shading, and a lit
        // material would darken whichever half of the globe faces away.
        map: tex, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2
      });
      mat.userData.nazarTile = true;        // how the sweep finds the group
      e = tiles[key] = { key: key, tex: tex, mat: mat, used: ++use, data: null };
      return e;
    }

    function sweepGeometries() {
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

    // Every eviction is a fresh trip to the tile server if the view comes
    // back, so the cache is generous - but it cannot be unbounded: at 256 KB
    // per 256x256 tile, exploring the deepest levels climbs past a gigabyte.
    function evict(live) {
      var keys = Object.keys(tiles);
      if (keys.length <= cfg.cacheMax) return 0;
      keys.sort(function (a, b) { return tiles[a].used - tiles[b].used; });
      var drop = keys.length - cfg.cacheMax, n = 0;
      for (var i = 0; i < keys.length && n < drop; i++) {
        if (live[keys[i]]) continue;        // never evict what is on screen
        tiles[keys[i]].tex.dispose();
        tiles[keys[i]].mat.dispose();
        delete tiles[keys[i]];
        n++;
      }
      return n;
    }

    function clear() {
      if (!lastKey) return;
      lastKey = '';
      globe.tilesData([]);
      sweepGeometries();
      label('base texture');
    }

    // OrbitControls turns a drag into an angle without reference to how far
    // away the camera is: the same inch of mouse travel sweeps the same
    // degrees at 70,000 km as at 1 km, and on the ground a degree is 111 km
    // either way. What the hand expects is to drag the GROUND - a pixel of
    // cursor travel moving the surface about a pixel. Through OrbitControls'
    // own conversion (a full-canvas-height drag sweeps 2*pi*rotateSpeed
    // radians) that is rotateSpeed = altitude * tan(fov/2) / (pi * R):
    // LINEAR in altitude, and independent of the window size.
    function tuneCamera(altKm) {
      var cam = globe.camera(), controls = globe.controls();
      var d = GLOBE_R * (1 + altKm / EARTH_KM);
      var near = clamp((d - GLOBE_R) * 0.08, 0.00002, 0.1);
      if (cam.near !== near) { cam.near = near; cam.updateProjectionMatrix(); }
      if (controls) {
        controls.rotateSpeed = clamp(
          cfg.rotGain * altKm * Math.tan(cam.fov * Math.PI / 360) / (Math.PI * EARTH_KM),
          1e-6, cfg.rotMax);
      }
    }

    function update(pov, altKm) {
      if (!pov || !isFinite(altKm)) return;
      if (cfg.tuneCamera) tuneCamera(altKm);
      if (altKm > cfg.onKm) { clear(); return; }

      var z = zoomForAlt(altKm), box;
      for (;;) {
        var span = cfg.spread * altKm;
        var dLat = clamp((span / 2) / 111.32, 0.0001, 85);
        var dLon = clamp(dLat / Math.max(Math.cos(pov.lat * Math.PI / 180), 0.02), 0.0001, 180);
        var y0 = lat2y(clamp(pov.lat + dLat, -85, 85), z);
        var y1 = lat2y(clamp(pov.lat - dLat, -85, 85), z);
        var x0 = lon2x(pov.lng - dLon, z), x1 = lon2x(pov.lng + dLon, z);
        var n = Math.pow(2, z);
        if (x1 - x0 + 1 > n) { x0 = 0; x1 = n - 1; }
        if ((x1 - x0 + 1) * (y1 - y0 + 1) <= cfg.maxTiles || z <= cfg.zMin) {
          box = { x0: x0, x1: x1, y0: y0, y1: y1, n: n };
          break;
        }
        z--;
      }

      var key = z + ':' + box.x0 + ',' + box.x1 + ',' + box.y0 + ',' + box.y1;
      if (key === lastKey) return;          // same patch - don't rebuild
      lastKey = key;

      var out = [], live = Object.create(null), w = 360 / box.n;
      for (var y = Math.max(box.y0, 0); y <= Math.min(box.y1, box.n - 1); y++) {
        var top = y2lat(y, z), bot = y2lat(y + 1, z);
        for (var x = box.x0; x <= box.x1; x++) {
          var xi = ((x % box.n) + box.n) % box.n;     // wrap across the date line
          var e = entry(z, xi, y);
          // Same tile, same object, every time it is asked for - which is what
          // lets globe.gl keep the mesh it already built.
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
      sweepGeometries();
      evict(live);
      label('tiles z' + z + ' \u00b7 ' + out.length);
    }

    globe
      .tilesData([])
      .tileLat(function (d) { return d.lat; })
      .tileLng(function (d) { return d.lon; })
      .tileWidth(function (d) { return d.w; })
      .tileHeight(function (d) { return d.h; })
      .tileAltitude(0.00002)               // earth radii - see the header
      .tileCurvatureResolution(4)
      .tileMaterial(function (d) { return tiles[d.key] ? tiles[d.key].mat : null; })
      .tilesTransitionDuration(0);

    return {
      update: update,
      tuneCamera: tuneCamera,
      clear: clear,
      credit: CREDIT,
      onKm: cfg.onKm,
      stats: function () {
        return { cached: Object.keys(tiles).length, geometries: tileGeo.size };
      }
    };
  }

  global.NazarTiles = { attach: attach, credit: CREDIT };
})(window);

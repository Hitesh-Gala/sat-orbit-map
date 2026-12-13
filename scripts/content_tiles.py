# -*- coding: utf-8 -*-
"""Content for docs/NAZAR-Sandbox-Tiles.pdf.

Layout lives in gen_tiles_pdf.py; this module is only the words, the tables and
the code extracts.  compose() is handed that module's globals so the builders
(P, H2, CODE, TABLE, NOTE, FAQ ...) can be called plainly.

Note for editors: every builder except CODE renders through reportlab's
Paragraph, which parses its text as markup - so & < > must be written &amp;
&lt; &gt; here.  CODE undoes those three, so code extracts are written
literally.  The built-in fonts are WinAnsi only: no arrows, no emoji.  Write
-> and <=.
"""


def compose(g):
    P, H2, H3, CODE = g['P'], g['H2'], g['H3'], g['CODE']
    NOTE, TABLE, FAQ, PART = g['NOTE'], g['TABLE'], g['FAQ'], g['PART']
    BULLETS, GAP, story = g['BULLETS'], g['GAP'], g['story']
    S, PageBreak = g['S'], g['PageBreak']
    NextPageTemplate = g['NextPageTemplate']
    TableOfContents, ParagraphStyle = g['TableOfContents'], g['ParagraphStyle']
    Paragraph = g['Paragraph']
    MUTED, INK = g['MUTED'], g['INK']

    # ------------------------------------------------------------------ front
    # Leave the cover template behind, or its dark full-bleed artwork is
    # painted under the front matter too - which it was, for five pages.
    story.append(NextPageTemplate('plain'))
    story.append(PageBreak())
    P('What this note answers', 'lead')
    P('The Sandbox globe at <font name="Courier">sandbox.html</font> zooms from '
      '70,000&nbsp;km down to about a kilometre - seventeen steps, the last of '
      'which shows individual buildings. Every other globe on NAZAR stops being '
      'useful thousands of kilometres higher up. This note explains the one '
      'subsystem that makes the difference, and what it costs.')
    GAP(2)
    TABLE(['The question', 'Answered in'],
          [['How the globe was expanded into map tiles', 'Part 1, and section 3.3'],
           ['What sources are used', 'Part 2'],
           ['What the specific part of the code does', 'Part 3 - function by function'],
           ['What the compute costs are, against the plain globes used elsewhere '
            'on the site', 'Part 4 - all figures measured'],
           ['Where the computation takes place', 'Sections 5.1 and 5.2'],
           ['Where the zoomed-in maps are stored - local machine, a server, or '
            'fetched at the time of the call', 'Section 5.3, and the walkthrough in 5.4'],
           ['Exactly where the source of the maps is', 'Sections 2.1 and 2.2']],
          [110, 55])
    GAP(4)
    NOTE('plain',
         'Short version. The other globes paint the Earth with one picture, about '
         '9.8&nbsp;km to the pixel, which is why they turn to mush close up. The '
         'Sandbox instead fetches small squares of real satellite photography from '
         'Esri\'s World Imagery service, choosing how fine a square to ask for '
         'from how close the camera is, and lays them on the sphere where they '
         'belong. Nothing is stored in the repository or written to the visitor\'s '
         'disk by the site: each square is fetched from Esri\'s servers at the '
         'moment the view needs it, and the browser keeps it for a day. The cost '
         'is network and video memory, not processing - it is about five hundred '
         'times cheaper in CPU than what the God Mode globe already does every '
         'few seconds.')

    story.append(PageBreak())
    P('Contents', 'lead')
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle('t0', fontName='Helvetica-Bold', fontSize=10.6, leading=19,
                       textColor=INK, spaceBefore=7),
        ParagraphStyle('t1', fontName='Helvetica', fontSize=9.4, leading=15,
                       textColor=MUTED, leftIndent=13),
    ]
    story.append(toc)

    # ================================================================== PART 1
    PART(1, 'One picture of the Earth is about 9.8 kilometres to the pixel. '
            'Here is what that means, and what replaced it.')

    H2('1.1', 'What every other globe on the site does')
    P('Every globe on NAZAR - the home page, God Mode, Sats-by-Ops, the Debris '
      'Tracker, Mirror Globe, Game of Cones - is a globe.gl sphere wearing three '
      'images:')
    GAP(1)
    TABLE(['Image', 'Size', 'What it is for', 'Download', 'Video memory'],
          [['earth-blue-marble.jpg', '4096 x 2048', 'the colour of the ground',
            '1,428 KB', '32 MB'],
           ['earth-topology.png', '2048 x 1024', 'a bump map for relief shading',
            '369 KB', '8 MB'],
           ['night-sky.png', '4096 x 2048', 'the starfield behind everything',
            '883 KB', '32 MB']],
          [40, 22, 50, 22, 26],
          mono_cols=(0,),
          caption='The three textures every NAZAR globe loads, measured by '
                  'fetching them and decoding them in the browser. Video memory '
                  'is width x height x 4 bytes.')
    P('All three come from the <font name="Courier">three-globe</font> package\'s '
      'own example assets, served from the unpkg CDN. The colour image is a NASA '
      'Blue Marble composite. It is a good picture of the Earth, and at the '
      'altitudes those pages work at - hundreds to tens of thousands of '
      'kilometres - it is more than enough.')

    H2('1.2', 'The arithmetic that makes it fail close up')
    P('The Blue Marble image is 4,096 pixels wide and wraps the whole equator, '
      'which is 40,075&nbsp;km around. That is <b>9.8 kilometres of ground in '
      'every pixel</b>. A pixel covers Heathrow. A pixel covers the whole of '
      'Manhattan below Canal Street.')
    P('So the limit is not the camera or the renderer - it is that there is no '
      'more picture to show. Fly the camera to 20&nbsp;km above Paris on any of '
      'those pages and the screen fills with perhaps twenty of those pixels, '
      'smeared by the texture filter into coloured fog. The sphere is still '
      'geometrically perfect. There is simply no information in it at that scale.')
    NOTE('plain',
         'A useful way to hold it: a map\'s detail is fixed when the picture is '
         'made, not when it is looked at. Zooming a photograph does not add '
         'anything that was not captured. To get more detail you have to go and '
         'ask for a different, finer photograph of the smaller area - which is '
         'exactly what a tiled map does, and the whole of this note is about the '
         'machinery for asking.')

    H2('1.3', 'What a tiled, or "slippy", map is')
    P('The technique is the one behind every web map since Google Maps in 2005. '
      'Rather than one image of the world, the world is cut into a pyramid of '
      'square tiles, each 256 x 256 pixels:')
    BULLETS([
        '<b>Level 0</b> is one tile holding the entire Earth.',
        '<b>Level 1</b> is 2 x 2 = 4 tiles, each covering a quarter of it at the '
        'same 256 x 256 pixels - so twice the detail in each direction.',
        '<b>Level z</b> is 2<super>z</super> x 2<super>z</super> tiles. Each step '
        'down doubles the resolution and quadruples the number of tiles.',
        '<b>Level 17</b>, the deepest the Sandbox asks for, is about 17 billion '
        'tiles for the globe - of which the page ever fetches a few dozen.',
    ])
    P('That last point is the whole trick. The pyramid is unimaginably large, but '
      'a view only ever needs the handful of tiles under the camera at the one '
      'level that matches how close it is. Nobody stores the pyramid; it is '
      'generated and served by the imagery provider, and a client asks for tiles '
      'by address.')
    P('The addressing scheme is <b>Web Mercator</b>, formally EPSG:3857 - the '
      'projection in which every one of those tiles is a square and the maths from '
      'latitude and longitude to a tile number is a closed form. A tile is '
      'identified by three integers: <font name="Courier">z</font> for the level, '
      'then <font name="Courier">x</font> eastward and '
      '<font name="Courier">y</font> southward from the top-left corner of the '
      'world at that level.')

    H2('1.4', 'The three things that had to be cleared out of the way')
    P('globe.gl has had a <font name="Courier">tilesData</font> layer since well '
      'before version 2.32.0, which is the version NAZAR pins, and it does the '
      'hard part: given a list of tiles with a centre, a width and a height in '
      'degrees, it builds correctly curved patches of sphere and hangs a material '
      'on each. Confirming that layer existed at runtime is what made this '
      'approach viable at all. But three separate obstacles stood between "the '
      'layer exists" and "the globe zooms".')

    H3('The imagery shell floated 10 kilometres up')
    P('<font name="Courier">tileAltitude</font> is measured in <b>Earth '
      'radii</b>, not in globe.gl\'s internal units. A first guess of 0.0016 - '
      'which looks tiny - put the tiles 10.2&nbsp;km above the ground. For the '
      'deepest five zoom levels the camera was then <i>below</i> the imagery, '
      'looking at the back faces of the tiles, and the globe appeared to go blank. '
      'The diagnosis was arithmetic rather than inspection: the tile shell\'s '
      'radius came to 100.16 units against a camera distance of 100.0392.')
    P('The fix is 0.00002 Earth radii, about 127&nbsp;m, with the resulting '
      'z-fighting against the base sphere handled by a polygon offset on the '
      'material rather than by physical separation. Section 3.7 has the code.')

    H3('The near plane clipped the planet')
    P('globe.gl leaves the camera\'s near clipping plane at 0.1 units, and one '
      'unit is 63.71&nbsp;km, so the near plane sits <b>6.4&nbsp;km in front of '
      'the camera</b>. Descend to 2.5&nbsp;km and the entire Earth is nearer than '
      'that and is clipped away. This is the real ceiling on how far any globe.gl '
      'globe can zoom, and no <font name="Courier">minDistance</font> setting '
      'touches it. The near plane has to descend with the camera.')

    H3('Depth precision then ran out')
    P('Pulling the near plane in to metres while the starfield sits 50,000 units '
      'away gives a near-to-far ratio around 1.25 billion, which a normal depth '
      'buffer cannot resolve - surfaces flicker and punch through each other. The '
      'answer is a logarithmic depth buffer, and the catch is that it can only be '
      'requested when the renderer is constructed, not set afterwards.')
    CODE('''
globe = Globe({ rendererConfig: { logarithmicDepthBuffer: true, antialias: true } })
''', 'sandbox.js - the one place this can be turned on.')
    NOTE('gotcha',
         'All three of these failed the same way - a blank or flickering globe - '
         'and none of them was a bug in the tile code. If a tiled globe ever goes '
         'dark again, check in this order: is the camera below the tile shell '
         '(compare the shell radius against the camera distance), is the surface '
         'inside the near plane, and is the logarithmic depth buffer actually on. '
         '<font name="Courier">window.__sb</font> exposes the camera and the scene '
         'so all three can be read from the console.')

    # ================================================================== PART 2
    PART(2, 'Exactly which servers the pictures come from, who took them, '
            'and on what terms.')

    H2('2.1', 'The exact source of the imagery')
    P('Every tile the Sandbox displays is fetched from this one URL template:')
    CODE('''
https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}
''', 'sandbox.js, the TILE_URL constant.')
    P('That is Esri\'s <b>World Imagery</b> service, on Esri\'s own ArcGIS Online '
      'infrastructure at <font name="Courier">server.arcgisonline.com</font>. It '
      'is a public, keyless REST endpoint: no account, no token, no sign-up. A '
      'request is a plain HTTPS GET and the answer is a JPEG.')
    NOTE('gotcha',
         'The path order is <font name="Courier">{z}/{y}/{x}</font> - level, then '
         '<b>row, then column</b>. Most tile services, and almost every tutorial, '
         'use <font name="Courier">{z}/{x}/{y}</font>. Swapping them does not '
         'error; it quietly returns the wrong piece of the world, mirrored about '
         'the diagonal. The same template, in the same order, is already used by '
         '<font name="Courier">launch-map.js</font> elsewhere on NAZAR.')

    H2('2.2', 'What the service says about itself')
    P('The service publishes its own metadata, and the figures below were read '
      'from it rather than from documentation, by fetching:')
    CODE('''
https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer?f=json
''')
    TABLE(['Property', 'Value'],
          [['Tile size', '256 x 256 pixels'],
           ['Format', 'JPEG'],
           ['Projection', 'EPSG:3857 - Web Mercator '
            '(<font name="Courier">latestWkid 3857</font>)'],
           ['Levels published', '24, numbered 0 to 23'],
           ['Levels NAZAR asks for', '2 to 18 '
            '(<font name="Courier">TILE_Z_MIN</font>, '
            '<font name="Courier">TILE_Z_MAX</font>); in practice 7 to 17'],
           ['Capabilities', 'Map, Query, Data, Tilemap'],
           ['Cache header returned',
            '<font name="Courier">max-age=86400</font> - one day'],
           ['Stated credit', '"Source: Esri, Vantor, Earthstar Geographics, and '
            'the GIS User Community"']],
          [42, 123])
    P('Two things are worth drawing out. The service publishes <b>24</b> levels '
      'and the Sandbox only reaches 17 - so the limit on how far this globe zooms '
      'is NAZAR\'s, not the provider\'s, and there is headroom left. And the '
      'credit line names <b>Vantor</b>; it used to say Maxar. The on-screen '
      'attribution in <font name="Courier">sandbox.html</font> was corrected to '
      'match, because the credit is the provider\'s to set, not ours to remember.')

    H2('2.3', 'Who actually took the pictures')
    P('"Esri World Imagery" is an aggregation, not a single satellite. The '
      'service\'s own description sets out the layers, and the resolution you get '
      'depends entirely on where you are looking:')
    TABLE(['Where', 'Resolution', 'Source'],
          [['Worldwide, at small and middle scales', '15 m', 'TerraColor'],
           ['Select metropolitan areas worldwide', '0.3 m', 'Vantor'],
           ['United States, and parts of Western Europe', '0.5 m', 'Vantor'],
           ['The rest of the world', '1 m', 'Vantor'],
           ['Various, patchy, often the sharpest available', 'down to 0.03 m',
            'aerial photography contributed by the GIS User Community']],
          [62, 28, 75])
    P('This is why the deepest zoom over central Delhi or Paris resolves '
      'individual buildings, while the same zoom over empty ocean or the Sahara '
      'gives a flat wash - and why a tile over the Sahara came back at '
      '0.7&nbsp;KB against 26.4&nbsp;KB for one over Paris. The page is not '
      'degrading; the imagery underneath genuinely varies.')

    H2('2.4', 'Attribution, and the terms this relies on')
    P('The page carries a permanent on-screen credit, bottom-left, reading '
      '<i>Imagery &#169; Esri, Vantor, Earthstar Geographics</i>. That is not '
      'decoration - displaying the provider\'s attribution is the condition on '
      'which the service is usable this way, and it is the same arrangement every '
      'web map using these tiles operates under.')
    NOTE('why',
         'This is a free, keyless, public endpoint, used at the scale of one '
         'hobbyist site - not a contracted service with a quota. That is fine for '
         'what NAZAR is, and it is what Esri publishes the endpoint for. But it is '
         'worth being clear-eyed: there is no agreement here that guarantees '
         'availability, and no key to rotate if the terms change. If the endpoint '
         'ever stops answering, the Sandbox falls back to the base texture on its '
         'own - section 3.8 - and the rest of the page keeps working. If it were '
         'to carry real traffic, the right move would be a provider relationship '
         'with a key and a quota, or self-hosting (section 5.6).')

    H2('2.5', 'The other sources on the page, for completeness')
    TABLE(['What', 'Where it comes from', 'Fetched when'],
          [['Deep-zoom imagery tiles',
            'Esri World Imagery, <font name="Courier">server.arcgisonline.com</font>',
            'on demand, as the view moves'],
           ['Base Earth colour, relief and starfield',
            '<font name="Courier">three-globe</font> example assets on the unpkg CDN',
            'once, at page load'],
           ['globe.gl 2.32.0, three.js r157, satellite.js 5.0.0', 'unpkg CDN',
            'once, at page load'],
           ['The 35,693-object catalogue the search box reads',
            'this repository - <font name="Courier">data/spacetrack-gp.json</font>, '
            '<font name="Courier">data/spacetrack-other.json</font>, CelesTrak',
            'once, at page load']],
          [40, 72, 53])
    P('Only the first row is the subject of this note. It is also the only row '
      'that keeps talking to a third party after the page has finished loading - '
      'which matters for section 5.5.')

    # ================================================================== PART 3
    PART(3, 'The code, in the order it runs: pick a level, pick the tiles, '
            'fetch them, hold them, and let the camera get close enough to care.')

    H2('3.1', 'Where to look')
    P('All of it is in two files, both in the repository root, and there is no '
      'build step - what is in the file is what runs.')
    TABLE(['File', 'What it holds'],
          [['<font name="Courier">sandbox.js</font>',
            'the whole tile system: constants, '
            '<font name="Courier">zoomForAlt</font>, '
            '<font name="Courier">updateTiles</font>, the Web Mercator helpers, '
            '<font name="Courier">tileEntry</font>, '
            '<font name="Courier">evictTiles</font>, '
            '<font name="Courier">sweepTileGeometries</font>, and the camera work '
            'in <font name="Courier">onView</font>'],
           ['<font name="Courier">sandbox.html</font>',
            'the globe container, the control panel, the zoom slider and '
            'read-outs, and the imagery credit']],
          [38, 127])
    NOTE('gotcha',
         'The script tag carries a manual cache-buster, '
         '<font name="Courier">&lt;script src="sandbox.js?v=7"&gt;</font>. Bump '
         'that integer on every change to the file or browsers keep running the '
         'previous copy - silently, and the page will look as though the edit did '
         'nothing.')

    H2('3.2', 'Choosing how fine a tile to ask for')
    P('This is the decision the whole system turns on. Ask for too coarse a level '
      'and the view is blurred; too fine and you fetch hundreds of tiles to show '
      'one street.')
    CODE('''
// Altitude -> tile zoom.  156543 m/px is the equatorial resolution at
// z = 0; the camera's ~50 degree field of view puts roughly 0.93 x altKm
// of ground across the viewport, so matching a 256 px tile to 256 screen
// pixels gives z = log2(168326 / altKm).
function zoomForAlt(altKm) {
  return clamp(Math.round(Math.log2(168326 / Math.max(altKm, 0.5))), TILE_Z_MIN, TILE_Z_MAX);
}
''', 'sandbox.js')
    P('In words: halving the camera\'s altitude asks for one level deeper, which '
      'doubles the resolution - so the imagery stays matched to the screen the '
      'whole way down. The <font name="Courier">Math.max(altKm, 0.5)</font> '
      'guards against a division blowing up at the very bottom, and the clamp '
      'keeps the request inside what the service publishes.')
    P('Walking all seventeen zoom levels of the page confirms the ladder behaves '
      'as the formula says, and that it engages exactly where the panel text '
      'claims:')
    TABLE(['Level', 'Altitude', 'Tile level z', 'Ground per pixel',
           'What is legible'],
          [['0', '70,081 km', 'none - base texture', '9.8 km', 'continents'],
           ['3', '8,760 km', 'none - base texture', '9.8 km', 'countries'],
           ['5', '2,190 km', 'none - base texture', '9.8 km',
            'coastlines, weather systems'],
           ['6', '1,095 km', 'z7', '1,223 m', 'the tiles switch on here'],
           ['8', '274 km', 'z9', '306 m', 'cities as shapes'],
           ['10', '68 km', 'z11', '76 m', 'districts, large airports'],
           ['12', '17.1 km', 'z13', '19 m', 'street grid'],
           ['14', '4.3 km', 'z15', '4.8 m', 'city blocks, runways'],
           ['16', '1.07 km', 'z17', '1.2 m', 'individual buildings']],
          [14, 26, 36, 28, 61])
    P('The tiles come on at level 6 and not before, because '
      '<font name="Courier">TILE_ON_KM</font> is 1,200&nbsp;km: above that the '
      'base texture is as good as the tiles would be, and fetching them would be '
      'waste. At the bottom, z17 at 1.2&nbsp;m per pixel against the base '
      'texture\'s 9.8&nbsp;km is about <b>8,200 times finer in each '
      'direction</b>.')

    H2('3.3', 'Choosing which tiles, and not too many')
    P('With a level chosen, the page works out the rectangle of tile numbers '
      'under the camera. This is the function that actually expands the globe into '
      'tiles.')
    CODE('''
function updateTiles(pov, altKm) {
  if (altKm > TILE_ON_KM) {              // too high to be worth it
    if (lastTileKey) { ... globe.tilesData([]); setImgLabel('base texture'); }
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
    var x0 = lon2x(pov.lng - dLon, z),  x1 = lon2x(pov.lng + dLon, z);
    var n  = Math.pow(2, z);
    if (x1 - x0 + 1 > n) { x0 = 0; x1 = n - 1; }      // wraps the whole world
    var count = (x1 - x0 + 1) * (y1 - y0 + 1);
    if (count <= TILE_MAX || z <= TILE_Z_MIN) { box = {x0:x0, x1:x1, y0:y0, y1:y1, n:n}; break; }
    z--;                                  // too many - take a coarser level
  }
''', 'sandbox.js - choosing the level and the window (first half).')
    P('Four separate judgements are packed in there:')
    BULLETS([
        '<b>Fetch a margin, not just the view.</b> The window spans '
        '<font name="Courier">1.6 x altKm</font>, about sixty per cent more ground '
        'than is on screen, so a small drag moves into tiles that are already '
        'there instead of exposing bare base texture.',
        '<b>Longitude is corrected for latitude.</b> Degrees of longitude narrow '
        'towards the poles, so <font name="Courier">dLon</font> divides by '
        '<font name="Courier">cos(lat)</font>. Without this a view of Svalbard '
        'would fetch a sliver and a view of the equator a slab. The '
        '<font name="Courier">Math.max(..., 0.02)</font> stops that division '
        'exploding at the pole.',
        '<b>There is a hard budget.</b> If the window needs more than '
        '<font name="Courier">TILE_MAX</font> = 180 tiles the loop drops a zoom '
        'level and tries again. Detail is given up before the frame rate is. In '
        'practice the budget is never reached - measured counts run 49 to 100.',
        '<b>Mercator is clamped at 85 degrees.</b> The projection sends the poles '
        'to infinity, so the window is clipped there; the poles keep the base '
        'texture.',
    ])
    P('The second half turns those tile numbers into the objects globe.gl wants - '
      'one per tile, each with a centre in degrees and a size in degrees:')
    CODE('''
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
  setImgLabel('tiles z' + z + ' - ' + out.length);
''', 'sandbox.js - building the tile list (second half).')
    P('Note that a tile\'s height in degrees is '
      '<font name="Courier">top - bot</font>, computed from the projection, and is '
      '<i>not</i> equal to its width. Web Mercator tiles are square in the '
      'projection but not on the globe: at 60 degrees north a tile is half as tall '
      'in latitude as it is wide in longitude. Taking the width for the height '
      'would stretch the imagery progressively towards the poles.')
    P('The <font name="Courier">xi</font> line handles the date line. Panning '
      'east past 180 degrees produces tile numbers past the edge of the world; the '
      'modulo brings them round to the other side, so the imagery is continuous '
      'across the Pacific instead of stopping at a seam.')

    H2('3.4', 'Web Mercator, both directions')
    P('Three short functions, and the only real mathematics in the system. Going '
      'from a position to a tile number, and back from a tile edge to the latitude '
      'it sits at:')
    CODE('''
function lon2x(lon, z) { return Math.floor((lon + 180) / 360 * Math.pow(2, z)); }

function lat2y(lat, z) {
  var r = lat * Math.PI / 180;
  return Math.floor((1 - Math.log(Math.tan(r) + 1 / Math.cos(r)) / Math.PI) / 2 * Math.pow(2, z));
}

function y2lat(y, z) {
  var n = Math.PI - 2 * Math.PI * y / Math.pow(2, z);
  return 180 / Math.PI * Math.atan(0.5 * (Math.exp(n) - Math.exp(-n)))
}
''', 'sandbox.js')
    P('Longitude is the easy direction: it is linear, so it is a straight '
      'rescaling of -180...180 onto 0...2<super>z</super>. Latitude is not. The '
      'Mercator projection stretches north-south by 1/cos(latitude), and the '
      'inverse involves the hyperbolic functions - '
      '<font name="Courier">y2lat</font>\'s '
      '<font name="Courier">0.5 * (exp(n) - exp(-n))</font> is '
      '<font name="Courier">sinh(n)</font> written out, so the code needs no '
      'library.')
    NOTE('why',
         'These are not NAZAR\'s formulae - they are the standard Web Mercator '
         'tile equations that every slippy map uses, which is exactly why they are '
         'worth using unchanged. Any tile provider addressed this way will line '
         'up. It also means the imagery source can be swapped by editing one '
         'string: point <font name="Courier">TILE_URL</font> at a different '
         'service with the same scheme and everything else keeps working.')

    H2('3.5', 'Turning a tile address into something drawable')
    P('globe.gl asks for a material per tile. This is where the network request '
      'is actually set off:')
    CODE('''
function tileEntry(z, x, y) {
  var key = z + '/' + x + '/' + y, e = tiles[key];
  if (e) { e.used = ++tileUse; return e; }            // already held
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
''', 'sandbox.js')
    P('Four deliberate choices here, each with a visible consequence:')
    BULLETS([
        '<b><font name="Courier">loader.load()</font> is asynchronous and '
        'fire-and-forget.</b> It returns a texture object immediately and fills it '
        'in when the JPEG arrives. The tile is therefore drawn blank for a moment '
        'and then appears - which is why the globe fades in rather than stalling. '
        'No part of the page waits on the network.',
        '<b><font name="Courier">MeshBasicMaterial</font>, not a lit '
        'material.</b> The imagery already contains the sunlight that fell on the '
        'ground when the photograph was taken. Lighting it again would darken the '
        'night side of the globe to black and double the shadows on the day side.',
        '<b>Mipmaps off, linear filtering.</b> Mipmaps are pre-shrunk copies for '
        'when a texture is drawn smaller than it is. Here a tile is only ever '
        'drawn at roughly its own size, because when the camera pulls back the '
        'page switches to a coarser level instead. Generating them would cost a '
        'third more memory per tile and buy nothing.',
        '<b>Polygon offset.</b> The tiles sit only 127&nbsp;m above a sphere of '
        '6,371&nbsp;km. At that proportion the depth buffer cannot reliably tell '
        'which is in front, and the surface shimmers. The offset biases the tiles '
        'forward in depth only, without moving them in space - the fix for the '
        'problem in section 1.4 that does not reintroduce it.',
    ])

    H2('3.6', 'Holding the tiles - and the leak that was found here')
    P('Caching is not an optimisation in this system, it is the difference '
      'between usable and not: every tile dropped is a fresh HTTPS round trip if '
      'the view comes back. But a cache that only grows is a leak, and that is '
      'exactly what the first version of this code was.')
    NOTE('gotcha',
         'Measuring the system for this note is what turned the bug up. Twelve '
         'small pans at 20&nbsp;km altitude left <b>497 orphaned geometries and '
         '137 textures</b> allocated and unreachable - roughly 35&nbsp;MB of video '
         'memory for a few seconds of panning, climbing without limit. Seventy '
         'pans ran the geometry count to <b>2,996</b> against 100 tiles actually '
         'on screen. Both are fixed; the figures in Part 4 are from the fixed '
         'code, and this section describes what the fix was, because the cause is '
         'not obvious.')
    H3('Cause one: the data objects were rebuilt every time')
    P('globe.gl\'s tile layer joins its data to its meshes <b>on object '
      'identity</b>. Handing it a newly built object for a tile that is already on '
      'screen does not mean "keep that one" - it means "remove the old tile, add a '
      'new one", so the mesh and its geometry are torn down and rebuilt. Since the '
      'window is recomputed on every view change, almost every tile was being '
      'rebuilt on every frame of a drag.')
    P('The fix is the one data object per tile held in '
      '<font name="Courier">e.data</font> in section 3.3: ask for the same tile '
      'and you get the same object back, so the layer keeps the mesh it already '
      'has and only the genuinely new tiles cost anything.')
    H3('Cause two: nothing was ever disposed')
    P('Textures and materials were kept in plain dictionaries that only grew. '
      'They are now capped, evicted least-recently-used, and disposed properly - '
      'and a tile on screen is never evicted:')
    CODE('''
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
''', 'sandbox.js')
    P('<font name="Courier">TILE_CACHE_MAX</font> is 320 tiles. At 256&nbsp;KB of '
      'video memory each that is 80&nbsp;MB - chosen to sit alongside the '
      '72&nbsp;MB the three base textures already cost, so the page\'s total stays '
      'in the same bracket as every other globe on the site.')
    H3('Cause three: globe.gl leaves geometries behind')
    P('Even with identity fixed, the layer removes a mesh from its group when a '
      'tile leaves the view without disposing that mesh\'s geometry. Each is only '
      'a 12-vertex patch, so it is a slow leak rather than a fast one - but the '
      'point of capping the textures is that nothing grows without limit. The '
      'group is swept after every update:')
    CODE('''
var tileGroup = null, tileGeo = new Set();

function sweepTileGeometries() {
  if (!tileGroup) {              // find the layer's group once, by its material tag
    globe.scene().traverse(function (o) {
      if (!tileGroup && o.isMesh && o.material && o.material.userData &&
          o.material.userData.nazarTile && o.parent) { tileGroup = o.parent; }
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
''', 'sandbox.js')
    TABLE(['After 70 pans at z12', 'Before the fix', 'After the fix'],
          [['Live geometries', '2,996 and climbing', '101'],
           ['Texture cache', 'unbounded', '320, capped'],
           ['Video memory held', 'unbounded', 'about 80 MB'],
           ['Geometries per 12 pans', '+497, never freed',
            '+101, tracking what is visible']],
          [58, 54, 53],
          caption='Measured by driving the page through the same 70 pans before '
                  'and after, reading three.js\'s own renderer.info.memory.')

    H2('3.7', 'Letting the camera get close enough to matter')
    P('None of the above would be visible without the camera work, which runs in '
      '<font name="Courier">onView</font> on every view change. Three lines carry '
      'it:')
    CODE('''
  // the drag rate: linear in altitude, so a drag moves the same fraction
  // of the screen whether you are at 15,000 km or 1 km
  controls.rotateSpeed = clamp(
    ROT_GAIN * altKm * Math.tan(cam.fov * Math.PI / 360) / (Math.PI * EARTH_KM),
    1e-6, ROT_MAX);

  // the near plane descends with the camera, or the planet gets clipped
  var near = clamp((d - GLOBE_R) * 0.08, 0.00002, 0.1);
  if (cam.near !== near) { cam.near = near; cam.updateProjectionMatrix(); }

  updateTiles(pov, altKm);
''', 'sandbox.js - inside onView.')
    P('The near plane is the fix for section 1.4: eight per cent of the distance '
      'to the surface, so it is always comfortably in front of the camera and '
      'never in front of the Earth. At the deepest zoom it comes down to about '
      '200&nbsp;m, and the surface is no longer clipped.')
    P('The drag rate is a separate problem the deep zoom created. OrbitControls '
      'rotates by a fixed <i>angle</i> per pixel dragged, independent of how far '
      'away the camera is - so the same hand movement that nudged the globe at '
      '15,000&nbsp;km sent it skidding at 1&nbsp;km. Measured, a 100-pixel drag '
      'moved the view 223 screen-widths at the deepest level. Deriving the rate '
      'from the camera geometry makes it linear in altitude, and the canvas height '
      'cancels out. After the change the same drag moves a constant <b>0.313 '
      'screen-widths</b> from 15,290&nbsp;km all the way down to 1.07&nbsp;km, '
      'where it covers 312&nbsp;m of ground.')

    H2('3.8', 'The two things that stop it thrashing')
    P('<b>An early-out on the window.</b> '
      '<font name="Courier">updateTiles</font> builds a key from the level and the '
      'tile rectangle and returns immediately if it has not changed:')
    CODE('''
var key = z + ':' + box.x0 + ',' + box.x1 + ',' + box.y0 + ',' + box.y1;
if (key === lastTileKey) return;        // same patch - don't rebuild the layer
lastTileKey = key;
''')
    P('A drag only crosses into a new tile row every few hundred pixels, so most '
      'view changes - and <font name="Courier">onView</font> fires on all of them '
      '- do no tile work at all.')
    P('<b>A graceful way out.</b> Above 1,200&nbsp;km the layer is emptied and '
      'the read-out says "base texture". That is also what happens if the imagery '
      'never arrives: the tiles are drawn blank over a globe that still has its '
      'own texture, the satellite tracking and the TLE-Maker are untouched, and '
      'nothing throws. The Esri endpoint is an <b>enhancement, not a '
      'dependency</b>.')

    # ================================================================== PART 4
    PART(4, 'Every figure here was measured against the running page on '
            '13 December 2026, with the method stated so it can be re-run.')

    H2('4.1', 'How these were measured')
    P('Nothing in this part is estimated. The page exposes a test handle, '
      '<font name="Courier">window.__sb</font>, which was driven from the browser '
      'console to put the camera at known altitudes and read the results back. '
      'Four instruments:')
    BULLETS([
        '<b>Draw calls and triangles</b> - three.js\'s own '
        '<font name="Courier">renderer.info</font>, plus, for pages that do not '
        'expose their renderer, wrapping the WebGL context\'s '
        '<font name="Courier">drawElements</font> and '
        '<font name="Courier">drawArrays</font> and counting over 60 real frames.',
        '<b>Memory</b> - <font name="Courier">renderer.info.memory</font> for '
        'geometries and textures, and the cache\'s own size for tiles held.',
        '<b>Network</b> - the Performance API for request counts and latency. '
        'Sizes had to be measured by fetching tiles directly, because the service '
        'does not send <font name="Courier">Timing-Allow-Origin</font> and so '
        'hides byte counts from cross-origin timing entries.',
        '<b>CPU</b> - <font name="Courier">performance.now()</font> around the '
        'actual work.',
    ])

    H2('4.2', 'Drawing: what the GPU is asked to do')
    TABLE(['Page and view', 'Draw calls per frame', 'Triangles',
           'Tiles on screen'],
          [['Sandbox, far view - no tiles', '3', '23,160', '0'],
           ['Sandbox, z12 - tiles on', '51', '23,520', '100'],
           ['Sandbox, z16 - tiles on', '45', '23,592', '81'],
           ['God Mode (<font name="Courier">viz3d.html</font>), 20,000 satellites',
            '4', 'instanced', 'n/a']],
          [66, 34, 30, 32],
          caption='Draw calls counted over 60 frames by wrapping the WebGL '
                  'context. Triangles from renderer.info.')
    P('Two conclusions, and the second is the surprising one.')
    P('The tile layer costs about <b>+45 draw calls</b> - one per visible tile, '
      'since each carries its own texture and so cannot be batched. In absolute '
      'terms this is nothing: a draw-call budget on even modest hardware is in the '
      'thousands, and 51 is in the same bracket as the three the plain globe uses. '
      'It is not free, but it is not close to a limit either.')
    P('Geometrically the tiles are <b>almost free</b> - about 400 extra triangles '
      'on 23,160, under two per cent. Each tile is a 12-vertex patch of sphere. '
      'The cost of tiled imagery is emphatically not geometry.')
    P('And God Mode, with twenty thousand satellites, runs <b>four</b> draw calls, '
      'because an <font name="Courier">InstancedMesh</font> puts them all in one. '
      'Draw calls are a poor way to compare these two pages - what they spend '
      'their time on is not the same thing at all, which is the next section.')

    H2('4.3', 'Processing: the comparison that actually matters')
    P('The honest answer to "what do the zoomed-in maps cost in compute, against '
      'the generic globe elsewhere" is that <b>they cost dramatically less</b>, '
      'because the other globes\' expense was never drawing - it is SGP4.')
    TABLE(['Work', 'Time', 'How often'],
          [['Tile layer rebuild - '
            '<font name="Courier">globe.tilesData()</font> with 42 tiles',
            '0.1 ms', 'only when the tile window changes'],
           ['Tile geometry sweep - '
            '<font name="Courier">sweepTileGeometries()</font>',
            '3.6 ms', 'once per tile-window change'],
           ['<b>Total tile cost per view change</b>', '<b>under 4 ms</b>',
            'and most view changes skip it entirely (3.8)'],
           ['Building 16,000 satellite records from TLEs', '472 ms',
            'once, at page load'],
           ['<b>One SGP4 sweep over 16,000 satellites</b>', '<b>1,976 ms</b>',
            'every refresh on the InstancedMesh globes'],
           ['SGP4 for one satellite', '0.124 ms', '-']],
          [74, 28, 60],
          caption='Measured with performance.now() around the real work, in the '
                  'same browser, on the same machine, within minutes of each '
                  'other.')
    NOTE('plain',
         'A full propagation sweep of the catalogue costs about <b>two '
         'seconds</b> of processing. The entire tile system costs about <b>four '
         'milliseconds</b>, and only when the view crosses into new tiles. The '
         'deep-zoom imagery is roughly <b>five hundred times cheaper in CPU</b> '
         'than the satellite propagation those other globes were already doing, '
         'and the Sandbox does none of that propagation unless the user places an '
         'object. In processing terms the Sandbox is the <i>lightest</i> globe on '
         'the site, not the heaviest.')
    P('This is why God Mode and Sats-by-Ops chunk their propagation across frames '
      'rather than doing it in one go - two seconds in one block would freeze the '
      'tab. The tile system needs no such machinery, because four milliseconds '
      'fits inside a frame.')

    H2('4.4', 'Network: the real cost, and where it lands')
    P('This is where tiled imagery is genuinely expensive, and it is paid in '
      'round trips rather than bytes.')
    TABLE(['Measurement', 'Value'],
          [['Tile size, mean of eight sampled tiles', '11.6 KB'],
           ['Smallest sampled - z12 over the Sahara', '0.7 KB'],
           ['Largest sampled - z9 over Paris', '26.4 KB'],
           ['Format', 'JPEG'],
           ['Requests for one fresh deep view', '100'],
           ['Bytes for that view, at the mean', 'about 1.2 MB'],
           ['Latency, direct fetch', '32 to 300 ms'],
           ['Latency, median in page while loading 100 tiles', '457 ms'],
           ['Cache lifetime the service grants',
            '24 hours (<font name="Courier">max-age=86400</font>)']],
          [78, 87])
    P('For comparison, the three base textures every NAZAR globe loads come to '
      '<b>2.6&nbsp;MB</b>, paid once at page load. A fresh deep view of the '
      'Sandbox costs roughly half that - but it is paid again each time the user '
      'travels somewhere new, in a hundred separate requests rather than three.')
    NOTE('why',
         'The hundred-request shape is the thing to understand, not the megabyte. '
         'Bandwidth is cheap and the tiles are small; what the user actually '
         'perceives is the 457&nbsp;ms median latency while a hundred requests '
         'queue against one host. That is why the window deliberately over-fetches '
         '(3.3), why the cache is generous at 320 tiles, and why mipmaps are off - '
         'all three exist to avoid asking again. The expensive thing is the '
         'asking.')

    H2('4.5', 'Memory')
    TABLE(['What', 'Video memory'],
          [['One tile - 256 x 256, RGBA, no mipmaps', '256 KB'],
           ['Tiles on screen at a deep zoom, 64 to 100', '16 to 25 MB'],
           ['The cache at its cap, 320 tiles', '80 MB'],
           ['<b>Tile system, worst case</b>', '<b>80 MB</b>'],
           ['Blue Marble base texture, 4096 x 2048', '32 MB'],
           ['Starfield, 4096 x 2048', '32 MB'],
           ['Relief bump map, 2048 x 1024', '8 MB'],
           ['<b>The three base textures every NAZAR globe loads</b>',
            '<b>72 MB</b>']],
          [108, 57])
    P('So at its fullest the tile cache costs about what the base textures the '
      'site already loads everywhere cost - 80&nbsp;MB against 72&nbsp;MB. The '
      'Sandbox holds both, so its ceiling is roughly 152&nbsp;MB of video memory '
      'against 72&nbsp;MB for a plain globe: <b>a bit over twice</b>, for eight '
      'thousand times the detail. That is the trade, stated plainly.')

    H2('4.6', 'The caveats, stated honestly')
    BULLETS([
        '<b>The first visit to any area is slow.</b> A hundred requests at a '
        '457&nbsp;ms median is a visible fade-in, not an instant one. Returning '
        'within 24 hours is fast, because the browser answers from its own cache '
        'without touching the network.',
        '<b>Eviction means re-fetching.</b> Past 320 tiles, revisiting somewhere '
        'costs the round trips again. Raising the cap trades video memory for '
        'fewer requests; 320 is a judgement, not a measurement.',
        '<b>It is not usable offline, and it is not in the repository.</b> Pull '
        'the network and the Sandbox falls back to the base texture. Every other '
        'globe on NAZAR keeps working from bundled data.',
        '<b>Mobile data.</b> A megabyte per new area is not nothing on a metered '
        'connection, and the page does not currently warn or offer a lower cap.',
        '<b>The deepest detail is not uniform.</b> Section 2.3 - metropolitan '
        'areas resolve buildings, open ocean and desert do not. Nothing is wrong '
        'when that happens.',
        '<b>There is no agreement behind the endpoint.</b> Section 2.4 - it is a '
        'free public service used politely, and if it changes the Sandbox degrades '
        'rather than breaks.',
    ])

    H2('4.7', 'The cost, in one table')
    TABLE(['', 'A plain NAZAR globe', 'The Sandbox with tiles'],
          [['Draw calls per frame', '3 to 4', '45 to 51'],
           ['Triangles', '23,160', '23,520'],
           ['Per-view CPU', 'none for drawing; up to 1,976 ms per SGP4 sweep',
            'under 4 ms, and usually skipped'],
           ['Video memory', '72 MB', '72 + up to 80 MB'],
           ['Network after load', 'none',
            'about 1.2 MB per new area, in roughly 100 requests'],
           ['Best ground resolution', '9.8 km per pixel', '1.2 m per pixel'],
           ['Works offline', 'yes', 'no - falls back to the base texture']],
          [40, 62, 63])

    # ================================================================== PART 5
    PART(5, 'There is no server. Here is what that means for where the work '
            'happens and where the pictures actually live.')

    H2('5.1', 'There is no server, and that is the key fact')
    P('NAZAR is a <b>static site</b>. GitHub Pages serves finished files - HTML, '
      'CSS, JavaScript, JSON - from the <font name="Courier">main</font> branch of '
      '<font name="Courier">Hitesh-Gala/sat-orbit-map</font>. There is no backend, '
      'no API of our own, no database, and nothing that can run code on our behalf '
      'anywhere. There is no build step either: the file in the repository is the '
      'file the browser runs.')
    P('Everything in Part 3 therefore runs in <b>the visitor\'s browser</b>, on '
      'the visitor\'s machine, and nowhere else. GitHub Pages\'s only involvement '
      'in the tile system is handing over <font name="Courier">sandbox.js</font> '
      'once, at page load. After that it is not in the loop at all - the browser '
      'talks to Esri directly.')

    H2('5.2', 'Where each piece of the work happens')
    TABLE(['The work', 'Runs where', 'On what'],
          [['Deciding the zoom level and which tiles are needed '
            '(<font name="Courier">zoomForAlt</font>, '
            '<font name="Courier">updateTiles</font>)',
            'visitor\'s browser', 'CPU, under 4 ms'],
           ['Requesting the tiles', 'visitor\'s browser',
            'the network stack; the browser\'s own HTTP cache answers first if it '
            'can'],
           ['Rendering the tile pyramid itself - cutting the world up, storing '
            'it, serving it', '<b>Esri\'s servers</b>',
            'theirs entirely; nothing of ours'],
           ['Decoding the JPEGs and uploading them to the graphics card',
            'visitor\'s browser', 'CPU, then video memory'],
           ['Building the curved tile patches and drawing them',
            'visitor\'s browser', 'three.js on the GPU, 45 to 51 draw calls'],
           ['Serving sandbox.js and the catalogue', 'GitHub Pages',
            'once, at page load']],
          [52, 38, 75])
    NOTE('plain',
         'The heavy lifting of a tiled map - photographing the Earth, processing '
         'it, cutting it into seventeen billion squares and serving them worldwide '
         '- is done by Esri, and was done before anyone opened this page. '
         'NAZAR\'s share is the arithmetic that works out which few dozen squares '
         'to ask for, which costs under four milliseconds. That asymmetry is the '
         'whole reason a zero-budget static site can have a deep-zoom globe at '
         'all.')

    H2('5.3', 'Where the zoomed-in maps are stored')
    P('This question has a precise answer, and it is worth being exact because '
      'three plausible answers are all wrong.')
    BULLETS([
        '<b>Not in the repository.</b> There is no imagery in '
        '<font name="Courier">sat-orbit-map</font> and there never will be - the '
        'full pyramid to level 17 is petabytes, and even a single city at that '
        'depth would dwarf the repository. Search '
        '<font name="Courier">data/</font> and you will find TLEs, catalogues and '
        'credited photographs, but no map tiles.',
        '<b>Not on the visitor\'s machine, in any lasting sense.</b> Nothing is '
        'downloaded to disk by the site, and nothing is written to localStorage or '
        'IndexedDB. The browser\'s ordinary HTTP cache may hold a tile for the 24 '
        'hours the service grants, and the browser clears that on its own terms.',
        '<b>Not on any server of ours.</b> There is no server of ours.',
        '<b>They are fetched from Esri at the moment the view needs them</b> - '
        'which is to say, at the time of the function call, exactly as the '
        'question supposes. <font name="Courier">tileEntry()</font> is called, '
        '<font name="Courier">TextureLoader.load()</font> issues an HTTPS GET, and '
        'the tile arrives a few hundred milliseconds later.',
    ])
    P('Once fetched, a tile is held in two places, both temporary and both on the '
      'visitor\'s machine:')
    TABLE(['Where', 'What it holds', 'How long', 'Capacity'],
          [['The browser\'s HTTP cache', 'the compressed JPEG',
            'up to 24 hours, per '
            '<font name="Courier">max-age=86400</font>',
            'the browser\'s own, shared with every site'],
           ['<font name="Courier">tiles[]</font> in '
            '<font name="Courier">sandbox.js</font>',
            'the decoded texture and its material, ready to draw',
            'until evicted, or until the page is closed',
            '320 tiles, about 80 MB']],
          [40, 42, 42, 41])
    P('Both are volatile. Reload the page and the in-page cache is gone entirely; '
      'the HTTP cache may spare the round trips for a day. Nothing survives beyond '
      'that, and nothing accumulates on the visitor\'s disk because of NAZAR.')

    H2('5.4', 'One tile, end to end')
    P('Following a single tile from a mouse movement to the screen ties the whole '
      'note together:')
    CODE('''
 1. The user drags or zooms.                             [visitor's machine]
 2. OrbitControls fires 'change' -> onView().            [visitor's browser, CPU]
 3. onView computes altitude, sets the drag rate and
    the near plane, then calls updateTiles().            [under 1 ms]
 4. zoomForAlt(17.1 km) -> z13.  The tile window is
    computed; the key differs from lastTileKey, so
    work proceeds.                                       [sub-millisecond]
 5. For each tile, tileEntry(13, x, y):
      - already in tiles[]?  ->  reuse; no network.      [the common case]
      - new?  ->  TextureLoader.load(url)                [an HTTPS GET is issued]
 6. The browser checks its own HTTP cache.
      - hit  ->  served locally, no network at all.
      - miss ->  HTTPS to server.arcgisonline.com.       [leaves the machine HERE]
 7. Esri serves a 256x256 JPEG, ~11.6 KB, from its CDN.  [Esri's infrastructure]
 8. The browser decodes it; three.js uploads it to the
    graphics card as a 256 KB RGBA texture.              [visitor's GPU memory]
 9. globe.tilesData(out) hands the layer the tile list;
    it builds a 12-vertex curved patch per tile.         [0.1 ms for 42 tiles]
10. The patch is drawn, unlit, 127 m above the sphere,
    biased forward in depth.                             [one draw call]
11. evictTiles() disposes the least recently used tiles
    beyond 320, never one that is on screen.             [bounded at ~80 MB]
''', 'The life of one tile. Step 6 is the only point at which anything leaves '
     'the visitor\'s machine, and step 7 the only third party involved.')

    H2('5.5', 'What this means in practice')
    BULLETS([
        '<b>The visitor\'s browser talks to Esri directly, and Esri sees it.</b> '
        'Each tile request carries the visitor\'s IP address and, in the URL '
        'itself, the exact tile - which is to say <i>precisely where on Earth they '
        'are looking, and how closely</i>. This is inherent to every web map, '
        'NAZAR adds no tracking of its own, and no part of it passes through our '
        'hands - but it is a third-party request made on the visitor\'s behalf and '
        'it should not go unstated.',
        '<b>Nothing about the deep zoom costs the repository anything.</b> No '
        'storage, no bandwidth, no refresh workflow, no secrets. Compare the '
        'satellite catalogue, which needs two scheduled GitHub Actions workflows '
        'and Space-Track credentials held as repository secrets.',
        '<b>The site cannot break the imagery, and the imagery cannot break the '
        'site.</b> Esri could change the service tomorrow and the Sandbox would '
        'fall back to the base texture while the search, the TLE-Maker and the '
        'satellite placement carried on.',
        '<b>It will not work offline</b>, and it is the only part of NAZAR that '
        'will not.',
    ])

    H2('5.6', 'What would change if the tiles were self-hosted')
    P('For completeness, since the question of where they are stored invites it. '
      'Serving the tiles ourselves would mean generating or buying imagery, '
      'storing the pyramid for the areas of interest, and paying egress on every '
      'tile served. A single city to level 17 is on the order of tens of '
      'gigabytes - past what GitHub Pages will host, and past what a static site '
      'can do at all. The alternative is a cloud bucket with a CDN, which means an '
      'account, a bill that scales with visitors, and a thing to maintain.')
    P('The present arrangement is the one that fits what NAZAR is: a '
      'zero-infrastructure site that gets world-class imagery by addressing '
      'someone else\'s pyramid correctly and crediting them for it.')

    # ================================================================== PART 6
    PART(6, 'Constants, the full zoom ladder, an index of the moving parts, '
            'and the questions this tends to raise.')

    H2('6.1', 'Constants, and what happens if you change them')
    TABLE(['Constant', 'Value', 'What it governs'],
          [['<font name="Courier">TILE_URL</font>',
            'the Esri World Imagery template',
            'the imagery source. Any z/y/x service can be dropped in here'],
           ['<font name="Courier">TILE_ON_KM</font>', '1,200',
            'the altitude below which tiles switch on. Raising it fetches tiles '
            'nobody needs'],
           ['<font name="Courier">TILE_MAX</font>', '180',
            'the per-view draw budget; the level drops rather than exceed it. '
            'Never reached in practice'],
           ['<font name="Courier">TILE_CACHE_MAX</font>', '320',
            'tiles held, so about 80 MB of video memory. Trades memory against '
            'repeat requests'],
           ['<font name="Courier">TILE_Z_MIN</font>, '
            '<font name="Courier">TILE_Z_MAX</font>', '2, 18',
            'the levels that may be asked for; the service publishes 0 to 23'],
           ['<font name="Courier">LEVELS</font>', '17',
            'the zoom slider\'s stops, each halving the altitude'],
           ['<font name="Courier">ALT_MAX_KM</font>', 'about 70,081',
            'the top of the ladder, derived from globe.gl\'s own camera limits'],
           ['<font name="Courier">ROT_GAIN</font>, '
            '<font name="Courier">ROT_MAX</font>', '2.5, 0.9',
            'the drag rate and its ceiling; 2.5 puts the crossover near 15,000 km '
            'so the far view is unchanged'],
           ['<font name="Courier">tileAltitude</font>', '0.00002 Earth radii',
            'about 127 m. Larger values put the camera under the imagery - '
            'section 1.4']],
          [50, 40, 75])

    H2('6.2', 'The full zoom ladder')
    TABLE(['Slider level', 'Altitude', 'Tile level', 'Ground per pixel',
           'Tiles drawn'],
          [['0', '70,081 km', 'base texture', '9.8 km', '0'],
           ['1', '35,040 km', 'base texture', '9.8 km', '0'],
           ['2', '17,520 km', 'base texture', '9.8 km', '0'],
           ['3', '8,760 km', 'base texture', '9.8 km', '0'],
           ['4', '4,380 km', 'base texture', '9.8 km', '0'],
           ['5', '2,190 km', 'base texture', '9.8 km', '0'],
           ['6', '1,095 km', 'z7', '1,223 m', '49'],
           ['7', '547 km', 'z8', '611 m', '56'],
           ['8', '274 km', 'z9', '306 m', '49'],
           ['9', '137 km', 'z10', '153 m', '56'],
           ['10', '68 km', 'z11', '76 m', '56'],
           ['11', '34 km', 'z12', '38 m', '56'],
           ['12', '17.1 km', 'z13', '19 m', '64'],
           ['13', '8.6 km', 'z14', '9.6 m', '64'],
           ['14', '4.3 km', 'z15', '4.8 m', '56'],
           ['15', '2.1 km', 'z16', '2.4 m', '56'],
           ['16', '1.07 km', 'z17', '1.2 m', '64']],
          [26, 28, 28, 32, 26],
          caption='Tile counts measured by walking the slider level by level at '
                  '28.61 N, 77.21 E in a 1280 x 800 viewport. They vary a little '
                  'with latitude and window size.')

    H2('6.3', 'Index of the moving parts')
    TABLE(['Function or object', 'Does what'],
          [['<font name="Courier">zoomForAlt(altKm)</font>',
            'altitude -> tile level. One level per halving of altitude'],
           ['<font name="Courier">updateTiles(pov, altKm)</font>',
            'the heart of it: picks the level, the window and the budget, builds '
            'the tile list, hands it over, then sweeps and evicts'],
           ['<font name="Courier">lon2x</font>, '
            '<font name="Courier">lat2y</font>, '
            '<font name="Courier">y2lat</font>',
            'the standard Web Mercator tile equations, both directions'],
           ['<font name="Courier">tileEntry(z, x, y)</font>',
            'the cache\'s front door: returns the held entry or creates the '
            'texture, the material and the one stable data object, issuing the '
            'HTTPS GET'],
           ['<font name="Courier">tileMaterial(d)</font>',
            'what globe.gl calls per tile; a lookup, no work'],
           ['<font name="Courier">evictTiles(live)</font>',
            'caps the cache at 320, least-recently-used first, never evicting '
            'what is on screen'],
           ['<font name="Courier">sweepTileGeometries()</font>',
            'disposes geometries globe.gl orphaned when tiles left the view'],
           ['<font name="Courier">onView()</font>',
            'per-view-change handler: read-outs, slider, drag rate, near plane, '
            'and the call into updateTiles'],
           ['<font name="Courier">window.__sb</font>',
            'the test handle - <font name="Courier">pov</font>, '
            '<font name="Courier">setPov</font>, '
            '<font name="Courier">tiles</font>, '
            '<font name="Courier">tileCache</font>, '
            '<font name="Courier">camera</font>, '
            '<font name="Courier">scene</font>, '
            '<font name="Courier">globe</font>, '
            '<font name="Courier">goToLevel</font> and the rest, which is what '
            'every figure in Part 4 was measured through']],
          [52, 113])

    H2('6.4', 'Questions this tends to raise')
    FAQ('Are the tiles live? Am I seeing the Earth as it is now?',
        'No. This is archival satellite and aerial photography, composited from '
        'many sources over many years - section 2.3. A given tile might have been '
        'photographed last year or several years ago, and neighbouring tiles can '
        'come from different dates, which is sometimes visible as a seam in '
        'colour. The <i>satellites</i> on the globe are live, propagated from '
        'current element sets; the ground underneath them is not.')
    FAQ('Why seventeen levels, when the service publishes twenty-four?',
        'Seventeen reaches about a metre per pixel, which is the point at which '
        'the imagery itself usually runs out of real detail (section 2.3). Going '
        'deeper would mostly magnify blur, and would need another look at the near '
        'plane. The limit is ours, and there is headroom if it is ever wanted.')
    FAQ('Could the imagery source be swapped?',
        'Yes, and cheaply - edit <font name="Courier">TILE_URL</font>. Any '
        'service using the same Web Mercator z/x/y scheme will line up, because '
        'the equations in 3.4 are the standard ones rather than anything bespoke. '
        'Mind the y/x order, mind the attribution the new provider requires, and '
        'mind that many providers need an API key, which a static public site '
        'cannot keep secret.')
    FAQ('Does this slow down the rest of the page?',
        'No. Tile work is under 4 ms and usually skipped entirely (3.8), and the '
        'fetches are asynchronous, so nothing waits on them. The Sandbox runs no '
        'SGP4 at all until the user places an object, which makes it the lightest '
        'globe on the site in processing terms despite having the most detailed '
        'imagery.')
    FAQ('What happens when Esri is unreachable?',
        'The tiles are drawn blank over the base texture and the globe keeps '
        'working, as do the search, placement and TLE-Maker. Nothing throws and '
        'nothing is retried aggressively. Above 1,200 km the page is not using the '
        'service at all.')
    FAQ('Why are the tiles not lit by the scene?',
        'Because the photographs already contain the sunlight that fell when they '
        'were taken. Lighting them again would double the shadows on the day side '
        'and black out the night side - so the material is an unlit '
        '<font name="Courier">MeshBasicMaterial</font> (3.5).')
    FAQ('How much data does a visitor use?',
        'About 1.2 MB for each new area explored deeply - roughly a hundred '
        'requests at a mean 11.6 KB - and nothing at all for revisiting the same '
        'area within 24 hours, or for staying above 1,200 km. For scale, the page '
        'already loads 2.6 MB of base textures and about 11 MB of satellite '
        'catalogue before the user touches anything.')
    FAQ('Is any of this stored in the repository or on my computer?',
        'No, and no. Section 5.3 sets this out in full: no imagery is committed, '
        'nothing is written to disk by the site, and the only copies are the '
        'browser\'s own 24-hour HTTP cache and the capped in-page texture cache '
        'that vanishes when the tab closes.')

    H2('6.5', 'Re-running the measurements')
    P('Part 4 can be reproduced. Serve the site locally, open the Sandbox, and '
      'drive it through <font name="Courier">window.__sb</font> from the console:')
    CODE('''
# serve the site
python -m http.server 8090 --directory sat-orbit-map

# then, in the browser console on sandbox.html:
const S = window.__sb, R = 6371, info = S.globe().renderer().info;
S.setPov({ lat: 28.6139, lng: 77.2090, altitude: 34 / R });   // ~z12
await new Promise(r => setTimeout(r, 1500));
({ tiles: S.tiles().length, cache: S.tileCache(),
   geometries: info.memory.geometries, triangles: info.render.triangles });

# tile bytes have to be fetched directly - the service hides sizes from
# cross-origin timing entries (no Timing-Allow-Origin):
const r = await fetch('https://server.arcgisonline.com/ArcGIS/rest/services/' +
  'World_Imagery/MapServer/tile/12/1404/2069', { cache: 'no-store' });
({ kb: (await r.blob()).size / 1024, cacheControl: r.headers.get('cache-control') });
''')
    P('Rebuild this document with:')
    CODE('''
python scripts/gen_tiles_pdf.py
''')
    GAP(6)
    story.append(Paragraph(
        'Built %s against commit <font name="Courier">9d697a5</font>. '
        'Measurements taken in a Chromium browser at 1280 x 800 on Windows 11. '
        'This note is generated from '
        '<font name="Courier">scripts/gen_tiles_pdf.py</font> and '
        '<font name="Courier">scripts/content_tiles.py</font>, and is kept out of '
        'the published site.' % g['BUILT'],
        S['cap']))

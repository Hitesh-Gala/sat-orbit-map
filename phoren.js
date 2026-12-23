// phoren.js — NAZAR on the foreign space companies.
//
// "Phoren" is how "foreign" is said in Indian English, and the page is named
// for the habit it is written against: treating anything from abroad as
// automatically the better article. So this is deliberately the SAME machine
// as indi-space.js — same six categories, same card, same dossier layout,
// same 2026-record-then-2027-outlook structure — pointed at a different data
// file. Read side by side, the two pages compare like with like, and neither
// set of companies gets a more flattering frame than the other.
//
// Loads data/phoren.json: the 138 global reference companies from the
// analogues register, plus the primes and large operators no Indian firm is
// an analogue for. Where a foreign company has an Indian office, joint
// venture or partnership, the card carries an extra section explaining it.
(function () {
  'use strict';

  var CATS = {
    launch: { label: 'Launch & Propulsion', icon: '🚀', color: '#ff7a3c' },
    sat:    { label: 'Satellites & Platforms', icon: '🛰', color: '#67c8ff' },
    eo:     { label: 'Earth Observation', icon: '🌍', color: '#58d68d' },
    rf:     { label: 'Electronics & RF', icon: '📡', color: '#c9a0ff' },
    heavy:  { label: 'Heavy Engineering', icon: '🏭', color: '#ffcf5c' },
    ssa:    { label: 'Space Awareness', icon: '🔭', color: '#ff6f9c' },
  };
  var ORDER = ['launch', 'sat', 'eo', 'rf', 'heavy', 'ssa'];

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function host(u) { try { return new URL(u).hostname.replace(/^www\./, ''); } catch (e) { return u; } }

  var COMPANIES = [], filterCat = 'all', query = '';
  var gridEl, emptyEl, filtersEl, searchEl, modal;

  // 'india' is a filter alongside the six categories rather than a seventh
  // category, because having an Indian office is orthogonal to what a company
  // builds: ICEYE is an EO company that is also here, and both facts matter.
  function matches(c) {
    if (filterCat === 'india') { if (!c.india) return false; }
    else if (filterCat !== 'all' && c.cat !== filterCat) return false;
    if (!query) return true;
    var q = query.toLowerCase();
    var hay = (c.name + ' ' + c.sector + ' ' + (c.country || '') + ' ' +
               (c.snapshot.Founders || '') + ' ' +
               (c.snapshot['Current Leaders'] || '') + ' ' + c.hook + ' ' +
               (c.snapshot.Headquarters || '') + ' ' +
               (c.india ? 'india indian ' + c.india.headline : '')).toLowerCase();
    return hay.indexOf(q) !== -1;
  }

  function renderFilters() {
    var counts = { all: COMPANIES.length };
    ORDER.forEach(function (k) { counts[k] = COMPANIES.filter(function (c) { return c.cat === k; }).length; });
    counts.india = COMPANIES.filter(function (c) { return !!c.india; }).length;
    var chips = ['<button type="button" class="is-chip' + (filterCat === 'all' ? ' active' : '') +
                 '" data-cat="all" style="--chip:#9fb2c6">All <span class="n">' + counts.all + '</span></button>',
                 '<button type="button" class="is-chip' + (filterCat === 'india' ? ' active' : '') +
                 '" data-cat="india" style="--chip:#ff9f43" title="Foreign companies with an Indian office, joint venture or partnership">' +
                 '\ud83c\uddee\ud83c\uddf3 In India <span class="n">' + counts.india + '</span></button>'];
    ORDER.forEach(function (k) {
      var cat = CATS[k];
      chips.push('<button type="button" class="is-chip' + (filterCat === k ? ' active' : '') +
        '" data-cat="' + k + '" style="--chip:' + cat.color + '">' + cat.icon + ' ' + esc(cat.label) +
        ' <span class="n">' + counts[k] + '</span></button>');
    });
    filtersEl.innerHTML = chips.join('');
  }

  function renderGrid() {
    var list = COMPANIES.filter(matches);
    emptyEl.hidden = list.length > 0;
    gridEl.innerHTML = list.map(function (c) {
      var cat = CATS[c.cat];
      return '<button type="button" class="is-card is-cat-' + c.cat + '" data-num="' + esc(c.num) + '">' +
        '<span class="num">' + esc(c.num) + '</span>' +
        '<span class="cat-tag">' + cat.icon + ' ' + esc(cat.label) + '</span>' +
        '<h3>' + esc(c.name) + '</h3>' +
        (c.country ? '<div class="country">' + esc(c.country) +
          (c.india ? ' <span class="in-ind" title="Has an Indian office, joint venture or partnership">\u00b7 in India</span>' : '') +
          '</div>' : '') +
        '<div class="sector">' + esc(c.sector) + '</div>' +
        '<div class="hook">' + esc(c.hook) + '</div>' +
        '<div class="go">Read the story →</div>' +
      '</button>';
    }).join('');
  }

  function factRow(c) {
    return ['Founded', 'Headquarters', 'Team size', 'Organisation type', 'Sector as stated',
            'Founders', 'Current Leaders', 'Capital & Scale', 'Education']
      .filter(function (k) { return c.snapshot[k]; })
      .map(function (k) {
        return '<div class="is-m-fact"><span class="k">' + esc(k) + '</span>' +
               '<span class="v">' + esc(c.snapshot[k]) + '</span></div>';
      }).join('');
  }

  function buildModal() {
    modal = document.createElement('div');
    modal.className = 'is-modal';
    modal.id = 'is-modal';
    modal.hidden = true;
    modal.setAttribute('role', 'dialog');
    modal.setAttribute('aria-modal', 'true');
    modal.innerHTML = '<div class="is-modal-card" id="is-modal-card"></div>';
    document.body.appendChild(modal);
    modal.addEventListener('click', function (e) { if (e.target === modal) closeModal(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !modal.hidden) closeModal(); });
  }

  function openModal(num) {
    var c = COMPANIES.find(function (x) { return x.num === num; });
    if (!c) return;
    var cat = CATS[c.cat];
    var h = '';
    h += '<div class="is-m-hero">' +
      '<button type="button" class="is-m-close" id="is-m-close" aria-label="Close">×</button>' +
      '<div class="is-m-kick"><span class="is-m-num">' + esc(c.num) + ' / ' + COMPANIES.length + '</span>' +
      '<span class="is-m-cat">' + cat.icon + ' ' + esc(cat.label) + '</span></div>' +
      '<h2 class="is-m-name">' + esc(c.name) + '</h2>' +
      (c.country ? '<div class="is-m-country">' + esc(c.country) + '</div>' : '') +
      '<div class="is-m-sector">' + esc(c.sector) + '</div>' +
      (c.website ? '<a class="is-m-web" href="' + esc(c.website) + '" target="_blank" rel="noopener noreferrer">🌐 Visit ' + esc(host(c.website)) + ' ↗</a>' : '') +
    '</div>';

    h += '<div class="is-m-body">';
    h += '<div class="is-m-facts">' + factRow(c) + '</div>';

    if (c.achievements && c.achievements.length) {
      h += '<div class="is-m-sec"><h3 class="is-m-h">🏆 Notable achievements</h3><ul class="is-m-ach">' +
        c.achievements.map(function (a) { return '<li>' + esc(a) + '</li>'; }).join('') + '</ul></div>';
    }
    if (c.bios && c.bios.length) {
      h += '<div class="is-m-sec"><h3 class="is-m-h">👤 The people</h3>' +
        c.bios.map(function (b) { return '<p class="is-m-p">' + esc(b) + '</p>'; }).join('') + '</div>';
    }
    if (c.quote && c.quote.text) {
      h += '<div class="is-m-quote"><div class="q">' + esc(c.quote.text) + '</div>' +
        (c.quote.by ? '<span class="by">— ' + esc(c.quote.by) + '</span>' : '') + '</div>';
    }
    if (c.story && c.story.length) {
      h += '<div class="is-m-sec"><h3 class="is-m-h">📖 Origin story</h3>' +
        c.story.map(function (s, i) { return '<p class="is-m-p' + (i === 0 ? ' lead' : '') + '">' + esc(s) + '</p>'; }).join('') + '</div>';
    }
    // What happened in 2026, and what 2027 is likely to hold. These are two
    // different KINDS of claim and the page does not let them blur: the first
    // is a record with links to follow, the second is inference. Every
    // forecast therefore prints the ground it rests on, in the same block,
    // and the heading says outlook rather than news. Where a company gave us
    // nothing to go on, the section says so instead of being dropped - an
    // absent section reads as an oversight, a stated absence reads as a fact
    // about how little is public, which is itself worth knowing.
    function linkRow(src) {
      if (!src || !src.length) return '';
      return '<div class="is-m-src tight">' + src.map(function (x) {
        return '<a href="' + esc(x.url) + '" target="_blank" rel="noopener noreferrer" title="' +
               esc(x.text || '') + '">' + esc(x.text || host(x.url)) + ' \u2197</a>';
      }).join('') + '</div>';
    }
    if (c.dev2026 && (c.dev2026.items || []).length) {
      h += '<div class="is-m-sec is-m-y26"><h3 class="is-m-h">\ud83d\udcc5 In 2026</h3>' +
        '<ul class="is-m-ach">' + c.dev2026.items.map(function (a) {
          return '<li>' + esc(a) + '</li>'; }).join('') + '</ul>' +
        (c.dev2026.note ? '<p class="is-m-p dim">' + esc(c.dev2026.note) + '</p>' : '') +
        linkRow(c.dev2026.src) + '</div>';
    }
    if (c.pred2027 && (c.pred2027.items || []).length) {
      h += '<div class="is-m-sec is-m-y27"><h3 class="is-m-h">\ud83d\udd2d Outlook for 2027</h3>' +
        '<div class="y27-warn">A projection, not a record. Each line below is an inference from ' +
        'what the company has said or done, and it is wrong as readily as it is right.</div>' +
        '<ul class="is-m-ach">' + c.pred2027.items.map(function (a) {
          return '<li>' + esc(a) + '</li>'; }).join('') + '</ul>' +
        (c.pred2027.basis ? '<p class="is-m-p dim"><b class="dw-k">Rests on \u2014</b> ' +
          esc(c.pred2027.basis) + '</p>' : '') + '</div>';
    }

    // The Indian footprint. This is the section the page exists for, so it
    // sits immediately after the outlook rather than being appended at the
    // end with the metadata. `depth` separates a registered entity or joint
    // venture from a launch contract or an MoU, because conflating the two
    // would overstate how much of this industry is actually in India.
    if (c.india) {
      var ip = c.india;
      h += '<div class="is-m-sec is-m-india"><h3 class="is-m-h">\ud83c\uddee\ud83c\uddf3 In India</h3>' +
        '<div class="ind-depth ' + (ip.depth === 'deep' ? 'deep' : 'light') + '">' +
        (ip.depth === 'deep'
          ? 'Registered Indian entity, joint venture or signed commercial agreement'
          : 'Launch contract, MoU or customer relationship \u2014 no Indian entity found') + '</div>' +
        (ip.headline ? '<p class="is-m-p lead">' + esc(ip.headline) + '</p>' : '') +
        (ip.paras || []).map(function (x) { return '<p class="is-m-p">' + esc(x) + '</p>'; }).join('') +
        '</div>';
    }

    // Where the DataWall slide and the research card disagree, both are shown
    // rather than one quietly overwriting the other.
    if (c.clashes && c.clashes.length) {
      h += '<div class="is-m-clash"><h3 class="is-m-h warn">⚠ Where the sources disagree</h3>' +
        c.clashes.map(function (x) {
          return '<div class="is-m-clash-row"><div class="f">' + esc(x.field) + '</div>' +
            '<div class="s"><span class="lab">This profile</span>' + esc(x.page) + '</div>' +
            '<div class="s alt"><span class="lab">DataWall slide</span>' + esc(x.deck) + '</div>' +
            (x.note ? '<div class="why">' + esc(x.note) + '</div>' : '') + '</div>';
        }).join('') + '</div>';
    }
    if (c.datawall) {
      var d = c.datawall, dh = '';
      var chips = [['Founded', d.founded], ['Team', d.team], ['Type', d.type], ['State', d.state]]
        .filter(function (p) { return p[1]; })
        .map(function (p) { return '<div class="is-m-fact"><span class="k">' + esc(p[0]) + '</span><span class="v">' + esc(p[1]) + '</span></div>'; }).join('');
      if (chips) dh += '<div class="is-m-facts">' + chips + '</div>';
      if (d.about) dh += '<p class="is-m-p lead">' + esc(d.about) + '</p>';
      if (d.vision) dh += '<p class="is-m-p"><b class="dw-k">Vision —</b> ' + esc(d.vision) + '</p>';
      if (d.milestones && d.milestones.length) {
        dh += '<div class="dw-sub">Milestones</div><ul class="is-m-ach">' +
          d.milestones.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ul>';
      }
      if (d.products && d.products.length) {
        dh += '<div class="dw-sub">Products &amp; services</div><ul class="is-m-ach">' +
          d.products.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ul>';
      }
      if (d.achievements && d.achievements.length && c.achievements !== d.achievements) {
        dh += '<div class="dw-sub">Stated achievements</div><ul class="is-m-ach">' +
          d.achievements.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('') + '</ul>';
      }
      var ct = d.contact || {}, cbits = [];
      if (ct.website) cbits.push('<a href="' + esc(ct.website) + '" target="_blank" rel="noopener noreferrer">' + esc(host(ct.website)) + ' ↗</a>');
      if (ct.email) cbits.push(esc(ct.email));
      if (ct.phone) cbits.push(esc(ct.phone));
      if (ct.address) cbits.push(esc(ct.address));
      if (cbits.length) dh += '<div class="dw-contact">' + cbits.join(' · ') + '</div>';
      if (dh) {
        h += '<div class="is-m-sec is-m-dw"><h3 class="is-m-h">📋 From the Indian NGEs DataWall ' +
          '<span class="dw-when">IIC-10 · 10–11 June 2026</span></h3>' + dh + '</div>';
      }
    }
    if (c.siteUpdate && (c.siteUpdate.summary || (c.siteUpdate.points || []).length)) {
      var u = c.siteUpdate;
      h += '<div class="is-m-sec is-m-site"><h3 class="is-m-h">🌐 From the company’s own site ' +
        '<span class="dw-when">checked ' + esc(u.checked) + '</span></h3>' +
        (u.summary ? '<p class="is-m-p lead">' + esc(u.summary) + '</p>' : '') +
        ((u.points || []).length ? '<ul class="is-m-ach">' +
          u.points.map(function (p) { return '<li>' + esc(p) + '</li>'; }).join('') + '</ul>' : '') +
        (u.url ? '<div class="dw-contact"><a href="' + esc(u.url) + '" target="_blank" rel="noopener noreferrer">' +
          esc(host(u.url)) + ' ↗</a></div>' : '') + '</div>';
    }
    if (c.researchNote) {
      h += '<div class="is-m-note"><div class="k">Research note</div><div class="v">' + esc(c.researchNote) + '</div></div>';
    }
    if (c.sources && c.sources.length) {
      h += '<div class="is-m-sec"><h3 class="is-m-h">🔗 Sources &amp; links</h3><div class="is-m-src">' +
        c.sources.map(function (s) {
          return '<a href="' + esc(s.url) + '" target="_blank" rel="noopener noreferrer" title="' + esc(s.text) + '">' +
                 '<span class="n">[' + esc(s.n) + ']</span> <span class="t">' + esc(host(s.url)) + '</span></a>';
        }).join('') + '</div></div>';
    }
    h += '</div>';

    var card = modal.querySelector('#is-modal-card');
    card.className = 'is-modal-card is-cat-' + c.cat;
    card.innerHTML = h;
    card.scrollTop = 0;
    modal.querySelector('#is-m-close').addEventListener('click', closeModal);
    modal.hidden = false;
    modal.setAttribute('aria-hidden', 'false');
  }
  function closeModal() { modal.hidden = true; modal.setAttribute('aria-hidden', 'true'); }

  function boot(data) {
    COMPANIES = data;
    gridEl = document.getElementById('is-grid');
    emptyEl = document.getElementById('is-empty');
    filtersEl = document.getElementById('is-filters');
    searchEl = document.getElementById('is-search');
    buildModal();
    renderFilters();
    renderGrid();
    filtersEl.addEventListener('click', function (e) {
      var b = e.target.closest('.is-chip'); if (!b) return;
      filterCat = b.dataset.cat; renderFilters(); renderGrid();
    });
    gridEl.addEventListener('click', function (e) {
      var b = e.target.closest('.is-card'); if (b) openModal(b.dataset.num);
    });
    searchEl.addEventListener('input', function () { query = searchEl.value.trim(); renderGrid(); });
  }

  // ?v= because the data file has no other cache-buster: Pages serves it with
  // a cache header, so without this a returning visitor keeps the copy they
  // already have and never sees a company or a section added since. Bump it
  // whenever data/indi-space.json changes. Same idiom as launch-map.json.
  fetch('data/phoren.json?v=1')
    .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(boot)
    .catch(function (err) {
      var e = document.getElementById('is-empty');
      e.hidden = false; e.textContent = 'Could not load company data: ' + err.message;
    });
})();

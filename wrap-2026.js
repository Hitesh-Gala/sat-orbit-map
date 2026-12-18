/* NAZAR - 2026 Wrap-Up : rendering.  Content lives in wrap-2026-data.js.
 *
 * Two card grids, one modal.  The modal is reused rather than rebuilt per
 * card because there are twenty-four of them and most carry several
 * thousand words - building them all up front costs real parse time on a
 * phone for content nobody may open.
 *
 * Links inside the prose ARE the citations.  There is no source list at the
 * foot of a pop-up: the words that make a claim are the link that supports
 * it.  Hovering one shows where it goes - a custom tooltip, because the
 * native title attribute takes about a second to appear, cannot be styled,
 * and shows the raw URL including tracking cruft.
 */
(function () {
  'use strict';

  var D = window.WRAP_DATA;
  var $ = function (id) { return document.getElementById(id); };

  var CATS = {
    china:    { n: 'China',         c: 'var(--c-china)' },
    russia:   { n: 'Russia',        c: 'var(--c-russia)' },
    usa:      { n: 'USA + USSF',    c: 'var(--c-usa)' },
    india:    { n: 'India',         c: 'var(--c-india)' },
    pakistan: { n: 'Pakistan',      c: 'var(--c-pakistan)' },
    rpo:      { n: 'Proximity ops', c: 'var(--c-rpo)' },
    refuel:   { n: 'Refuelling',    c: 'var(--c-refuel)' },
    gnss:     { n: 'Navigation',    c: 'var(--c-gnss)' },
    debris:   { n: 'Debris',        c: 'var(--c-debris)' },
    isr:      { n: 'ISR',           c: 'var(--c-isr)' },
    star:     { n: 'Starlink',      c: 'var(--c-star)' }
  };

  var NUMS = [
    { k: 'Launches, Dec 25 - Dec 26', v: '340',  s: 'flown in thirteen months; 371 counting what is still manifested', t: 'var(--c-usa)' },
    { k: 'SpaceX share of 2026',      v: '46%',  s: '137 of 299 orbital launches worldwide, by one company', t: 'var(--c-star)' },
    { k: 'Launch failures',           v: '10',   s: 'across six countries - New Glenn, Vulcan, PSLV, two Long March', t: 'var(--c-debris)' },
    { k: 'Satellites that broke up',  v: '5',    s: 'and not one has a confirmed cause, a year on', t: 'var(--c-rpo)' },
    { k: 'Hours spent within 5 km',   v: '41.4', s: 'Cosmos 2612, beside a Finnish commercial radar satellite', t: 'var(--c-russia)' },
    { k: 'People around the Moon',    v: '4',    s: 'Artemis II, 1-10 April. First beyond low orbit since 1972', t: 'var(--c-pakistan)' }
  ];

  // ── inline markup ────────────────────────────────────────────────────
  // @@date@@ -> chip, [text](url) -> reference, **x** -> bold.
  function fmt(s) {
    return String(s)
      .replace(/&(?![a-z#]+;)/g, '&amp;')
      .replace(/@@([^@]+)@@/g, '<b class="dchip">$1</b>')
      .replace(/\[([^\]]+)\]\((https?:\/\/[^)]+)\)/g, function (m, t, u) {
        return '<a class="ref" href="' + u + '" target="_blank" rel="noopener noreferrer" data-u="' +
               u.replace(/"/g, '&quot;') + '">' + t + '</a>';
      })
      .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
      // Single asterisks are used throughout the copy for emphasis and for
      // mission names; without this they printed as literal asterisks.
      .replace(/\*([^*\n]+)\*/g, '<em>$1</em>');
  }

  function renderNums() {
    $('wrap-nums').innerHTML = NUMS.map(function (n) {
      return '<div class="nums-card" style="--tone:' + n.t + '">' +
        '<div class="nums-k">' + n.k + '</div>' +
        '<div class="nums-v">' + n.v + '</div>' +
        '<div class="nums-s">' + fmt(n.s) + '</div></div>';
    }).join('');
  }

  // ── month cards ──────────────────────────────────────────────────────
  // s = [total, US, CN, RU, EU, IN, JP, failures]
  var FLAGS = [['US', 'var(--c-usa)'], ['CN', 'var(--c-china)'], ['RU', 'var(--c-russia)'],
               ['EU', 'var(--c-refuel)'], ['IN', 'var(--c-india)'], ['JP', 'var(--c-rpo)']];

  function bars(s) {
    var tot = s[0] || 1, seg = '';
    for (var i = 1; i <= 6; i++) {
      if (!s[i]) continue;
      seg += '<i style="width:' + (100 * s[i] / tot).toFixed(1) + '%;background:' + FLAGS[i - 1][1] +
             '" title="' + FLAGS[i - 1][0] + ' ' + s[i] + '"></i>';
    }
    return '<div class="mbar">' + seg + '</div>';
  }

  function renderMonths() {
    $('wrap-months').innerHTML = D.MONTHS.map(function (m, i) {
      var s = m.s;
      return '<button class="mcard" data-m="' + i + '" type="button">' +
        '<div class="mcard-top">' +
          '<span class="mcard-mo">' + m.short + '</span>' +
          '<span class="mcard-yr">' + m.yr + '</span>' +
          '<span class="mcard-n">' + s[0] + '<small>launches</small></span>' +
        '</div>' + bars(s) +
        '<div class="mcard-k">' + fmt(m.kicker) + '</div>' +
        '<div class="mcard-t">' + fmt(m.tag) + '</div>' +
        '<div class="mcard-f">' +
          (s[7] ? '<span class="mfail">' + s[7] + ' failed</span>'
                : '<span class="mok">all succeeded</span>') +
          '<span class="mopen">Read the month &rarr;</span>' +
        '</div></button>';
    }).join('');
  }

  // An optional block under the month's narrative.  The launch story and the
  // business story are different registers - one is a record of what flew, the
  // other of who paid for what - so they are set apart rather than run together.
  function sec(title, paras, kind) {
    if (!paras || !paras.length) return '';
    return '<div class="wsec wsec-' + kind + '">' + title + '</div>' +
           paras.map(function (p) { return '<p>' + fmt(p) + '</p>'; }).join('');
  }

  function monthModal(i) {
    var m = D.MONTHS[i], s = m.s, chips = '';
    for (var k = 1; k <= 6; k++) {
      if (!s[k]) continue;
      chips += '<span class="mstat" style="--tt:' + FLAGS[k - 1][1] + '">' +
               FLAGS[k - 1][0] + ' <b>' + s[k] + '</b></span>';
    }
    return {
      tone: 'var(--c-usa)',
      kicker: m.label,
      title: m.kicker,
      head: '<div class="mstats"><span class="mstat tot">' + s[0] + ' <b>launches</b></span>' + chips +
            (s[7] ? '<span class="mstat bad">' + s[7] + ' <b>failed</b></span>' : '') + '</div>',
      body: m.body.map(function (p) { return '<p>' + fmt(p) + '</p>'; }).join('') +
            sec('India \u00b7 the ecosystem that month', m.ind, 'in') +
            sec('Elsewhere in the private sector', m.world, 'world'),
      nav: i
    };
  }

  // ── dossier cards ────────────────────────────────────────────────────
  function renderDossiers() {
    $('wrap-deep').innerHTML = D.DOSSIERS.map(function (d, i) {
      return '<button class="dcard" data-d="' + i + '" type="button" style="--tone:' + CATS[d.k].c + '">' +
        '<h3>' + d.h + '</h3>' +
        '<div class="dcard-s">' + fmt(d.sub) + '</div>' +
        '<p>' + fmt(d.card) + '</p>' +
        '<span class="mopen">Open the dossier &rarr;</span></button>';
    }).join('');
  }

  function dossierModal(i) {
    var d = D.DOSSIERS[i];
    return {
      tone: CATS[d.k].c,
      kicker: 'Dossier',
      title: d.h,
      head: '<div class="dsum">' + d.sum.map(function (r) {
        return '<div class="dsum-r"><span class="dsum-k">' + r[0] + '</span>' +
               '<span class="dsum-v">' + fmt(r[1]) + '</span></div>';
      }).join('') + '</div>',
      body: d.body.map(function (p) { return '<p>' + fmt(p) + '</p>'; }).join(''),
      nav: null
    };
  }

  // ── the modal ────────────────────────────────────────────────────────
  var modal, mCard, mBody, lastFocus = null, openKind = null, openIdx = -1;

  function buildModal() {
    modal = document.createElement('div');
    modal.className = 'wmodal';
    modal.setAttribute('role', 'dialog');
    modal.setAttribute('aria-modal', 'true');
    modal.hidden = true;
    modal.innerHTML =
      '<div class="wmodal-card" role="document">' +
        '<button class="wmodal-x" type="button" aria-label="Close">&times;</button>' +
        '<div class="wmodal-body"></div>' +
      '</div>';
    document.body.appendChild(modal);
    mCard = modal.querySelector('.wmodal-card');
    mBody = modal.querySelector('.wmodal-body');

    modal.addEventListener('click', function (e) {
      if (e.target === modal || e.target.closest('.wmodal-x')) { closeModal(); return; }
      var p = e.target.closest('.wnav');
      if (p) openMonth(+p.dataset.go);
    });
    document.addEventListener('keydown', function (e) {
      if (modal.hidden) return;
      if (e.key === 'Escape') { closeModal(); return; }
      if (openKind !== 'month') return;
      if (e.key === 'ArrowRight' && openIdx < D.MONTHS.length - 1) openMonth(openIdx + 1);
      if (e.key === 'ArrowLeft'  && openIdx > 0)                   openMonth(openIdx - 1);
    });
  }

  function show(m) {
    var nav = '';
    if (m.nav !== null) {
      var i = m.nav;
      nav = '<div class="wnav-row">' +
        (i > 0 ? '<button class="wnav" type="button" data-go="' + (i - 1) + '">&larr; ' +
                 D.MONTHS[i - 1].label + '</button>' : '<span></span>') +
        (i < D.MONTHS.length - 1 ? '<button class="wnav" type="button" data-go="' + (i + 1) + '">' +
                 D.MONTHS[i + 1].label + ' &rarr;</button>' : '<span></span>') +
        '</div>';
    }
    mBody.innerHTML =
      '<div class="wmodal-head"><div class="wmodal-kick">' + m.kicker + '</div>' +
      '<h2 class="wmodal-h">' + fmt(m.title) + '</h2></div>' +
      m.head + '<div class="wmodal-prose">' + m.body + '</div>' + nav;
    mCard.style.setProperty('--tone', m.tone);
    mCard.scrollTop = 0;
    if (modal.hidden) {
      lastFocus = document.activeElement;
      modal.hidden = false;
      document.body.classList.add('wmodal-on');
    }
    modal.querySelector('.wmodal-x').focus();
  }

  function openMonth(i)   { openKind = 'month';   openIdx = i; show(monthModal(i)); }
  function openDossier(i) { openKind = 'dossier'; openIdx = i; show(dossierModal(i)); }

  function closeModal() {
    modal.hidden = true;
    document.body.classList.remove('wmodal-on');
    openKind = null;
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  // ── the URL tooltip ──────────────────────────────────────────────────
  // Every reference is an inline word, so the reader cannot see where it
  // leads before committing to it.  A browser's status bar does that job
  // on desktop and nothing does it in an app window, so the page carries
  // its own.
  var tip;
  function buildTip() {
    tip = document.createElement('div');
    tip.className = 'wtip';
    tip.hidden = true;
    document.body.appendChild(tip);

    document.addEventListener('mouseover', function (e) {
      var a = e.target.closest && e.target.closest('a.ref');
      if (!a) return;
      var u = a.dataset.u || a.href, pretty;
      try {
        var p = new URL(u, location.href);
        pretty = p.hostname.replace(/^www\./, '') + (p.pathname === '/' ? '' : p.pathname);
      } catch (err) { pretty = u; }
      if (pretty.length > 80) pretty = pretty.slice(0, 78) + '…';
      tip.textContent = pretty;
      tip.hidden = false;
      place(e);
    });
    document.addEventListener('mousemove', function (e) { if (!tip.hidden) place(e); });
    document.addEventListener('mouseout', function (e) {
      if (e.target.closest && e.target.closest('a.ref')) tip.hidden = true;
    });
    document.addEventListener('scroll', function () { tip.hidden = true; }, true);
  }

  function place(e) {
    var pad = 15, w = tip.offsetWidth, h = tip.offsetHeight;
    var x = e.clientX + pad, y = e.clientY + pad;
    if (x + w > window.innerWidth  - 8) x = e.clientX - w - pad;
    if (y + h > window.innerHeight - 8) y = e.clientY - h - pad;
    tip.style.left = Math.max(8, x) + 'px';
    tip.style.top  = Math.max(8, y) + 'px';
  }

  // ── tables ───────────────────────────────────────────────────────────
  function tbl(rows, head, tone) {
    return '<div class="tbl-wrap"><table class="wtbl" style="--tone:' + tone + '">' +
      '<thead><tr>' + head.map(function (h) { return '<th>' + h + '</th>'; }).join('') + '</tr></thead>' +
      '<tbody>' + rows.map(function (r) {
        return '<tr>' + r.map(function (c, i) {
          return '<td' + (i === 1 || i === 2 ? ' class="num"' : '') + '>' + c + '</td>';
        }).join('') + '</tr>';
      }).join('') + '</tbody></table></div>';
  }

  function monthlyTable() {
    var head = ['Month', 'Total', 'US', 'China', 'Russia', 'Europe', 'India', 'Japan', 'Failed'];
    return '<div class="tbl-wrap"><table class="wtbl tight" style="--tone:var(--c-rpo)">' +
      '<thead><tr>' + head.map(function (h) { return '<th>' + h + '</th>'; }).join('') + '</tr></thead>' +
      '<tbody>' + D.MONTHS.map(function (m) {
        var s = m.s;
        var cells = [m.label, '<b>' + s[0] + '</b>', s[1] || '·', s[2] || '·', s[3] || '·',
                     s[4] || '·', s[5] || '·', s[6] || '·',
                     s[7] ? '<b style="color:var(--c-debris)">' + s[7] + '</b>' : '·'];
        return '<tr>' + cells.map(function (c, i) {
          return '<td' + (i ? ' class="num"' : '') + '>' + c + '</td>';
        }).join('') + '</tr>';
      }).join('') + '</tbody></table></div>';
  }

  function renderLaunch() {
    var L = D.LAUNCH;
    $('wrap-launch').innerHTML =
      '<h3 class="sub-h" style="color:var(--c-usa)">Calendar 2026, to 14 December</h3>' +
      tbl(L.y2026, ['Nation', 'Launches', 'Share', 'Notes'], 'var(--c-usa)') +
      '<h3 class="sub-h" style="color:var(--c-russia)">December 2025, for the record</h3>' +
      tbl(L.dec25, ['Nation', 'Launches', 'Share', 'Notes'], 'var(--c-russia)') +
      '<h3 class="sub-h" style="color:var(--c-rpo)">Month by month</h3>' +
      monthlyTable() +
      '<div class="caveat">' + fmt(L.note) + '<br><br>' + fmt(
        '**The one-company problem.** SpaceX flew 46% of all orbital launches in 2026 and over half in 2025. ' +
        'No operator has ever held that share, and the figure counts neither its constellation nor its defence ' +
        'contracts. Both vehicles meant to provide an alternative failed this year: New Glenn in April and ' +
        'Vulcan in November. Counts come from [the Launch Library database](' + D.LL + '), the open catalogue ' +
        'most launch trackers run on — [Next Spaceflight](' + D.NSF + ') among them — cross-checked against ' +
        'Wikipedia\'s [2026](' + D.W26 + ') and [2025](' + D.W25 + ') manifests.') +
      '</div>';
  }

  function renderPred() {
    $('wrap-pred').innerHTML = '<div class="grid2">' + D.PRED.map(function (p) {
      return '<div class="pred" style="--tone:' + CATS[p.k].c + '">' +
        '<div class="pred-top"><h3>' + p.h + '</h3>' +
        '<span class="conf ' + p.conf + '">' + p.cl + '</span></div>' +
        '<ul>' + p.li.map(function (l) { return '<li>' + fmt(l) + '</li>'; }).join('') + '</ul>' +
        '</div>';
    }).join('') + '</div>';
  }

  function renderFoot() {
    $('wrap-foot').innerHTML = fmt(
      '**About this page.** Compiled 14 December 2026, covering 1 December 2025 to 14 December 2026. ' +
      'Launch dates, vehicles and outcomes come from [the Launch Library](' + D.LL + ') — 371 records across ' +
      'the window — the open database most launch trackers run on, [Next Spaceflight](' + D.NSF + ') among ' +
      'them. Everything else is linked on the words that claim it.<br><br>' +
      'Reported claims are marked as reported throughout. The Shiyan-33 weapon test is Reuters citing three ' +
      'people; the Shijian-25 refuelling is inferred from orbital behaviour; and not one of the year\'s five ' +
      'break-ups has a confirmed cause. None of it is written here as fact.<br><br>' +
      '<a href="news-archive.html">&larr; back to the Ticker Tape Archive</a>');
  }

  function boot() {
    renderNums();
    renderMonths();
    renderDossiers();
    renderLaunch();
    renderPred();
    renderFoot();
    buildModal();
    buildTip();

    $('wrap-months').addEventListener('click', function (e) {
      var c = e.target.closest('.mcard');
      if (c) openMonth(+c.dataset.m);
    });
    $('wrap-deep').addEventListener('click', function (e) {
      var c = e.target.closest('.dcard');
      if (c) openDossier(+c.dataset.d);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

  window.__wrap = {
    months: D.MONTHS, dossiers: D.DOSSIERS, pred: D.PRED,
    openMonth: openMonth, openDossier: openDossier, close: function () { closeModal(); }
  };
})();

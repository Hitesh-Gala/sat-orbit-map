// NAZAR news archive — the click-through repository behind the "TICKER TAPE"
// label.  Reads the persistent archive from news-core.js, renders it grouped by
// day, and exports plain-text PDFs (one combined chronological document, or one
// per article) via jsPDF.

(function () {
  const NN = window.NazarNews;
  const $ = id => document.getElementById(id);
  if (!NN) { $('news-list').innerHTML = '<div class="news-empty">news-core.js failed to load.</div>'; return; }
  const esc = NN.esc;

  const DOMAIN_MAX = 60;          // the band is an index, not a second archive

  let filterText = '';
  let chinaOnly = false;
  let milOnly = false;
  let sortNewestFirst = true;
  let currentItems = [];

  function setStatus(msg, isErr) {
    const el = $('news-status');
    el.textContent = msg || '';
    el.classList.toggle('err', !!isErr);
  }

  // ---- Selection ---------------------------------------------------------
  function getFiltered() {
    const q = filterText.trim().toLowerCase();
    let items = NN.getArchive();
    if (chinaOnly) items = items.filter(NN.isChinaItem);
    if (milOnly) items = items.filter(NN.isDomainItem);
    if (q) items = items.filter(it =>
      ((it.title || '') + ' ' + (it.desc || '') + ' ' + (it.source || '')).toLowerCase().includes(q));
    return items.slice().sort((a, b) => sortNewestFirst
      ? new Date(b.pubDate) - new Date(a.pubDate)
      : new Date(a.pubDate) - new Date(b.pubDate));
  }

  // ---- Render ------------------------------------------------------------
  function updateMeta() {
    const all = NN.getArchive();
    const el = $('news-meta');
    if (!all.length) { el.textContent = 'No headlines gathered yet — hit ⟳ Refresh to pull the feeds.'; return; }
    const meta = NN.getMeta();
    const dates = all.map(it => +new Date(it.pubDate)).filter(Number.isFinite).sort((a, b) => a - b);
    const first = NN.fmtLong(new Date(dates[0]).toISOString());
    const last  = NN.fmtLong(new Date(dates[dates.length - 1]).toISOString());
    const chinaN = all.filter(NN.isChinaItem).length;
    const refreshed = meta.last ? new Date(meta.last).toUTCString().replace('GMT', 'UTC') : '—';
    el.innerHTML =
      `<strong>${all.length}</strong> headlines · <strong>${chinaN}</strong> China-related · ` +
      `<strong>${all.filter(NN.isDomainItem).length}</strong> military / SSA · ` +
      `from <strong>${esc(first)}</strong> to <strong>${esc(last)}</strong><br>` +
      `Sources answering: <strong>${meta.okFeeds ?? '—'}</strong>/<strong>${meta.feeds ?? NN.FEEDS.length}</strong> · ` +
      `last refreshed <strong>${esc(refreshed)}</strong>`;
  }

  // ---- The Military / SSA band ------------------------------------------
  // Everything in the domain, newest first, as one compact list rather than
  // scattered through the days.  It follows the text filter so a search still
  // reaches it, but not the two checkboxes: it IS the defence view, and a
  // "China only" tick should narrow the page under it, not empty this.
  const TAG_CLASS = { 'Break-up': 'k-break', 'Proximity op': 'k-rpo' };

  function renderDomain() {
    const q = filterText.trim().toLowerCase();
    let items = NN.getArchive().filter(NN.isDomainItem);
    if (q) items = items.filter(it =>
      ((it.title || '') + ' ' + (it.desc || '') + ' ' + (it.source || '')).toLowerCase().includes(q));
    items.sort((a, b) => new Date(b.pubDate) - new Date(a.pubDate));

    const breaks = items.filter(NN.isEventItem).length;
    const rpos = items.filter(it => !NN.isEventItem(it) && NN.isRpoItem(it)).length;
    $('news-domain-count').textContent = items.length
      ? items.length + ' in the archive · ' + breaks + ' break-up or fragmentation · ' +
        rpos + ' close approach or inspection'
      : 'nothing in this domain yet';

    const shown = items.slice(0, DOMAIN_MAX);
    $('news-domain-body').innerHTML = shown.map(it => {
      const tag = NN.domainTag(it);
      return '<div class="nd-row">' +
        '<span class="nd-date">' + esc(NN.fmtShort(it.pubDate)) + '</span>' +
        '<span class="nd-tag ' + (TAG_CLASS[tag] || 'k-mil') + '">' + esc(tag) + '</span>' +
        '<a class="nd-head" href="' + esc(it.link) + '" target="_blank" rel="noopener noreferrer">' +
          esc(it.title) + '</a>' +
        '<span class="nd-from">' + esc(it.source) + '</span>' +
      '</div>';
    }).join('') + (items.length > shown.length
      ? '<div class="nd-more">' + (items.length - shown.length) +
        ' older items in this domain are in the list below — tick <b>Defence &amp; SSA only</b> to see them all.</div>'
      : '');
  }

  function render() {
    renderDomain();
    const items = getFiltered();
    currentItems = items;
    const list = $('news-list');

    if (!items.length) {
      list.innerHTML = `<div class="news-empty">${
        NN.getArchive().length ? 'No headlines match your filter.'
                               : 'No headlines gathered yet. Hit ⟳ Refresh to pull the feeds.'}</div>`;
      updateMeta();
      return;
    }

    const parts = [];
    let lastDay = null;
    items.forEach((it, i) => {
      const dayKey = NN.fmtDayKey(it.pubDate);
      if (dayKey !== lastDay) { parts.push(`<h2 class="news-day">${esc(NN.fmtDayLabel(it.pubDate))}</h2>`); lastDay = dayKey; }
      const cn = NN.isChinaItem(it), mil = NN.isDomainItem(it);
      parts.push(
        `<article class="news-card${cn ? ' cn' : ''}">` +
          `<div class="news-card-top">` +
            `<span class="news-num">${i + 1}</span>` +
            `<span class="news-date">${esc(NN.fmtLong(it.pubDate))}</span>` +
            `<span class="news-src cat-${esc(it.cat || 'Press')}">${esc(it.source)}</span>` +
            (cn ? `<span class="news-cn-tag">China</span>` : '') +
            (mil ? `<span class="news-mil-tag">${esc(NN.domainTag(it))}</span>` : '') +
          `</div>` +
          `<a class="news-title" href="${esc(it.link)}" target="_blank" rel="noopener noreferrer">${esc(it.title)}</a>` +
          (it.desc ? `<p class="news-desc">${esc(it.desc)}</p>` : '') +
          `<div class="news-card-actions">` +
            `<a class="news-open" href="${esc(it.link)}" target="_blank" rel="noopener noreferrer">Read source ↗</a>` +
            `<button type="button" class="news-pdf-one" data-idx="${i}">⬇ PDF</button>` +
          `</div>` +
        `</article>`
      );
    });
    list.innerHTML = parts.join('');
    list.querySelectorAll('.news-pdf-one').forEach(btn => {
      btn.addEventListener('click', () => {
        const it = currentItems[+btn.dataset.idx];
        if (it) downloadOnePdf(it);
      });
    });
    updateMeta();
  }

  // ---- PDF ---------------------------------------------------------------
  function newDoc() {
    const jsPDF = window.jspdf && window.jspdf.jsPDF;
    if (!jsPDF) return null;
    return new jsPDF({ unit: 'pt', format: 'a4' });
  }

  // Plain-text renderer with manual pagination.  Each article: a rule, a grey
  // meta line, the headline (bold), the snippet, then the source URL.
  function writeArticles(doc, items, title, sub) {
    const pw = doc.internal.pageSize.getWidth();
    const ph = doc.internal.pageSize.getHeight();
    const M = 48, maxW = pw - M * 2;
    let y = M;
    const line = (text, size, style, color, lh) => {
      doc.setFont('helvetica', style); doc.setFontSize(size); doc.setTextColor(color[0], color[1], color[2]);
      const lines = doc.splitTextToSize(String(text == null ? '' : text), maxW);
      for (const ln of lines) { if (y > ph - M) { doc.addPage(); y = M; } doc.text(ln, M, y); y += lh; }
    };

    line(title, 20, 'bold', [20, 20, 20], 26);
    if (sub) line(sub, 10.5, 'normal', [90, 90, 90], 15);
    y += 6;

    items.forEach((it, i) => {
      if (y > ph - M - 72) { doc.addPage(); y = M; }
      doc.setDrawColor(205); doc.setLineWidth(0.6); doc.line(M, y, pw - M, y); y += 15;
      line(`${i + 1}.  ${NN.fmtLong(it.pubDate)}  ·  ${it.source}${NN.isChinaItem(it) ? '  ·  CHINA' : ''}`, 9, 'bold', [110, 110, 110], 13);
      line(it.title, 13, 'bold', [15, 15, 15], 17);
      if (it.desc) line(it.desc, 10.5, 'normal', [45, 45, 45], 15);
      line(it.link, 8.5, 'normal', [40, 90, 180], 12);
      y += 10;
    });

    const pages = doc.getNumberOfPages();
    for (let p = 1; p <= pages; p++) {
      doc.setPage(p);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(8); doc.setTextColor(150);
      doc.text('NAZAR · Ticker Tape Archive', M, ph - 20);
      doc.text(`${p} / ${pages}`, pw - M, ph - 20, { align: 'right' });
    }
  }

  function downloadAllPdf() {
    const asc = getFiltered().slice().sort((a, b) => new Date(a.pubDate) - new Date(b.pubDate));
    if (!asc.length) { setStatus('Nothing to export yet.', true); return; }
    const doc = newDoc();
    if (!doc) { setStatus('PDF library not loaded — check your connection and retry.', true); return; }
    const range = `${NN.fmtLong(asc[0].pubDate)}  —  ${NN.fmtLong(asc[asc.length - 1].pubDate)}`;
    writeArticles(doc, asc, 'NAZAR — Space News Archive',
      `Chronological repository of ticker-tape headlines · ${asc.length} articles\n` +
      `${range}\nGenerated ${new Date().toUTCString()}`);
    doc.save('nazar-space-news-archive.pdf');
    setStatus(`Exported ${asc.length} articles to a chronological PDF.`);
  }

  function downloadOnePdf(it) {
    const doc = newDoc();
    if (!doc) { setStatus('PDF library not loaded — check your connection and retry.', true); return; }
    writeArticles(doc, [it], 'NAZAR — Space News', `Generated ${new Date().toUTCString()}`);
    const slug = (it.title || 'article').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 50) || 'article';
    doc.save(`nazar-${slug}.pdf`);
  }

  // ---- Refresh -----------------------------------------------------------
  async function doRefresh(force) {
    const btn = $('news-refresh');
    btn.disabled = true;
    setStatus('Pulling feeds…');
    try {
      await NN.refresh(force === true);
      render();
      setStatus('Archive updated.');
    } catch (e) {
      console.warn('archive refresh failed', e);
      setStatus('Refresh failed — showing what we have.', true);
      render();
    } finally {
      btn.disabled = false;
    }
  }

  // ---- Wire up -----------------------------------------------------------
  $('news-filter').addEventListener('input', e => { filterText = e.target.value; render(); });
  $('news-cn-only').addEventListener('change', e => { chinaOnly = e.target.checked; render(); });
  $('news-mil-only').addEventListener('change', e => { milOnly = e.target.checked; render(); });
  $('news-sort').addEventListener('click', () => {
    sortNewestFirst = !sortNewestFirst;
    $('news-sort').textContent = sortNewestFirst ? '↓ Newest first' : '↑ Oldest first';
    render();
  });
  $('news-refresh').addEventListener('click', () => doRefresh(true));
  $('news-pdf-all').addEventListener('click', downloadAllPdf);

  // ---- SOURCES pop-up ----------------------------------------------------
  // The feed list is read from NazarNews.FEEDS so this can never drift from
  // what is actually pulled; the notes and the hand-watched list below are
  // the only things maintained here.
  const FEED_NOTE = {
    'SpaceNews': 'Space-industry daily. Andrew Jones files his China coverage here — including the Yaogan-50 (02) break-up.',
    'SpaceNews · China': 'The same newsroom’s China tag feed.',
    'Space.com': 'Popular space news; also carries Andrew Jones as a contributing writer.',
    'NASASpaceflight': 'Launch-by-launch reporting and forums.',
    'Spaceflight Now': 'Launch schedule and mission coverage.',
    'Spaceflight Now · China': 'Its China tag feed.',
    'Payload': 'Space-business and policy briefing.',
    'Ars Technica': 'Rocket Report and space analysis.',
    'Gizmodo': 'General tech/science; space stories only.',
    'Futurism': 'General science; space stories only.',
    'NASA': 'The agency’s own releases.',
    'ESA': 'European Space Agency releases.',
    'China Space News Roundup': 'Andrew Jones’ own newsletter on the Chinese space programme (Substack) — posts rarely, but watched so nothing is missed.',
    'China Space Monitor': 'Blaine Curcio’s newsletter on the Chinese space industry (Substack).',
    'Integrity ISR': 'ISR and space-power analysis — it carried the Kosmos 2612 / ICEYE-X36 approach two days after the pass, when no other feed here had it. Space and ISR pieces only.',
    'SpaceNews · Military': 'The same newsroom’s military-space tag feed.',
    'SpaceNews · Space Force': 'Its Space Force tag feed.',
    'Air & Space Forces': 'Air & Space Forces Magazine (AFA) — heavy Space Force and counterspace coverage. Space and ISR stories only.',
    'LeoLabs': 'Commercial radar tracking; publishes break-up and conjunction analysis.',
    'ESA Space Safety': 'ESA’s debris and planetary-defence office.',
    'Breaking Defense · Space': 'Defence trade press — it broke the Kosmos 2612 stalking of ICEYE.',
    'Defense News · Space': 'Defence trade press, space desk.',
    'US Space Force': 'Service releases.',
  };

  // Followed by hand — X/Twitter gives no public feed a browser can read, so
  // these can't be pulled automatically. Listed for the record.
  const WATCHED = [
    ['Andrew Jones', 'https://x.com/AJ_FI', '@AJ_FI — breaks Chinese launch and anomaly news; his articles arrive via SpaceNews, Space.com and his Substack.'],
    ['Jonathan McDowell', 'https://planet4589.org/space/jsr/jsr.html', 'Jonathan’s Space Report and @planet4589 — catalogue analysis; the 43-fragment Yaogan-50 count was his reading of US tracking data.'],
    ['Byron Wan', 'https://x.com/Byron_Wan', '@Byron_Wan — Chinese space documents and orbital data.'],
    ['Space-Track.org / 18th SDS', 'https://www.space-track.org/', 'The US catalogue itself. Not a news feed — it is what NAZAR’s trackers plot, including the Yaogan-50 fragments on the Debris Tracker.'],
    ['Reuters', 'https://www.reuters.com/science/', 'Ran the China–Pakistan astronaut training story first in the Western press. Reuters withdrew its public RSS, so it reaches the archive through the Google News searches rather than a feed of its own.'],
    ['COMSPOC · Slingshot · ExoAnalytic', 'https://comspoc.com/', 'Commercial space surveillance. They publish close-approach and break-up analysis in briefings and on social media rather than in a readable feed, so they are watched, not polled.'],
    ['NASA Orbital Debris Program Office', 'https://orbitaldebris.jsc.nasa.gov/', 'The quarterly debris news is a PDF rather than a feed; it is where fragment counts are finally settled.'],
    ['Pixxel', 'https://www.pixxel.space/', 'The hyperspectral constellation. Its site is a Webflow build with no feed of any kind, and LinkedIn and X expose nothing a web page may read — so the company is followed through a news search on its name instead, which is what the Pixxel topic search below is.'],
    ['Next Spaceflight', 'https://nextspaceflight.com/launches/', 'The near-real-time launch manifest everyone uses — and it publishes no RSS feed, while its API page says only that free limited access is under consideration. So it cannot be subscribed to. What it is built on can be: the Launch Library (The Space Devs) is the open launch database most trackers run on, and it is now polled directly as a feed above. Same records, same freshness, a source that allows it.'],
  ];

  const GROUPS = [
    ['China', 'China-focused feeds'],
    ['SSA', 'ISR, space domain awareness and military space'],
    ['Press', 'Space press'],
    ['Agency', 'Space agencies'],
  ];

  const originOf = url => { try { return new URL(url).origin; } catch { return url; } };

  function googleQuery(url) {
    try { return decodeURIComponent(new URL(url).searchParams.get('q') || '').replace(/\+/g, ' '); }
    catch { return ''; }
  }

  function sourceRow(name, href, note) {
    return '<div class="news-src"><span class="nm">' + esc(name) + '</span>' +
      '<span class="dsc">' + esc(note || '') +
      (href ? ' <a href="' + esc(href) + '" target="_blank" rel="noopener">' + esc(NN.hostOf(href) || href) + '</a>' : '') +
      '</span></div>';
  }

  function renderSources() {
    const feeds = NN.FEEDS;
    let html = '<h2 id="news-src-title">Sources</h2>' +
      '<div class="sub">Every site and newsletter NAZAR pulls for the Ticker Tape — ' + feeds.length +
      ' feeds, refreshed at most twice an hour and merged into this archive.</div>';

    for (const [cat, heading] of GROUPS) {
      const rows = feeds.filter(f => f.cat === cat && !f.google);
      if (!rows.length) continue;
      html += '<div class="news-src-group"><h3>' + esc(heading) + '</h3>' +
        rows.map(f => sourceRow(f.source, originOf(f.url), FEED_NOTE[f.source])).join('') +
        '</div>';
    }

    const searches = feeds.filter(f => f.google);
    if (searches.length) {
      html += '<div class="news-src-group"><h3>Topic searches</h3>' +
        searches.map(f => sourceRow(f.source, 'https://news.google.com/',
          'Any outlet matching “' + googleQuery(f.url) + '”. Catches stories the feeds above have already rotated past.')).join('') +
        '</div>';
    }

    html += '<div class="news-src-group"><h3>Followed by hand — not auto-monitored</h3>' +
      WATCHED.map(w => sourceRow(w[0], w[1], w[2])).join('') + '</div>';

    html += '<div class="news-src-note">Feeds are fetched through public CORS proxies, so a source can occasionally miss a pull; ' +
      'nothing already archived is ever lost when that happens. X/Twitter accounts have no public feed a web page may read — ' +
      'they are listed above only to say whose reporting reaches the ticker by other routes.</div>';

    $('news-src-body').innerHTML = html;
  }

  const srcModal = $('news-src-modal');
  function openSources() {
    renderSources();
    srcModal.hidden = false;
    srcModal.setAttribute('aria-hidden', 'false');
    srcModal.querySelector('.news-modal-card').scrollTop = 0;
  }
  function closeSources() {
    srcModal.hidden = true;
    srcModal.setAttribute('aria-hidden', 'true');
  }
  $('news-sources').addEventListener('click', openSources);
  $('news-src-close').addEventListener('click', closeSources);
  srcModal.addEventListener('click', e => { if (e.target === srcModal) closeSources(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !srcModal.hidden) closeSources(); });

  // Instant paint from the archive, then a throttled background refresh.
  render();
  if (!NN.getArchive().length) setStatus('Fetching space-news feeds…');
  NN.refresh(false)
    .then(() => { render(); if (!$('news-status').classList.contains('err')) setStatus(''); })
    .catch(() => setStatus('Could not reach the feeds right now — try ⟳ Refresh.', true));
})();

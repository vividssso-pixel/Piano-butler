/* Piano Butler: the Listen popup on every repertoire list page (her 21 Dec 2026, 17:54: "동영상 누르면 바로 팝업창으로").
   window.pbVideo.open(query, label): a popup on the page plays the first YouTube result for the query.
   - A video found once is remembered in this browser (localStorage), so a second Listen costs no search.
   - The search (YouTube Data API, a shared daily limit) can fail: then the popup stays and offers
     "Watch on YouTube" instead of opening a new tab by itself. After a limit error no more searches this visit.
   - Links to a YouTube search (a[href*="youtube.com/results?search_query="]) open the popup too, unless the
     reader asks for a new tab (Ctrl / Cmd / Shift / middle click).
   - Before a search the shared list lib/pb-videos.json is read (once a visit): a video anyone found and that was
     merged into it plays for everyone with no search (her 22 Dec 2026).
   GA4: video_open {page, how: saved | shared | found | none; found also sends vq (the query) and vid (the video)}. */
(function () {
  if (window.pbVideo) return;
  var KEY = 'AIzaSyAUydn17tJCoduix-iv7f7bKfXweIrR6Mg';
  var page = (location.pathname.split('/').pop() || 'page').replace(/\.html$/, '');
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function sess(k, v) { try { if (v === undefined) return sessionStorage.getItem(k); sessionStorage.setItem(k, v); } catch (e) { return null; } }
  function ev(how, more) { try { if (typeof window.gtag === 'function') { var p = { page: page, how: how }; if (more) for (var k in more) p[k] = more[k]; window.gtag('event', 'video_open', p); } } catch (e) {} }
  var listUrl = (function () { try { var c = document.currentScript && document.currentScript.src; if (c) return c.replace(/pb-video\.js.*$/, 'pb-videos.json'); } catch (e) {} return ''; })();
  var listP = null;
  function shared() {
    if (!listP) listP = (listUrl && window.fetch ? fetch(listUrl).then(function (r) { return r.ok ? r.json() : {}; }) : Promise.resolve({})).then(function (d) { return d && typeof d === 'object' ? d : {}; }).catch(function () { return {}; });
    return listP;
  }
  function resultsUrl(q) { return 'https://www.youtube.com/results?search_query=' + encodeURIComponent(q); }

  var css = '.pbv{position:fixed;inset:0;background:rgba(15,16,40,.75);z-index:9999;display:flex;align-items:center;justify-content:center;padding:16px}' +
    '.pbv-box{background:#26296b;border-radius:16px;overflow:hidden;width:100%;max-width:800px;box-shadow:0 25px 60px rgba(0,0,0,.5);font-family:Inter,system-ui,sans-serif}' +
    '.pbv-h{display:flex;align-items:center;gap:12px;padding:10px 10px 10px 16px}' +
    '.pbv-h span{flex:1;color:#e8e1d0;font-size:13px;font-weight:700;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}' +
    '.pbv-x{color:#c9cae0;background:none;border:0;cursor:pointer;font-size:20px;line-height:1;width:40px;height:40px;border-radius:8px}.pbv-x:hover,.pbv-x:focus-visible{background:rgba(255,255,255,.12);color:#fff}' +
    '.pbv-v{position:relative;padding-bottom:56.25%;height:0;background:#000}' +
    '.pbv-v iframe{position:absolute;inset:0;width:100%;height:100%;border:0}' +
    '.pbv-m{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#c9cae0;font-size:14px;text-align:center;padding:16px}' +
    '.pbv-m a{display:inline-block;background:#e4572e;color:#fff;font-weight:700;text-decoration:none;border-radius:10px;padding:10px 18px;font-size:15px}' +
    '.pbv-m a:hover{background:#cf4a23}' +
    '.pbv-f{display:flex;justify-content:flex-end;padding:8px 14px;font-size:12px}.pbv-f a{color:#c9cae0;text-decoration:none}.pbv-f a:hover{color:#fff;text-decoration:underline}';
  var st = document.createElement('style'); st.textContent = css; (document.head || document.documentElement).appendChild(st);

  var root = null, back = null, seq = 0;
  function close() {
    if (!root) return; seq++;
    root.remove(); root = null; document.removeEventListener('keydown', onKey, true);
    try { if (back && back.focus) back.focus(); } catch (e) {}
  }
  function onKey(e) { if (e.key === 'Escape') { e.preventDefault(); close(); } }
  function el(tag, cls, text) { var x = document.createElement(tag); if (cls) x.className = cls; if (text != null) x.textContent = text; return x; }

  function shell(label, q) {
    close(); back = document.activeElement;
    root = el('div', 'pbv'); root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-label', label || 'Video');
    var box = el('div', 'pbv-box'), h = el('div', 'pbv-h'), t = el('span', '', label || ''), x = el('button', 'pbv-x', '\u2715');
    x.type = 'button'; x.setAttribute('aria-label', 'Close'); x.onclick = close;
    var v = el('div', 'pbv-v'), m = el('div', 'pbv-m', 'Finding a recording\u2026');
    var f = el('div', 'pbv-f'), a = el('a', '', 'More recordings on YouTube \u2197'); a.href = resultsUrl(q); a.target = '_blank'; a.rel = 'noopener noreferrer';
    v.appendChild(m); h.appendChild(t); h.appendChild(x); f.appendChild(a);
    box.appendChild(h); box.appendChild(v); box.appendChild(f); root.appendChild(box);
    root.addEventListener('click', function (e) { if (e.target === root) close(); });
    box.addEventListener('click', function (e) { e.stopPropagation(); });
    document.body.appendChild(root); document.addEventListener('keydown', onKey, true); x.focus();
    return { title: t, video: v };
  }
  function play(s, id, title) {
    if (title) s.title.textContent = title;
    s.video.textContent = '';
    var fr = document.createElement('iframe');
    fr.src = 'https://www.youtube.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0';
    fr.title = title || 'Video'; fr.setAttribute('allow', 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture');
    fr.setAttribute('allowfullscreen', '');
    s.video.appendChild(fr);
  }
  function none(s, q) {
    s.video.textContent = '';
    var m = el('div', 'pbv-m', 'This recording can\u2019t be shown here right now.');
    var a = el('a', '', 'Watch on YouTube \u2197'); a.href = resultsUrl(q); a.target = '_blank'; a.rel = 'noopener noreferrer';
    m.appendChild(a); s.video.appendChild(m); try { a.focus(); } catch (e) {}
  }

  function open(q, label) {
    q = String(q || '').replace(/\s+/g, ' ').trim(); if (!q) return;
    var s = shell(label, q), my = ++seq, k = 'pbv1:' + q.toLowerCase();
    var saved = null; try { saved = JSON.parse(store(k) || 'null'); } catch (e) {}
    if (saved && saved.id) { play(s, saved.id, saved.t); ev('saved'); return; }
    shared().then(function (L) {
      if (my !== seq) return;
      var hit = L[q.toLowerCase()], hid = hit && (typeof hit === 'string' ? hit : hit[0]);
      if (hid && /^[A-Za-z0-9_-]{11}$/.test(hid)) { play(s, hid, (hit && typeof hit !== 'string' && hit[1]) || label); ev('shared'); return; }
      search(s, q, label, my, k);
    });
  }
  function search(s, q, label, my, k) {
    if (sess('pbv1-off')) { none(s, q); ev('none'); return; }
    var url = 'https://www.googleapis.com/youtube/v3/search?part=snippet&type=video&maxResults=1&videoEmbeddable=true&q=' + encodeURIComponent(q) + '&key=' + KEY;
    fetch(url).then(function (r) { return r.json(); }).then(function (d) {
      if (my !== seq) return;
      var it = d && d.items && d.items[0];
      if (it && it.id && it.id.videoId) {
        var t = it.snippet && it.snippet.title ? String(it.snippet.title).replace(/&amp;/g, '&').replace(/&#39;/g, '\u2019').replace(/&quot;/g, '"') : label;
        store(k, JSON.stringify({ id: it.id.videoId, t: t })); play(s, it.id.videoId, t); ev('found', { vq: q.toLowerCase().slice(0, 100), vid: it.id.videoId });
      } else {
        if (d && d.error) sess('pbv1-off', '1');
        none(s, q); ev('none');
      }
    }).catch(function () { if (my === seq) { none(s, q); ev('none'); } });
  }
  window.pbVideo = { open: open, close: close };

  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    var a = e.target && e.target.closest ? e.target.closest('a[href*="youtube.com/results?search_query="]') : null;
    if (!a || (root && root.contains(a))) return;
    var q = ''; try { q = new URL(a.href).searchParams.get('search_query') || ''; } catch (x) {}
    if (!q) return;
    e.preventDefault();
    open(q, a.getAttribute('data-pbv-label') || q.replace(/\s+piano$/i, ''));
  });
})();

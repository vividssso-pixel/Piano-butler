/* Lesson screen: SAMPLE (Library, 23-25 Dec 2026). Held: used only by learn/p1-player-preview.html,
   learn/p2-, learn/p3- and learn/p4-player-preview.html.
   One file, two jobs.
   1. On a Learn chapter page (pageSide): Read & listen sits at the top as one small screen; the drill is fetched before
      the learner reaches it; the drill's result is shown on the page (8 of 10 or more: Next; under 8: parts to hear again).
   2. Inside the Read & listen frame, same site (frameSide): the reader is rearranged into that screen. The picture being
      talked about fills the screen, the caption has a fixed height, the controls are 48 px. It uses the reader's own
      data and functions; books/read/index-preview.html is NOT changed, and without this file it looks as before. */
(function () {
  'use strict';
  var SELF = document.currentScript ? document.currentScript.src : '';
  var inReader = false;
  try { inReader = typeof CH !== 'undefined' && !!document.getElementById('stage') && !!document.getElementById('lens'); } catch (e) {}
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ------------------------------------------------------------------ inside Read & listen */
  function frameSide() {
    var D = document, html = D.documentElement, cfg = window.PB_SCR || {};
    var sheet = D.getElementById('zoom'), stage = D.getElementById('stage'), lensEl = D.getElementById('lens'),
        sub = D.getElementById('sub'), side = D.getElementById('side'), reader = D.querySelector('.reader');
    function tell(m) { try { parent.postMessage(m, '*'); } catch (e) {} }
    var c0 = CH[ci];
    if (!sheet || !stage || !sub || !side || !reader || !c0 || !c0.clips) { tell({ pb: 'scr-ready', ok: false }); return; }

    /* The pictures of a chapter come from its page (PB_LESSON.figs): cut from the Handbook's own page (the print PDF) at
       2400 px a page, so they stay sharp when they fill the screen. b = [x, y, w, h] as parts of the page, set by hand.
       A chapter without a list falls back to the page itself.
       PB_LESSON.pic, also set by hand: a line whose words are about another picture than the one the rules below would
       pick. 'part:line' (both counted from 0) -> [from this second of the part, picture].
       A wide picture may also carry snap (where a close view may end, so that no name is cut) and names (the name of
       a key by the middle of its place: 'Bass C'). PB_LESSON.popcam: on a phone, the part of an example to show,
       by the example's file name or by 'part:line'. PB_LESSON.cam: a line whose camera is not the rule's:
       'part:line' -> [[from this second, 'stay' | 'next' (the next line's view) | 'whole' | [x, y, w, h] of the page], ...].
       A box is shown exactly as given (the screen is 2 : 1, so h = w / 2.832 fills it and nothing beside it peeps in).
       PB_LESSON.labels: true when the words printed inside the chapter's pictures light up as they are said (the
       reader's text highlights that lie inside the picture on the screen; all others stay off, as the caption has
       them). All of it set by hand, from the page itself. */
    var figs = (cfg.figs || []).map(function (f, i) { return { p: f.p, b: f.b, src: f.src, snap: f.snap || null, names: f.names || null, i: i }; });
    var pic = cfg.pic || {}, popcam = cfg.popcam || {}, popwide = cfg.popwide || {}, camset = cfg.cam || {}, labelsOn = !!cfg.labels;
    /* PB_LESSON.lights: 'part:line' -> lights for this screen only, in place of that line's own page lights: for a line said over another picture
       than the reader's page has there (a made picture, or one from another page). */
    (function () { var L = cfg.lights || {}, q; for (q in L) { var n = q.split(':'), k = CH[ci].clips[+n[0]], ln = k && k.l[+n[1]]; if (ln) ln.mk = (ln.mk || []).filter(function (m) { return m.pop || m.k === 'hi'; }).concat(L[q]); } })();
    var calm = false; try { calm = matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
    var touch = false; try { touch = matchMedia('(hover: none)').matches; } catch (e) {}

    var css = [
      'html.scr,html.scr body{background:#fff}html.scr body{padding:0}',
      'html.scr .top,html.scr .prac,html.scr .nextch,html.scr #mplay,html.scr .nav{display:none!important}',
      'html.scr #veil{display:none!important}',   // a lesson that plays only some of the reader's parts (?clips=): no "later" covers over the picture
      'html.scr .desk{display:block;max-width:none;margin:0;padding:0}',
      'html.scr .reader{max-width:none;width:100%;position:relative}',
      'html.scr .sheet{display:block;aspect-ratio:2/1;border-radius:0;box-shadow:none;background:#fff;cursor:pointer;outline:0;-webkit-tap-highlight-color:transparent}',
      'html.scr .stage{position:absolute;left:0;top:0;width:100%;aspect-ratio:1000/1416;transform-origin:0 0;transition:none}',
      'html.scr .stage.scin{animation:scin .28s ease}@keyframes scin{from{opacity:0}to{opacity:1}}',
      'html.scr .sheet::before,html.scr .sheet::after{content:"";position:absolute;top:0;bottom:0;width:26px;z-index:2;pointer-events:none;opacity:0;transition:opacity .25s ease}',   // a picture that goes on past the screen's edge fades out there
      'html.scr .sheet::before{left:0;background:linear-gradient(90deg,#fff,rgba(255,255,255,0))}html.scr .sheet::after{right:0;background:linear-gradient(270deg,#fff,rgba(255,255,255,0))}',
      'html.scr.scr-zl .sheet::before,html.scr.scr-zr .sheet::after{opacity:1}',
      'html.scr #img{position:absolute;left:0;top:0;width:100%;height:100%;visibility:hidden}html.scr.scr-raw #img{visibility:visible}',
      'html.scr .scf{position:absolute;display:none;max-width:none}',
      'html.scr .mkhi,html.scr .hl{display:none}html.scr.scr-raw .mkhi,html.scr.scr-raw .hl,html.scr .mkhi.infig{display:block;opacity:.62}',
      'html.scr #ov2 .mknote{animation:none!important}html.scr .sub .phint{color:#5d6096}html.scr .hintgone .hmask{position:absolute;background:#fff}',   // a note that stays lit from one line to the next does not blink; the pause hint: 5.6 to 1 on white
      'html.scr .mkbadge{font-size:calc(clamp(13px,2.4vw,18px) / var(--s,1));animation:none!important}html.scr .stage.scglide .mkbadge{transition:font-size .7s ease-in-out}',   // a letter said for a fifth of a second is there at once
      'html.scr #scrname{display:none;z-index:3;white-space:nowrap;padding:0 .62em;transform:translate(calc(-50% + var(--dx,0px)),-118%);animation:none!important}html.scr.scr-named #scrname{display:block}',
      'html.scr.scr-named #ov2 .mkbadge:not(#scrname){display:none!important}',
      'html.scr #lens:not(:empty){background:transparent}',
      'html.scr #lens .popl{position:absolute!important;left:0!important;top:0!important;bottom:auto!important;transform:none!important;width:100%!important;height:100%;max-width:none;border:0;border-radius:0;box-shadow:none;padding:0;display:block!important;overflow:hidden;background:#fff;animation:none!important;opacity:1;transition:opacity .25s ease;pointer-events:none}',
      'html.scr #lens .popl.wait{opacity:0}',
      'html.scr #lens .popw{position:absolute;left:0;top:0;transform-origin:0 0}html.scr #lens .popw.scnew{animation:scin .28s ease}html.scr #lens .popw.scgone{animation:scout .28s ease forwards}',
      '@keyframes scout{from{opacity:1}to{opacity:0}}html.scr .sheet .scghost{position:absolute;max-width:none;pointer-events:none;animation:scout .28s ease forwards}',
      'html.scr #lens .popl img{display:block;position:static;width:100%!important;height:100%!important;border-radius:0;max-width:none;max-height:none!important;margin:0!important}',
      'html.scr .sub{display:block!important;position:relative;bottom:auto;z-index:auto;box-shadow:none;margin:8px 0 0;border:0;border-radius:0;background:transparent;padding:0 14px;font-size:16px;line-height:1.4;height:5.6em;min-height:0;overflow:hidden;color:#26296b;scroll-behavior:smooth}',
      'html.scr .sub b{margin-right:7px}html.scr .sub b:empty{display:none}html.scr .sub mark{margin:0 -2px}',
      '@media (min-width:560px){html.scr .sub{font-size:17px;height:4.2em}}',
      '#scrprog{display:flex;gap:3px;padding:0 14px;margin-top:10px}',
      '#scrprog i{display:block;height:4px;border-radius:2px;background:#e3e1ee;overflow:hidden;min-width:6px}',
      '#scrprog b{display:block;height:100%;width:0;background:#e4572e}#scrprog i.done b{width:100%!important}',
      '#scrbar{padding:8px 12px 12px}',
      '#scrbar .r1{display:grid;grid-template-columns:1fr auto 1fr;align-items:center}',
      '#scrbar .mid{display:flex;align-items:center;gap:8px}',
      "#scrbar button{font:700 15px/1 'Atkinson Hyperlegible',system-ui,sans-serif;color:#26296b;background:#fff;border:1.5px solid #e3e1ee;border-radius:12px;min-width:48px;min-height:48px;padding:0 12px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:6px;-webkit-tap-highlight-color:transparent}",
      '#scrbar button:disabled{opacity:.35;cursor:default}',
      '#scrbar #sbPlay{background:#e4572e;border-color:#e4572e;color:#fff;min-width:76px;min-height:52px;border-radius:26px}',
      '#scrbar #sbRate{justify-self:end;min-width:56px;font-variant-numeric:tabular-nums}',
      '#scrbar #sbPage{justify-self:start;min-width:56px;padding:0 8px;font-size:13px;line-height:1.15;flex-direction:column;gap:0}',
      '#scrbar .r2{margin-top:8px}',
      '#scrbar #sbParts{width:100%;min-height:52px;justify-content:space-between;text-align:left;padding:6px 14px}',
      '#scrbar #sbParts span{min-width:0;display:block}',
      '#scrbar #sbParts small{display:block;font-size:11.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#5a5d8f;margin-bottom:3px}',
      '#scrbar #sbParts b{display:block;font-size:15px;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}',
      '#scrbar #sbParts i{font-style:normal;flex:none;margin-left:8px}html.scr-parts #scrbar #sbParts i{transform:rotate(180deg)}',
      'html.scr .side{display:none;position:static;border:0;border-top:1px solid #e3e1ee;border-radius:0;padding:10px 12px 12px;background:#fff}',
      'html.scr.scr-parts .side{display:block}',
      'html.scr .side>*:not(.clips){display:none!important}',
      'html.scr .clip{min-height:48px;font-size:15px;color:#26296b;cursor:pointer}',
      '#scrgo{position:absolute;left:50%;top:var(--goy,50%);transform:translate(-50%,-50%);width:76px;height:76px;border-radius:50%;border:0;background:#e4572e;color:#fff;box-shadow:0 6px 20px rgba(38,41,107,.28);display:none;align-items:center;justify-content:center;z-index:6;cursor:pointer;padding:0 0 0 6px}',
      'html.scr-idle #scrgo{display:flex}html.scr-short #scrgo{width:60px;height:60px}',
      '#scrbar button:focus-visible,#scrgo:focus-visible,html.scr .clip:focus-visible{outline:3px solid #26296b;outline-offset:2px}',
      '@media (max-width:340px){#scrgo{width:60px;height:60px}#scrbar{padding:8px 8px 10px}#scrbar .mid{gap:6px}#scrbar button{min-width:44px;padding:0 6px}#scrbar #sbPlay{min-width:64px}#scrbar #sbPage,#scrbar #sbRate{min-width:48px}html.scr .sub,#scrprog{padding-left:10px;padding-right:10px}}',
      '@media (prefers-reduced-motion:reduce){html.scr .stage.scin{animation:none!important}html.scr #lens .popl,html.scr .stage.scglide .mkbadge{transition:none}html.scr #lens .popw.scnew,html.scr #lens .popw.scgone,html.scr .sheet .scghost{animation:none!important}html.scr .sub{scroll-behavior:auto}}'
    ].join('\n');
    var st = D.createElement('style'); st.id = 'scr-css'; st.textContent = css; D.head.appendChild(st);
    html.classList.add('scr'); html.setAttribute('data-theme', 'light');

    var IC = {
      play: '<svg width="22" height="22" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 2.5v13l11-6.5z" fill="currentColor"/></svg>',
      pause: '<svg width="22" height="22" viewBox="0 0 18 18" aria-hidden="true"><rect x="3" y="2" width="4" height="14" rx="1" fill="currentColor"/><rect x="11" y="2" width="4" height="14" rx="1" fill="currentColor"/></svg>',
      prev: '<svg width="20" height="20" viewBox="0 0 18 18" aria-hidden="true"><path d="M11.5 3.5 6 9l5.5 5.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
      next: '<svg width="20" height="20" viewBox="0 0 18 18" aria-hidden="true"><path d="M6.5 3.5 12 9l-5.5 5.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
      big: '<svg width="34" height="34" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 2.5v13l11-6.5z" fill="currentColor"/></svg>'
    };

    /* the pictures */
    var veil = D.getElementById('veil');
    var fimg = figs.map(function (f) {
      var im = D.createElement('img'); im.className = 'scf'; im.alt = ''; im.decoding = 'async';
      im.style.left = f.b[0] * 100 + '%'; im.style.top = f.b[1] * 100 + '%'; im.style.width = f.b[2] * 100 + '%'; im.style.height = f.b[3] * 100 + '%';
      im.src = (cfg.base || '') + 'scr/' + f.src; stage.insertBefore(im, veil); return im;
    });

    /* the screen's own parts */
    var goBtn = D.createElement('button'); goBtn.id = 'scrgo'; goBtn.type = 'button'; goBtn.setAttribute('aria-label', 'Play'); goBtn.innerHTML = IC.big; sheet.appendChild(goBtn);
    var prog = D.createElement('div'); prog.id = 'scrprog'; prog.setAttribute('aria-hidden', 'true');
    c0.clips.forEach(function (k) { var s = D.createElement('i'); s.style.flex = (k.s || 10) + ' 1 0'; s.appendChild(D.createElement('b')); prog.appendChild(s); });
    reader.insertBefore(prog, sub);
    var segs = [].slice.call(prog.children);
    var bar = D.createElement('div'); bar.id = 'scrbar';
    bar.innerHTML = '<div class="r1"><button type="button" id="sbPage" aria-label="The book page"><span>Book</span><span>page</span></button><div class="mid"><button type="button" id="sbPrev" aria-label="Back one line">' + IC.prev + '</button><button type="button" id="sbPlay" aria-label="Play">' + IC.play + '</button><button type="button" id="sbNext" aria-label="On one line">' + IC.next + '</button></div><button type="button" id="sbRate" aria-label="Speed">1×</button></div>' +
      '<div class="r2"><button type="button" id="sbParts" aria-expanded="false"><span><small></small><b></b></span><i aria-hidden="true">▾</i></button></div>';
    reader.appendChild(bar);
    var bPrev = D.getElementById('sbPrev'), bPlay = D.getElementById('sbPlay'), bNext = D.getElementById('sbNext'), bRate = D.getElementById('sbRate'), bParts = D.getElementById('sbParts'), bPage = D.getElementById('sbPage');

    /* which picture a line is about */
    function boxOf(ms) {
      var x0 = 9, y0 = 9, x1 = -9, y1 = -9;
      ms.forEach(function (m) { m.r.forEach(function (r) { x0 = Math.min(x0, r[0]); y0 = Math.min(y0, r[1]); x1 = Math.max(x1, r[0] + r[2]); y1 = Math.max(y1, r[1] + r[3]); }); });
      return [x0, y0, x1 - x0, y1 - y0];
    }
    function figAt(p, bx) {
      var cx = bx[0] + bx[2] / 2, cy = bx[1] + bx[3] / 2;
      for (var i = 0; i < figs.length; i++) { var f = figs[i]; if (f.p === p && cx >= f.b[0] - 0.03 && cx <= f.b[0] + f.b[2] + 0.03 && cy >= f.b[1] - 0.03 && cy <= f.b[1] + f.b[3] + 0.03) return f; }
      return null;
    }
    function ownFig(ln, t) {   // 1 the keys lit now; 2 the keys this line lights; 3 the picture inside the part of the page being read
      var ms = (ln.mk || []).filter(function (m) { return !m.pop && m.k !== 'hi' && m.p; }), i, f;
      if (ms.length) {
        var a = ms.filter(function (m) { return t >= m.t && t < m.e; });
        if (!a.length) { var past = ms.filter(function (m) { return m.t <= t; }); past.sort(function (x, y) { return x.t - y.t; }); a = [past.length ? past[past.length - 1] : ms[0]]; }
        f = figAt(a[a.length - 1].p, boxOf(a)); if (f) return f;
      }
      var c = ln.cue, rg = c && (REG[c.p] || {})[c.r];
      if (rg) for (i = 0; i < figs.length; i++) { f = figs[i]; var cy = f.b[1] + f.b[3] / 2; if (f.p === c.p && cy >= rg.b[1] && cy <= rg.b[1] + rg.b[3]) return f; }
      return null;
    }
    var last = null;
    function figFor(k, li, t, clipNo, pure) {   // 0 set by hand; 4 the picture already up; 5 the next picture of this part; 6 the nearest picture on the page
      var ln = k.l[li], i, f = null, ov = clipNo >= 0 ? pic[clipNo + ':' + li] : null, page = (ln.cue && ln.cue.p) || k.p;
      if (ov) { for (i = 0; i < ov.length; i++) if (t >= ov[i][0] && figs[ov[i][1]]) f = figs[ov[i][1]]; if (f) return f; }
      f = ownFig(ln, t);
      if (f) { if (!pure) last = { clip: clipNo, f: f }; return f; }
      if (!pure && last && last.clip === clipNo && last.f.p === page) return last.f;
      for (i = li + 1; i < k.l.length; i++) { if (k.l[i].lens) break; f = ownFig(k.l[i], -1); if (f && f.p === page) return f; }
      var rg = ln.cue && (REG[ln.cue.p] || {})[ln.cue.r], y = rg ? rg.b[1] + rg.b[3] / 2 : 0.3, best = null, bd = 9;
      figs.forEach(function (g) { if (g.p === page) { var d = Math.abs(g.b[1] + g.b[3] / 2 - y); if (d < bd) { bd = d; best = g; } } });
      return best;
    }

    /* the camera: the picture fills the screen */
    var SW = 0, SH = 0, LH = 22, curKey = '', curSig = '', cam = null, camS = 1, camX = 0, prevFi = -1, glideUntil = 0;
    function measure() { SW = sheet.clientWidth; SH = sheet.clientHeight; LH = parseFloat(getComputedStyle(sub).lineHeight) || 22; }
    function scaleOf(b, px, py, cap) { return Math.min(1 / (b[2] + 2 * px), (0.5 * (1 - 2 * py)) / (b[3] * 1.416), cap); }   // the stage is 2 : 1, the page 1 : 1.416
    function camera(b, px, py, cap, dy) {
      if (!SW) measure(); if (!SW) return;
      var pw = SW, ph = SW * 1.416, S = scaleOf(b, px, py, cap);
      var v = 'translate(' + (SW / 2 - S * (b[0] + b[2] / 2) * pw).toFixed(1) + 'px,' + (SH / 2 + (dy || 0) * SH - S * (b[1] + b[3] / 2) * ph).toFixed(1) + 'px) scale(' + S.toFixed(4) + ')';
      if (stage.style.transform !== v) { stage.style.transform = v; stage.style.setProperty('--s', S.toFixed(3)); }
      var tr = !calm && performance.now() < glideUntil ? 'transform .7s ease-in-out' : 'none';
      if (stage.style.transition !== tr) { stage.style.transition = tr; stage.classList.toggle('scglide', tr !== 'none'); }   // the letters keep their size while the picture glides; on another picture they are the right size at once
      cam = b; camS = S; camX = SW / 2 - S * (b[0] + b[2] / 2) * pw;
    }
    function ghostFig() {   // the picture that leaves stays under the one that comes, and fades as it comes
      if (calm) return; var old = null, i; for (i = 0; i < fimg.length; i++) if (fimg[i].style.display === 'block') old = fimg[i];
      if (!old || !old.naturalWidth) return;
      var r = old.getBoundingClientRect(), s = sheet.getBoundingClientRect(), g = D.createElement('img');
      g.className = 'scghost'; g.alt = ''; g.src = old.src;
      g.style.left = (r.left - s.left).toFixed(1) + 'px'; g.style.top = (r.top - s.top).toFixed(1) + 'px'; g.style.width = r.width.toFixed(1) + 'px'; g.style.height = r.height.toFixed(1) + 'px';
      sheet.insertBefore(g, stage); setTimeout(function () { if (g.parentNode) g.parentNode.removeChild(g); }, 330);
    }
    var lastScene = null;
    function show(sc) {
      var i, bx = null, zoomed = false, sig; lastScene = sc;
      if (sc.f) { bx = sc.box || sc.f.b; zoomed = bx !== sc.f.b && (bx[2] < sc.f.b[2] - 0.004 || bx[3] < sc.f.b[3] - 0.004); }
      sig = sc.key + (bx ? ':' + bx[0].toFixed(3) + ':' + bx[1].toFixed(3) + ':' + bx[2].toFixed(3) + ':' + bx[3].toFixed(3) + ':' + (sc.dy || 0) : '');   // the whole box: a move straight up or down glides too
      if (sig !== curSig) {   // the same picture, another part of it: the camera glides. Another picture: it fades in.
        if (sc.f && prevFi === sc.f.i && curKey !== 'lens') glideUntil = performance.now() + 800;
        else {
          glideUntil = 0; stage.classList.remove('scin');
          if (curKey !== 'lens') { ghostFig(); void stage.offsetWidth; stage.classList.add('scin'); }   // after an example the picture is simply there: the example fades away over it (drawLens)
        }
        curSig = sig; curKey = sc.key; prevFi = sc.f ? sc.f.i : -1;
      }
      if (sc.f) {
        for (i = 0; i < fimg.length; i++) fimg[i].style.display = i === sc.f.i ? 'block' : 'none'; html.classList.remove('scr-raw');
        if (sc.hand) camera(bx, 0, 0, 3.2, sc.dy); else if (zoomed) camera(bx, 0.01, 0.05, 3.2, sc.dy); else camera(bx, 0.03, 0.05, 2.4, sc.dy);
        html.classList.toggle('scr-zl', !sc.hand && bx[0] > sc.f.b[0] + 0.004); html.classList.toggle('scr-zr', !sc.hand && bx[0] + bx[2] < sc.f.b[0] + sc.f.b[2] - 0.004);   // the soft edge says 'the keyboard goes on'; a part set by hand is a thing of its own
      } else {
        for (i = 0; i < fimg.length; i++) fimg[i].style.display = 'none'; html.classList.add('scr-raw'); html.classList.remove('scr-zl'); html.classList.remove('scr-zr');
        var c = sc.ln && sc.ln.cue, rg = c && (REG[c.p] || {})[c.r];
        camera(rg ? [rg.b[0], rg.b[1], rg.b[2], Math.min(rg.b[3], 0.3)] : [0.05, 0.06, 0.9, 0.3], 0.01, 0, 2.4, 0);
      }
    }

    /* A wide picture with small names (88 keys across a phone): once a line lights its first key the camera goes to
       the part the line lights, the names under it included, and stays for the whole line. Its edges land on the
       picture's snap points (set by hand: midway between two names), so no name is cut; when the part is narrow the
       tops of the keys are left out so that the names are big. A picture that is big enough is shown whole. */
    function marksOn(f, ln) { return (ln && ln.mk || []).filter(function (m) { if (m.pop || m.k === 'hi' || m.p !== f.p) return false; var u = boxOf([m]), cy = u[1] + u[3] / 2; return cy >= f.b[1] - 0.03 && cy <= f.b[1] + f.b[3] + 0.03; }); }
    function firstT(ms) { return Math.min.apply(null, ms.map(function (m) { return m.t; })); }
    function zoomBox(f, ln, t) {
      var ms = marksOn(f, ln);
      if (!ms.length) return null;
      if (1 / (f.b[2] + 0.06) >= 1.3) return f.b;
      if (t !== undefined && t < firstT(ms) - 0.7) return null;   // nothing lit yet: the camera stays where it is, and arrives as the first key lights
      var u = boxOf(ms); return viewOf(f, u[0], u[0] + u[2]);
    }
    function viewOf(f, x0, x1) {   // the close view that holds the keys from x0 to x1
      var L = f.b[0], R = f.b[0] + f.b[2], MINW = 0.3, c = (x0 + x1) / 2;
      if (f.snap && f.snap.length) {
        var sn = [L].concat(f.snap, [R]).sort(function (a, b) { return a - b; }), i0 = 0, i1 = sn.length - 1, i;
        for (i = 0; i < sn.length; i++) if (sn[i] <= x0 - 0.004) i0 = i;
        for (i = sn.length - 1; i >= 0; i--) if (sn[i] >= x1 + 0.004) i1 = i;
        while (sn[i1] - sn[i0] < MINW && (i0 > 0 || i1 < sn.length - 1)) { if (i0 > 0 && (i1 >= sn.length - 1 || c - sn[i0 - 1] <= sn[i1 + 1] - c + 1e-6)) i0--; else i1++; }   // a tie goes left, always
        x0 = sn[i0]; x1 = sn[i1];
      } else {
        x0 = Math.max(L, x0 - 0.05); x1 = Math.min(R, x1 + 0.05);
        if (x1 - x0 < MINW) { x0 = c - MINW / 2; x1 = c + MINW / 2; if (x0 < L) { x1 += L - x0; x0 = L; } if (x1 > R) { x0 -= x1 - R; x1 = R; } x0 = Math.max(L, x0); }
      }
      if (x1 - x0 > f.b[2] * 0.85) return f.b;
      var Sw = Math.min(1 / (x1 - x0 + 0.02), 3.2), hb = Math.min(f.b[3], 0.45 / (Sw * 1.416));
      return [+x0.toFixed(4), +(f.b[1] + f.b[3] - hb).toFixed(4), +(x1 - x0).toFixed(4), +hb.toFixed(4)];   // ends on snap points, so the same keys always give the same view
    }
    var handBox = false;
    function boxFor(f, k, li, t) {
      var ln = k.l[li], nx = k.l[li + 1], b, ms, lit, u, hc = null, v = camset[playing + ':' + li], i;
      if (v) for (i = 0; i < v.length; i++) if (t >= v[i][0]) hc = v[i][1];
      handBox = false;
      if (hc === 'whole') return f.b;
      if (hc && typeof hc !== 'string' && hc.length === 4) { handBox = true; return hc; }   // a part of the picture, set by hand
      if (hc === 'next' && nx && (b = zoomBox(f, nx))) return b;
      if (hc === 'stay') return (lastScene && lastScene.f === f && lastScene.box && curKey === 'f' + f.i) ? lastScene.box : f.b;
      if (nx && !nx.lens && (ms = marksOn(f, nx)).length && firstT(ms) - nx.t0 < 0.7 && t >= firstT(ms) - 0.7) {
        b = zoomBox(f, nx);   // the next line lights a key as it begins: the camera is there in time, when the keys lit now stay in view
        lit = marksOn(f, ln).filter(function (m) { return t >= m.t && t < m.e; }); u = lit.length ? boxOf(lit) : null;
        if (b && (!u || (u[0] >= b[0] - 0.002 && u[0] + u[2] <= b[0] + b[2] + 0.002))) return b;
      }
      b = zoomBox(f, ln, t);
      if (b) return b;
      if (lastScene && lastScene.f === f && lastScene.box && curKey === 'f' + f.i) return lastScene.box;   // no keys of its own yet: the camera stays
      return f.b;
    }

    /* the names of keys: on a line that lights named keys only, one at a time, the newest carries its whole name */
    var nameEl = D.createElement('div'); nameEl.id = 'scrname'; nameEl.className = 'mkbadge now'; nameEl.setAttribute('aria-hidden', 'true');
    var cv = null, nameW = {};
    function textW(s, px) { var k = s + '|' + px; if (nameW[k]) return nameW[k]; try { cv = cv || D.createElement('canvas').getContext('2d'); cv.font = "800 " + px + "px 'Atkinson Hyperlegible',Arial,sans-serif"; nameW[k] = cv.measureText(s).width; } catch (e) { nameW[k] = s.length * px * 0.6; } return nameW[k]; }
    function nameOf(f, m) { if (!f.names || m.r.length !== 1) return null; var cx = m.r[0][0] + m.r[0][2] / 2, i; for (i = 0; i < f.names.length; i++) if (Math.abs(f.names[i][0] - cx) < 0.004) return f.names[i][1]; return null; }
    function noName() { html.classList.remove('scr-named'); }
    function nameNow(f, ln, t) {
      if (!f || !f.names || !ln) return noName();
      var ks = (ln.mk || []).filter(function (m) { return !m.pop && m.k === 'key' && m.p === f.p; }), on = null, i;
      if (!ks.length) return noName();
      for (i = 0; i < ks.length; i++) { if (!nameOf(f, ks[i])) return noName(); if (t >= ks[i].t && t < ks[i].e && (!on || ks[i].t >= on.t)) on = ks[i]; }
      if (!on) return noName();
      var o2 = D.getElementById('ov2'); if (!o2) return noName(); if (nameEl.parentNode !== o2) o2.appendChild(nameEl);
      var r = on.r[0], tx = nameOf(f, on), px = Math.max(13, Math.min(18, 0.024 * innerWidth));
      var half = (textW(tx, px) + 1.24 * px) / 2 + 3, xs = camX + camS * (r[0] + r[2] / 2) * SW, dx = xs - half < 4 ? 4 - (xs - half) : (xs + half > SW - 4 ? SW - 4 - (xs + half) : 0);
      if (nameEl.textContent !== tx) nameEl.textContent = tx;
      nameEl.style.left = ((r[0] + r[2] / 2) * 100).toFixed(3) + '%'; nameEl.style.top = ((r[1] + r[3]) * 100).toFixed(3) + '%'; nameEl.style.setProperty('--dx', (dx / camS).toFixed(2) + 'px');
      html.classList.add('scr-named');
    }

    /* before Play, and after the end: the first picture, the Butler's one line, a big Play button */
    var lastLine = null, lastTarget = -1, lastClipShown = -1, leadClip = -1;
    function idle() {
      if (playing >= 0) return;
      sub.innerHTML = cfg.hook ? '<b>Butler</b>' + esc(cfg.hook) : ''; sub.scrollTop = 0; lastLine = null; lastTarget = -1; lastClipShown = -1; noName();
      var k = CH[ci].clips[0], f = figFor(k, 0, k.l[0] ? k.l[0].t0 : 0, 0, true);   // the first line's own picture (also when it is set by hand)
      if (!f) { html.style.setProperty('--goy', '50%'); show({ key: 'raw', ln: k.l[0] }); return; }
      var bx = zoomBox(f, k.l[0], k.l[0] ? k.l[0].t0 : 0) || f.b, short = false, low; try { short = parent.innerHeight <= 480 && parent.innerWidth > parent.innerHeight; } catch (e) {}
      low = scaleOf(bx, 0.03, 0.05, 2.4) * bx[3] * 1.416 / 0.5 <= 0.5;   // the picture fills half the screen's height or less: it goes up, the Play button under it (smaller and a little higher on a phone on its side)
      html.classList.toggle('scr-short', short); html.style.setProperty('--goy', low ? (short ? '70%' : '76%') : '50%');
      show({ key: 'f' + f.i, f: f, box: bx, dy: low ? -0.18 : 0 });
    }

    /* an example fills the screen. One picture element for the whole chapter: the answer takes the question's place
       without a blink, and the picture before it stays up until the example has arrived. */
    var lens0 = drawLens, keep = [], pre = false, popBox = null;
    var going = 0;
    function toPage(clipNo, li) { return !!pic[clipNo + ':' + li]; }   // a line of an example that is said over one of the chapter's own pictures instead (named by hand in pic)
    drawLens = function (L, t) {
      if (L && playing >= 0) { var Ls = CH[ci].clips[playing].l, q; for (q = 0; q < Ls.length; q++) if (Ls[q].lens === L && t >= Ls[q].t0 && t < Ls[q].t1) { if (toPage(playing, q)) L = null; break; } }
      var box0 = lensEl.querySelector('.popl');
      if (!L || L.k !== 'pop') {
        if (!L && box0 && !calm) {   // the example fades away over the picture that follows it
          if (!going) { box0.classList.add('wait'); going = setTimeout(function () { going = 0; lens0(null, t); }, 270); }
          return;
        }
        if (going) { clearTimeout(going); going = 0; }
        return lens0(L, t);
      }
      if (going) { clearTimeout(going); going = 0; if (box0 && box0.querySelector('img') && box0.querySelector('img').dataset.ok === lensEl.dataset.k) box0.classList.remove('wait'); }
      if (lensEl.dataset.k === L.src) return;
      var box = lensEl.querySelector('.popl'), wrap = box && box.querySelector('.popw'), im = wrap && wrap.querySelector('img');
      if (!im) {
        lensEl.innerHTML = '<div class="lens popl wait"><div class="popw"><img alt="Worked example"><div class="mkpop"></div></div></div>'; box = lensEl.firstChild; wrap = box.firstChild; im = wrap.firstChild;
        im.onload = function () { im.dataset.ok = lensEl.dataset.k; placePop(); if (!going) box.classList.remove('wait'); };
        im.onerror = function () { if (!im.dataset.r) { im.dataset.r = 1; var s = im.src; setTimeout(function () { im.src = s + (s.indexOf('?') >= 0 ? '&' : '?') + 'r=' + Date.now(); }, 700); } };
      }
      if (im.dataset.ok && wrap.style.transform && exOf(im.dataset.ok) !== exOf(L.src)) {   // another example (not this one's answer): the one that leaves stays up, fading, and the new one is not drawn before its own picture has come and been placed
        var g = wrap.cloneNode(true), gl = g.querySelector('.mkpop'), gh = g.querySelector('.hintl'); if (gl) gl.className = 'mkgone'; if (gh) gh.className = 'hintgone';
        g.classList.remove('scnew'); g.classList.add(calm ? 'scold' : 'scgone'); box.appendChild(g); if (!calm) setTimeout(function () { if (g.parentNode) g.parentNode.removeChild(g); }, 330);
        wrap.style.visibility = 'hidden';
      }
      lensEl.dataset.k = L.src; lensEl.dataset.t = ''; im.src = L.src;
    };
    function sameCut(a, b) { return a === b || (!!a && !!b && JSON.stringify(a) === JSON.stringify(b)); }   // the same part, though named twice (by line and by file)
    function exOf(src) { return String(src || '').replace(/^.*\//, '').replace(/\.\w+(\?.*)?$/, '').replace(/-q$/, ''); }   // an example by its file: the question (-q) and its answer are one example
    /* The example and its lit keys sit in one wrapper, shown whole. On a phone the wrapper is moved and enlarged so that
       the part named for this line (popcam) fills the screen: the keys with their names; the caption carries the words. */
    function popCut(clipNo, li, L, t) {   // 'part:line' -> a part of the picture, or [[from this second, part], ...]; else by the picture's file name
      var set = SW < 520 ? popcam : popwide, v = set[clipNo + ':' + li], i, r = null;   // popwide: the same for a wider screen, only where a chapter names it (a question picture that prints its own answer)
      if (v && typeof v[0] !== 'number') { for (i = 0; i < v.length; i++) if (t >= v[i][0]) r = v[i][1]; return r; }
      return v || set[String(L.src || '').replace(/^.*\//, '').replace(/\.\w+(\?.*)?$/, '')] || null;
    }
    function placePop(fade) {
      var box = lensEl.querySelector('.popl'), wrap = box && box.querySelector('.popw'), im = wrap && wrap.querySelector('img'); if (!im || !im.naturalWidth || im.dataset.ok !== lensEl.dataset.k) return;   // not before its own picture has come
      measure(); if (!SW) return;
      if (fade === 'fade' && !calm && wrap.style.transform) {   // another part of the same example: it comes over the part that leaves (no slide across what lies between)
        var g = wrap.cloneNode(true), gl = g.querySelector('.mkpop'), gh = g.querySelector('.hintl'); if (gl) gl.className = 'mkgone'; if (gh) gh.className = 'hintgone';
        g.classList.remove('scnew'); g.classList.add('scgone'); box.appendChild(g); setTimeout(function () { if (g.parentNode) g.parentNode.removeChild(g); }, 330);
        wrap.classList.remove('scnew'); void wrap.offsetWidth; wrap.classList.add('scnew');
      }
      var nw = im.naturalWidth, nh = im.naturalHeight, s0 = Math.min(SW / nw, SH / nh), w0 = nw * s0, h0 = nh * s0;
      var c = popBox || [0, 0, 1, 1], k = Math.min(SW / (c[2] * w0), SH / (c[3] * h0));
      box.style.width = ''; box.style.left = ''; box.style.top = ''; box.style.bottom = ''; box.style.maxWidth = '';
      wrap.style.width = w0.toFixed(1) + 'px'; wrap.style.height = h0.toFixed(1) + 'px';
      wrap.style.transform = 'translate(' + (SW / 2 - (c[0] + c[2] / 2) * w0 * k).toFixed(1) + 'px,' + (SH / 2 - (c[1] + c[3] / 2) * h0 * k).toFixed(1) + 'px) scale(' + k.toFixed(4) + ')';
      wrap.style.clipPath = c[4] ? 'polygon(' + c[4].map(function (q) { return (q[0] * 100).toFixed(2) + '% ' + (q[1] * 100).toFixed(2) + '%'; }).join(',') + ')'   // nothing of the rest of the example shows round the part (a fifth entry: the outline, when the part is not a plain box)
        : 'inset(' + (c[1] * 100).toFixed(2) + '% ' + ((1 - c[0] - c[2]) * 100).toFixed(2) + '% ' + ((1 - c[1] - c[3]) * 100).toFixed(2) + '% ' + (c[0] * 100).toFixed(2) + '%)';
      wrap.style.setProperty('--s', k.toFixed(3));
      if (wrap.style.visibility) {   // the new example, placed: now it may be seen
        wrap.style.visibility = ''; var o = box.querySelectorAll('.scold'), j; for (j = 0; j < o.length; j++) o[j].parentNode.removeChild(o[j]);
        if (!calm) { wrap.classList.remove('scnew'); void wrap.offsetWidth; wrap.classList.add('scnew'); }
      }
    }
    sizePop = function () { placePop(); };
    function preload() {   // every example of the chapter, once, when Play is first pressed
      if (pre) return; pre = true; var seen = {};
      CH[ci].clips.forEach(function (k) { k.l.forEach(function (x) { if (x.lens && x.lens.k === 'pop' && !seen[x.lens.src]) { seen[x.lens.src] = 1; var im = new Image(); im.src = x.lens.src; keep.push(im); } }); });
    }

    /* one line back, one line on: across the parts */
    function lineIdx() { var L = CH[ci].clips[playing].l, t = audio.currentTime, i; for (i = 0; i < L.length; i++) if (t < L[i].t1) return i; return L.length - 1; }
    function seek(t) { audio.currentTime = Math.max(0, Math.min(t, (audio.duration || 1e9) - 0.05)); if (audio.paused) audio.play().catch(function () {}); }
    function atEnd() { var c = CH[ci]; return playing === c.clips.length - 1 && lineIdx() === c.clips[playing].l.length - 1; }
    function stepOn() { if (playing < 0) return; var c = CH[ci], L = c.clips[playing].l, i = lineIdx(); if (i + 1 < L.length) seek(L[i + 1].t0); else if (playing + 1 < c.clips.length) play(playing + 1); }
    function stepBack() { if (playing < 0) return; var L = CH[ci].clips[playing].l, i = lineIdx(), cur = L[i]; if (audio.currentTime - cur.t0 > 1.2) seek(cur.t0); else if (i > 0) seek(L[i - 1].t0); else if (playing > 0) { var P = CH[ci].clips[playing - 1].l; playAt(playing - 1, P.length ? P[P.length - 1].t0 : 0); } else seek(0); }
    function playAt(i, t) {   // a part from one of its lines (the recording has to be there first)
      play(i); if (t < 0.3) return;
      var h = function () { audio.removeEventListener('loadedmetadata', h); try { audio.currentTime = t; } catch (e) {} };
      audio.addEventListener('loadedmetadata', h); if (audio.readyState >= 1 && audio.duration > t) h();
    }

    function labelsIn(f) {   // the words printed inside the picture on the screen light as they are said
      var hs = D.getElementById('ov2'), els, i, e, st, cx, cy, on;
      if (!hs) return; els = hs.getElementsByClassName('mkhi');
      for (i = 0; i < els.length; i++) {
        e = els[i]; if (e._in === undefined) { st = e.style; cx = (parseFloat(st.left) + parseFloat(st.width) / 2) / 100; cy = (parseFloat(st.top) + parseFloat(st.height) / 2) / 100; e._in = [cx, cy]; }
        on = CH[ci].pages[pi] === f.p && e._in[0] >= f.b[0] && e._in[0] <= f.b[0] + f.b[2] && e._in[1] >= f.b[1] && e._in[1] <= f.b[1] + f.b[3];
        if (e._on !== on) { e._on = on; e.classList.toggle('infig', on); }
      }
    }
    function after() {   // runs after each of the reader's own frames
      if (playing < 0) return;
      var k = CH[ci].clips[playing], t = audio.currentTime, L = k.l, li = -1, i, cur = true;
      for (i = 0; i < L.length; i++) if (t >= L[i].t0 && t < L[i].t1) { li = i; break; }
      if (li < 0) { cur = false; for (i = 0; i < L.length; i++) if (t < L[i].t0) { li = i; break; } if (li < 0) li = L.length - 1; }
      var ln = L[li], d = audio.duration || k.s || 1;
      if (segs[playing]) segs[playing].firstChild.style.width = Math.min(100, t / d * 100).toFixed(1) + '%';
      if (!cur && li === 0 && curSig && lastClipShown !== playing) {   // the lead-in of a part: the picture stays until its first line; the keys of the part before go dark
        if (leadClip !== playing) { leadClip = playing; noName(); try { clearMarks(); } catch (e) {} }
        if (ln.lens && follow) { var p0 = popCut(playing, 0, ln.lens, ln.t0); if (!sameCut(p0, popBox)) { popBox = p0; if (lensEl.dataset.k === ln.lens.src) placePop(); } }   // the part of the coming example: placed when its own picture is up, never on the one before
      }
      else if (ln.lens && follow && !toPage(playing, li)) {
        noName();
        if (cur) { curKey = 'lens'; curSig = 'lens'; prevFi = -1; lastClipShown = playing; var pc = popCut(playing, li, ln.lens, t); if (!sameCut(pc, popBox)) { popBox = pc; placePop('fade'); } }
      }
      else {
        lastClipShown = playing; var f = figFor(k, li, t, playing, false);
        var bx2 = f ? boxFor(f, k, li, t) : null; show(f ? { key: 'f' + f.i, f: f, box: bx2, hand: handBox } : { key: 'raw', ln: ln });
        if (cur) nameNow(f, ln, t); else noName();
        if (labelsOn && f) labelsIn(f);
      }
      var hl = lensEl.querySelector('.popl > .hintl'), hw = hl && lensEl.querySelector('.popl > .popw:not(.scgone):not(.scold)');
      if (hl && hw) hw.appendChild(hl);   // the reader's cover over an answer that still waits: inside the wrapper, so it moves, grows and is cut with the picture it covers
      if (touch) { var ph = sub.querySelector('.phint'); if (ph && ph.textContent !== 'Need more time? Press \u275A\u275A.') ph.textContent = 'Need more time? Press \u275A\u275A.'; }
      var end = atEnd(); if (bNext.disabled !== end) bNext.disabled = end;
      if (!cur && lastLine === null) return;   // the lead-in: the opening line stays
      // a long caption: keep the words being said inside the box
      var over = sub.scrollHeight - sub.clientHeight, target = ln === lastLine && lastTarget > 0 ? lastTarget : 0;
      if (over > 3) {
        var mk = sub.querySelector('mark');
        if (mk) { var top = mk.offsetTop, bot = top + mk.offsetHeight; if (bot > target + sub.clientHeight - 2 || top < target) target = Math.max(0, Math.min(over, top - LH)); }
        else if (cur) target = Math.min(over, Math.round(Math.max(0, Math.min(1, (t - ln.t0) / Math.max(0.5, ln.t1 - ln.t0))) * over / LH) * LH);
      } else target = 0;
      lastLine = ln;
      if (target !== lastTarget) { lastTarget = target; sub.scrollTop = target; }
    }

    function mins(c) { var s = 0; c.clips.forEach(function (k) { s += k.s || 0; }); return Math.max(1, Math.round(s / 60)); }
    var wasOn = false, lastPart = -2, solo = null;
    function sync() {
      var c = CH[ci], on = playing >= 0, run = on && !audio.paused, n = c.clips.length, m = mins(c), i;
      if (on && !wasOn) { preload(); if (lastScene && lastScene.f && lastScene.dy) show({ key: lastScene.key, f: lastScene.f, box: lastScene.box, dy: 0 }); }
      wasOn = on;
      html.classList.toggle('scr-idle', !on);
      bPlay.innerHTML = run ? IC.pause : IC.play; bPlay.setAttribute('aria-label', run ? 'Pause' : 'Play');
      bPrev.disabled = !on; bNext.disabled = !on || atEnd();
      bRate.textContent = rate + '×';
      bParts.querySelector('small').textContent = on ? 'Part ' + (playing + 1) + ' of ' + n : m + (m === 1 ? ' minute' : ' minutes');
      bParts.querySelector('b').textContent = on ? c.clips[playing].t : n + (n === 1 ? ' part' : ' parts');
      for (i = 0; i < segs.length; i++) { segs[i].className = (on && i < playing) || (!on && chDone) ? 'done' : ''; if (!on || i > playing) segs[i].firstChild.style.width = ''; }
      [].forEach.call(side.querySelectorAll('.clip'), function (b) {   // a part chosen from the list plays on to the end, and the screen comes back into view
        b.onclick = function () { solo = null; chain = true; html.classList.remove('scr-parts'); bParts.setAttribute('aria-expanded', 'false'); play(+b.getAttribute('data-i')); tell({ pb: 'scr-top' }); };
      });
      if (playing !== lastPart) { lastPart = playing; if (on) tell({ pb: 'scr-at', i: playing, n: n }); else if (solo !== null) { tell({ pb: 'scr-part-end', i: solo }); solo = null; } }
      if (!on) idle();
      size();
    }
    var lastH = 0;
    function size() { var h = Math.ceil(reader.getBoundingClientRect().height + (html.classList.contains('scr-parts') ? side.getBoundingClientRect().height : 0)); if (h && h !== lastH) { lastH = h; tell({ pb: 'scr-h', h: h }); } }

    /* hook into the reader (its functions are looked up by name each time they are called) */
    var tick0 = tick, side0 = drawSide, clear0 = clearFollow, page0 = showPage;
    tick = function () { tick0(); try { after(); } catch (e) {} };
    drawSide = function () { side0(); try { sync(); } catch (e) {} };
    clearFollow = function () { clear0(); try { leadClip = -1; idle(); } catch (e) {} };
    showPage = function () { page0(); sheet.removeAttribute('href'); sheet.removeAttribute('target'); sheet.removeAttribute('title'); };
    sheet.removeAttribute('href'); sheet.removeAttribute('target'); sheet.removeAttribute('title');
    sheet.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); solo = null; togglePlay(); }, true);
    D.addEventListener('keydown', function (e) {   // before the reader's own keys: its arrows turn pages and chapters, its Space takes a focused button's press
      var b = e.target && e.target.closest ? e.target.closest('button') : null;
      if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.stopPropagation(); if (playing >= 0) { e.preventDefault(); if (e.key === 'ArrowLeft') stepBack(); else stepOn(); } return; }
      if ((e.key === ' ' || e.key === 'Spacebar') && b) e.stopPropagation();
    }, true);
    bPlay.onclick = function () { solo = null; togglePlay(); };
    bPrev.onclick = stepBack; bNext.onclick = stepOn;
    bRate.onclick = function () { var R = [1, 1.2, 1.5, 0.8]; rate = R[(R.indexOf(rate) + 1) % R.length]; audio.playbackRate = rate; drawSide(); };
    bParts.onclick = function () { var o = html.classList.toggle('scr-parts'); bParts.setAttribute('aria-expanded', o ? 'true' : 'false'); size(); };
    bPage.onclick = function () { if (playing >= 0 && !audio.paused) audio.pause(); tell({ pb: 'scr-page', pages: CH[ci].pages.slice(), at: CH[ci].pages[pi] }); };
    window.pbScr = {
      part: function (i) { if (CH[ci].clips[i]) { solo = i; chain = false; play(i); } },   // one part only (asked for from the drill's result)
      pause: function () { if (playing >= 0 && !audio.paused) audio.pause(); },
      toggle: function () { solo = null; togglePlay(); },
      focus: function (id) { var b = D.getElementById(id); if (b) b.focus(); },
      pop: function () { return popBox; },
      name: function () { return html.classList.contains('scr-named') ? nameEl.textContent : ''; },
      state: function () { return { playing: playing, paused: audio.paused, key: curKey, t: audio.currentTime, cam: cam }; }
    };
    try { new ResizeObserver(function () { measure(); if (playing < 0) idle(); else { try { after(); } catch (e) {} } placePop(); size(); }).observe(sheet); new ResizeObserver(size).observe(reader); new ResizeObserver(size).observe(side); } catch (e) {}
    if (!figs.length) CH[ci].pages.forEach(function (n) { var im = new Image(); im.src = 'pages/p' + String(n).padStart(3, '0') + '.webp?v=1130'; keep.push(im); });   // only when the page itself is the picture
    measure(); drawSide();
    tell({ pb: 'scr-ready', ok: true }); lastH = 0; size();
  }

  /* ------------------------------------------------------------------ on the chapter page */
  function pageSide() {
    var cfg = window.PB_LESSON || {}, f = document.getElementById('rl'); if (!f) return;
    window.pbLessonScreen = 1;
    var base = SELF.replace(/[^\/]*$/, ''), CHK = cfg.key || '';
    var calm = false; try { calm = matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
    function ev(n, p) { try { if (window.pbEv) window.pbEv(n, p || { chapter: CHK }); } catch (e) {} }
    function bring(el, block) { if (el) el.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: block || 'start' }); }
    function scr() { try { return f.contentWindow.pbScr || null; } catch (e) { return null; } }

    /* 1. the screen */
    var injected = false, mode = 'wait', root = document.documentElement;
    function seen() { root.classList.remove('scr-wait'); }
    function inject() {
      if (injected) return; var w, d;
      try { w = f.contentWindow; d = w.document; } catch (e) { return; }
      if (!d || d.readyState === 'loading' || !d.getElementById('stage') || !d.getElementById('side') || !d.getElementById('side').firstChild) return;
      injected = true; w.PB_SCR = { hook: cfg.hook || '', base: base, figs: cfg.figs || [], pic: cfg.pic || {}, popcam: cfg.popcam || {}, popwide: cfg.popwide || {}, cam: cfg.cam || {}, lights: cfg.lights || {}, labels: !!cfg.labels };
      var s = d.createElement('script'); s.src = SELF; d.body.appendChild(s);
    }
    f.addEventListener('load', inject); inject();
    var iv = setInterval(function () { inject(); if (injected) clearInterval(iv); }, 120);
    setTimeout(function () { if (mode === 'wait') { mode = 'classic'; seen(); } }, 5000);   // never leave the screen hidden
    var back = false;
    addEventListener('message', function (e) {
      var d = e.data || {}; if (e.source !== f.contentWindow) return;
      if (d.pb === 'scr-ready') { mode = d.ok ? 'scr' : 'classic'; seen(); }
      if (d.pb === 'scr-h' && mode === 'scr') { if (Math.abs(d.h - f.offsetHeight) > 1) f.style.height = d.h + 'px'; }
      if (d.pb === 'read-h' && mode === 'classic') { f.style.height = Math.max(500, d.h + 2) + 'px'; }
      if (d.pb === 'read-play') {
        ev('chapter_play');
        if (innerHeight <= 480 && innerWidth > innerHeight) { var rp = f.getBoundingClientRect(); if (Math.abs(rp.top - 4) > 6) scrollTo({ top: Math.max(0, rp.top + scrollY - 4), behavior: calm ? 'auto' : 'smooth' }); }   // a phone on its side: the picture and the words fit when the screen starts at the top
      }
      if (d.pb === 'scr-at' && d.i === d.n - 1) loadDrill();   // the last part has begun: fetch the questions now
      if (d.pb === 'scr-top') { var r = f.getBoundingClientRect(); if (r.top < 0 || r.top > innerHeight * 0.4) scrollTo({ top: Math.max(0, r.top + scrollY - 12), behavior: calm ? 'auto' : 'smooth' }); }
      if (d.pb === 'scr-part-end' && back) { back = false; if (res && !res.hidden) bring(res, 'center'); }
      if (d.pb === 'read-done') {
        ev('chapter_done');
        try { var K = 'pb_learn_done_v1', m = JSON.parse(localStorage.getItem(K) || '{}'); m[CHK] = m[CHK] || Date.now(); localStorage.setItem(K, JSON.stringify(m)); } catch (x) {}
        loadDrill(); bring(document.getElementById('drill'));
      }
      if (d.pb === 'scr-page') openPage(d.pages || [], d.at);
    });
    var land = innerWidth > innerHeight;
    addEventListener('resize', function () {   // the phone is turned while the talk runs: the screen comes back to the top
      var l = innerWidth > innerHeight; if (l === land) return; land = l;
      var s = scr(), st = null; try { st = s && s.state(); } catch (e) {} if (!st || st.playing < 0 || st.paused) return;
      setTimeout(function () { var r = f.getBoundingClientRect(); scrollTo({ top: Math.max(0, r.top + scrollY - (innerHeight <= 480 ? 4 : 12)), behavior: 'auto' }); }, 320);
    });
    addEventListener('keydown', function (e) {   // Space on the page plays and pauses while the screen is in view
      if (e.key !== ' ' || e.repeat || e.target !== document.body || mode !== 'scr') return;
      var o = document.getElementById('pgov'); if (o && o.classList.contains('on')) return;
      var r = f.getBoundingClientRect(), s = scr(); if (!s || r.bottom < 80 || r.top > innerHeight - 80) return;
      e.preventDefault(); s.toggle();
    });

    /* 2. the whole book page, one tap away (the talk waits) */
    function openPage(pages, at) {
      var o = document.getElementById('pgov');
      if (!o) {
        o = document.createElement('div'); o.id = 'pgov'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true'); o.setAttribute('aria-label', 'The book page');
        o.innerHTML = '<div class="bar"><b>The book page</b><button type="button" class="x">Close</button></div><div class="pp" tabindex="-1"></div>';
        document.body.appendChild(o);
        o.querySelector('.x').onclick = closePage;
        o.addEventListener('keydown', function (e) { if (e.key === 'Escape') closePage(); if (e.key === 'Tab') { e.preventDefault(); o.querySelector('.x').focus(); } });
      }
      o.querySelector('.pp').innerHTML = pages.map(function (n) { return '<img alt="Handbook page ' + n + '" data-n="' + n + '" width="1000" height="1416" src="../books/read/pages/p' + String(n).padStart(3, '0') + '.webp?v=1130">'; }).join('');
      o.classList.add('on'); document.body.style.overflow = 'hidden';
      var im = o.querySelector('img[data-n="' + at + '"]'); if (im) im.scrollIntoView({ block: 'start' });
      o.querySelector('.x').focus(); ev('page_open');
    }
    function closePage() { var o = document.getElementById('pgov'); if (o) o.classList.remove('on'); document.body.style.overflow = ''; var s = scr(); try { f.focus(); if (s) s.focus('sbPage'); } catch (e) {} }

    /* 3. the drill: fetched before the learner reaches it; its result on the page */
    var dr = document.getElementById('dr'), res = document.getElementById('drres'), wait = document.getElementById('drwait'), loaded = false, shown = false, top = 0,
        picks = document.getElementById('drpick'), at = 0, moving = false;   // several drills for one chapter (her 29 Dec 2026): the first is the chapter's own, the others are more practice of the same idea
    function loadDrill() { if (loaded || !dr) return; loaded = true; dr.src = dr.getAttribute('data-src'); hook(); }
    function pick(i) {
      var b = picks && picks.querySelectorAll('button')[i], s = scr(); if (!b || (i === at && loaded)) return;
      at = i; [].slice.call(picks.querySelectorAll('button')).forEach(function (x, j) { x.setAttribute('aria-pressed', j === i ? 'true' : 'false'); });
      if (s) try { s.pause(); } catch (e) {}
      if (res) res.hidden = true; dr._sent = 0; top = 0; shown = false; dr.style.height = ''; dr.classList.add('off'); if (wait) wait.hidden = false;
      dr.setAttribute('data-src', b.getAttribute('data-src'));
      if (loaded) { moving = true; try { dr.contentWindow.location.replace(b.getAttribute('data-src')); } catch (e) { dr.src = b.getAttribute('data-src'); } } else loadDrill();
      ev('drill_pick', { chapter: CHK, drill: i + 1 });
    }
    if (picks) picks.addEventListener('click', function (e) { var b = e.target.closest ? e.target.closest('button') : null; if (b) pick([].slice.call(picks.querySelectorAll('button')).indexOf(b)); });
    if (dr && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { es.forEach(function (x) { if (x.isIntersecting) { loadDrill(); io.disconnect(); } }); }, { rootMargin: '0px' });   // on the screen: not before (2.4 MB), and the last part of the talk fetches it too
      io.observe((wait && wait.parentNode) || dr);
    } else if (dr) setTimeout(loadDrill, 3000);
    function result(n, of) {
      var pass = cfg.pass || 8, ok = n >= pass, h, bs = picks ? [].slice.call(picks.querySelectorAll('button')) : [], more = bs[at + 1];
      if (ok && bs[at]) bs[at].classList.add('ok');
      if (ok) {
        h = '<p class="rs">You know this one.</p>' +
          (cfg.next ? '<a class="go" href="' + esc(cfg.next.href) + '">Next: ' + esc(cfg.next.title) + ' ›</a>' : '') +
          (more ? '<button type="button" class="more" data-pick="' + (at + 1) + '">More practice: ' + esc(more.textContent.trim()) + '</button>' : '') +
          '<button type="button" class="lk" data-a="again">Go again</button>';
      } else {
        h = '<p class="rs">Get ' + pass + (at ? ' of ' + of : ' to move on') + '.</p>' +
          (!at && (cfg.again || []).length ? '<p class="rh">Hear ' + (cfg.again.length > 1 ? 'these parts' : 'this part') + ' again:</p><div class="rb">' + cfg.again.map(function (a) { return '<button type="button" data-part="' + (a.n - 1) + '"><span aria-hidden="true">▶</span> ' + esc(a.t) + '</button>'; }).join('') + '</div>' : '') +
          '<button type="button" class="go" data-a="again">Go again</button>';
      }
      res.className = 'res' + (ok ? ' ok' : ''); res.innerHTML = h; res.hidden = false;
      ev('drill_result', { chapter: CHK, score: n, pass: ok ? 1 : 0, drill: at + 1 });
    }
    if (res) res.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('button') : null, s = scr(); if (!b) return;
      if (b.getAttribute('data-pick') != null) { pick(+b.getAttribute('data-pick')); bring(document.getElementById('drill')); return; }
      if (b.getAttribute('data-part') != null) {
        back = true; try { s.part(+b.getAttribute('data-part')); } catch (x) {}
        bring(f, 'start'); ev('hear_again', { chapter: CHK, part: +b.getAttribute('data-part') + 1 });
      }
      if (b.getAttribute('data-a') === 'again') {
        back = false; if (s) s.pause();
        try { var doc = dr.contentDocument, bs = [].slice.call(doc.querySelectorAll('button')), g = bs.filter(function (x) { return /go again/i.test(x.textContent); })[0]; if (g) g.click(); } catch (x) {}
        res.hidden = true; top = 0; bring(document.getElementById('drill'));
      }
    });
    var tidy = function () {
      if (moving) return;   // the old drill is still in the box
      var doc; try { doc = dr.contentDocument; } catch (e) { return; } if (!doc || !doc.body) return;
      if (!doc.getElementById('pb-tap')) {   // taps of 44 px or more: seven letters in a row become two rows on a narrow screen
        var s = doc.createElement('style'); s.id = 'pb-tap';
        s.textContent = '.pb-main .card button{min-height:48px}' +
          '.pb-main .card div[style*="repeat(7"]{max-width:420px;margin:26px auto 0!important}' +   // the answer row stands apart from the keys: shorter, centred
          '@media (max-width:420px){.pb-main .card div[style*="repeat(7"]{grid-template-columns:repeat(4,1fr)!important}.pb-main .card{padding:18px 8px!important}}';   // and the keys get the card's full width
        (doc.head || doc.body).appendChild(s);
      }
      var cards = [].slice.call(doc.querySelectorAll('.pb-main .card'));
      var card = cards.find(function (c) { return /Question\s*\d+\s*\/\s*\d+/.test(c.textContent); }) || cards.find(function (c) { return /correct|Well done|Again|score/i.test(c.textContent); });
      if (!card) return; var main = card.closest('.pb-main'), tx = card.textContent, fin = /Finished/.test(tx);
      /* Her 23 Dec 22:28: the seven letter buttons sat right under the seven keys, in the keys' order, so the button under
         the lit key was the answer. note-names has its own order and row since 6a39acc; whole-staff (chapter 5) does not, so this stays: the letters go in the order
         A B C D E F G, whatever order the drill gives them in. */
      var cb = [].slice.call(card.querySelectorAll('button.choice-btn'));
      if (cb.length === 7 && cb.every(function (x) { return /^[A-G]$/.test(x.textContent.trim()); })) cb.forEach(function (x) { var o = String('ABCDEFG'.indexOf(x.textContent.trim()) + 1); if (x.style.order !== o) x.style.order = o; });
      if (fin) {
        if (!dr._sent) { dr._sent = 1; var m = tx.match(/(\d+)\s*\/\s*(\d+)/); ev('drill_done', { chapter: CHK, score: m ? +m[1] : -1, drill: at + 1 }); if (res && m) result(+m[1], +m[2]); }
        var own = [].slice.call(card.querySelectorAll('button')).filter(function (x) { return /go again/i.test(x.textContent); })[0]; if (own && res && !res.hidden) own.style.display = 'none';   // one Go again, under the parts to hear
      } else if (/Question\s*1\s*\//.test(tx)) { dr._sent = 0; if (res) res.hidden = true; }
      [].slice.call(main.querySelectorAll('[data-pbh]')).forEach(function (x) { if (x.contains(card)) { x.style.display = ''; x.removeAttribute('data-pbh'); } });
      var n = card; while (n && n !== main && n.parentElement) { [].slice.call(n.parentElement.children).forEach(function (x) { if (x !== n && !x.contains(card)) { x.style.display = 'none'; x.setAttribute('data-pbh', '1'); } }); n = n.parentElement; }
      var mm = main; while (mm && mm !== doc.body && mm.parentElement) { [].slice.call(mm.parentElement.children).forEach(function (x) { if (x !== mm && x.tagName !== 'SCRIPT' && x.tagName !== 'STYLE') x.style.display = 'none'; }); mm = mm.parentElement; }
      main.style.padding = '8px';
      var h = Math.round(card.getBoundingClientRect().bottom + (doc.defaultView.scrollY || 0) + 16);
      if (h > 120) {   // while the questions run the box only grows (the answer line comes and goes); at the end it fits the result
        if (!fin) { top = Math.max(top, h); h = top; }
        if (Math.abs(h - dr.offsetHeight) > 2) dr.style.height = h + 'px';
        if (!shown) { shown = true; dr.classList.remove('off'); if (wait) wait.hidden = true; }
      }
    };
    var mo = null, hooked = false;
    function hook() {
      if (hooked) return; hooked = true;
      var go = function () { try { var b = dr.contentDocument && dr.contentDocument.body; if (b && b !== mo) { mo = b; new MutationObserver(tidy).observe(b, { childList: true, subtree: true }); } } catch (e) {} tidy(); };
      dr.addEventListener('load', function () { moving = false; go(); }); setInterval(go, 700);
    }
    [].slice.call(document.querySelectorAll('.prt a')).forEach(function (a) { a.addEventListener('click', function () { ev('print_click', { chapter: CHK, book: /hb-/.test(a.href) ? 'handbook' : 'workbook' }); }); });
  }

  if (inReader) { try { frameSide(); } catch (e) { try { document.documentElement.classList.remove('scr'); parent.postMessage({ pb: 'scr-ready', ok: false }, '*'); } catch (x) {} } }
  else pageSide();
})();

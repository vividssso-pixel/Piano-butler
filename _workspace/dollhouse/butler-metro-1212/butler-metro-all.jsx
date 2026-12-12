// From 9c53172 (the 18:59 run): its CSS, sound helper and menu, reused by the dial below (MetroSiteView itself not used).
// her 12 Dec 18:58 (Director's note 18:59): the site's metronome (?tool=metronome&site=1) redesigned: modern, simple,
// refined; the tempo as the hero; settings as three small pills that open a menu (a popover on a computer, a sheet on a
// phone) instead of rows of buttons. Only the site view: the app's own metronome keeps its look (MetronomeDial below MT_SOLO).
const MT_CSS = `
.mt-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.mt{max-width:460px;margin:0 auto;text-align:center;color:#26296b}
.mt-hero{display:flex;align-items:center;justify-content:center;gap:18px;margin:6px 0 0}
.mt-step{width:52px;height:52px;border-radius:50%;border:1.5px solid rgba(38,41,107,.18);background:#fff;color:#26296b;font:500 28px/1 Inter,system-ui,sans-serif;cursor:pointer;display:flex;align-items:center;justify-content:center;touch-action:manipulation;user-select:none;-webkit-user-select:none;transition:border-color .15s,background .15s}
.mt-step:hover{border-color:#26296b}.mt-step:active{background:#f1f1f8}
.mt-num{min-width:150px}
.mt-bpm{font:800 76px/1 Inter,system-ui,sans-serif;letter-spacing:-0.04em;font-variant-numeric:tabular-nums}
.mt-unit{font:700 12px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#8a8cb3;margin-top:6px}
.mt-term{font:italic 700 19px/1.2 'Playfair Display',Georgia,serif;color:#4a4d86;min-height:24px;margin:10px 0 4px}
.mt-range{-webkit-appearance:none;appearance:none;width:100%;height:24px;background:transparent;margin:8px 0 4px;cursor:pointer}
.mt-range::-webkit-slider-runnable-track{height:3px;border-radius:2px;background:linear-gradient(to right,#26296b var(--p),rgba(38,41,107,.14) var(--p))}
.mt-range::-moz-range-track{height:3px;border-radius:2px;background:rgba(38,41,107,.14)}
.mt-range::-moz-range-progress{height:3px;border-radius:2px;background:#26296b}
.mt-range::-webkit-slider-thumb{-webkit-appearance:none;width:20px;height:20px;border-radius:50%;background:#fff;border:2px solid #26296b;margin-top:-8.5px;box-shadow:0 1px 4px rgba(38,41,107,.2)}
.mt-range::-moz-range-thumb{width:16px;height:16px;border-radius:50%;background:#fff;border:2px solid #26296b}
.mt-range:focus-visible{outline:2px solid #e4572e;outline-offset:4px;border-radius:8px}
.mt-pills{display:flex;justify-content:center;gap:8px;flex-wrap:wrap;margin:14px 0 4px}
.mt-pill{display:inline-flex;align-items:center;gap:6px;border:1.5px solid rgba(38,41,107,.16);background:#fff;border-radius:999px;padding:8px 14px;font:600 14px/1 Inter,system-ui,sans-serif;color:#6d6f9c;cursor:pointer;min-height:40px;transition:border-color .15s}
.mt-pill b{color:#26296b;font-weight:800}.mt-pill b.g{font-family:'Noto Music','Segoe UI Symbol',serif;font-size:18px;font-weight:400;line-height:14px}.mt-pill .mt-car{font-size:10px;color:#8a8cb3}
.mt-pill:hover,.mt-pill.on{border-color:#26296b}
.mt-dots{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 0;margin:22px 0 22px;min-height:44px}
.mt-dot{border-radius:50%;background:rgba(38,41,107,.12);transition:transform .06s,background .06s}
.mt-dl{font:700 11px/1 Inter,system-ui,sans-serif;color:#a5a7c8;margin-top:6px;white-space:nowrap}
.mt-go{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-width:200px;height:56px;border:0;border-radius:999px;background:#26296b;color:#fff;font:800 18px/1 Inter,system-ui,sans-serif;cursor:pointer;padding:0 28px}
.mt-go.on{background:#e4572e}
.mt-go:focus-visible,.mt-tap:focus-visible,.mt-pill:focus-visible,.mt-step:focus-visible,.mt-opt:focus-visible{outline:2px solid #e4572e;outline-offset:3px}
.mt-tap{margin-top:12px;border:0;background:transparent;color:#6d6f9c;font:700 14px/1 Inter,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px;cursor:pointer}
.mt-tap:hover{background:#f1f1f8;color:#26296b}
.mt-scrim{position:fixed;inset:0;z-index:999;background:rgba(20,22,60,.28)}
.mt-menu{z-index:1000;background:#fff;border:1px solid rgba(38,41,107,.14);border-radius:18px;box-shadow:0 14px 40px rgba(38,41,107,.18);padding:14px;color:#26296b;text-align:left;font-family:Inter,system-ui,sans-serif}
.mt-menu h3{font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#8a8cb3;margin:4px 4px 10px}
.mt-menu h3+.mt-grid{margin-bottom:12px}.mt-menu .mt-grid:last-child{margin-bottom:0}
.mt-grid{display:grid;gap:6px}
.mt-opt{display:flex;align-items:center;gap:10px;width:100%;border:1.5px solid transparent;background:#f6f6fa;border-radius:12px;padding:11px 12px;font:600 15px/1.1 Inter,system-ui,sans-serif;color:#26296b;cursor:pointer;text-align:left;min-height:44px}
.mt-opt:hover{border-color:rgba(38,41,107,.25)}
.mt-opt.on{background:#26296b;color:#fff}
.mt-opt .g{font-family:'Noto Music','Segoe UI Symbol',serif;font-size:20px;min-width:44px;text-align:center;line-height:1}
.mt-opt.ts{justify-content:center;font-weight:800;font-size:16px;padding:11px 0}
.mt-voice{margin-top:22px;padding-top:18px;border-top:1px solid rgba(38,41,107,.12);text-align:left}
.mt-voice h3{font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#8a8cb3;margin:0 0 10px}
@media (max-width:440px){.mt-pills{gap:6px;flex-wrap:nowrap}.mt-pill{padding:7px 10px;font-size:13px;gap:5px}.mt-pill .mt-car{display:none}}
@media (max-width:600px){.mt-bpm{font-size:64px}.mt-num{min-width:120px}.mt-hero{gap:14px}
 .mt-menu.sheet{position:fixed;left:0;right:0;bottom:0;border-radius:22px 22px 0 0;padding:18px 16px calc(18px + env(safe-area-inset-bottom));max-height:75vh;overflow:auto}}
`;
const MT_SUB_GLYPH = { 'Beats only': '♩', 'Quavers': '♫', 'Triplets': '♪♪♪', 'Semiquavers': '♬', 'Dotted crotchets': '♩.' };
const MT_SUB_GLYPH_C = { 3: '♪♪♪', 6: '♬♬♬' };   // compound time, counted in dotted crotchets: the beat split in 3 or 6
function mtSoundApply(p, patch) {   // the same as SoundSettings' set(): store, then let the visitor hear the choice
  const np = { ...p, ...patch }; saveSoundPrefs(np);
  const ctx = getAudio(); if (!ctx) return np;
  if (patch.voice === 'myvoice') loadMyVoiceBufs(ctx);
  else if (patch.voice) { reloadCount(); setTimeout(() => { stopClicks(); const c = getAudio(); [0, 1, 2, 3].forEach(i => sayCount(c, c.currentTime + 0.1 + i * 0.6, String(i + 1))); }, 600); }
  else if (patch.click) { stopClicks(); [0, 1, 2, 3].forEach(i => metroClick(ctx, ctx.currentTime + 0.1 + i * 0.5, i === 0, 0.3)); }
  return np;
}
function MtMenu({ id, label, value, glyph, open, setOpen, children }) {
  const btn = useRef(null), box = useRef(null), isOpen = open === id;
  const [pos, setPos] = useState(null);
  const phone = () => { try { return matchMedia('(max-width: 600px)').matches; } catch (e) { return false; } };
  useEffect(() => {
    if (!isOpen) return;
    const r = btn.current.getBoundingClientRect(), W = 300;
    const cx = Math.max(W / 2 + 8, Math.min(innerWidth - W / 2 - 8, r.left + r.width / 2));
    setPos(phone() ? null : { position: 'absolute', top: r.bottom + scrollY + 8, left: cx - W / 2 + scrollX, width: W });
    const close = (back) => { setOpen(null); if (back && btn.current) btn.current.focus(); };
    const onKey = e => { if (e.key === 'Escape') { e.preventDefault(); close(true); } };
    const onDown = e => { if (box.current && box.current.contains(e.target)) return; if (btn.current && btn.current.contains(e.target)) return; close(false); };
    const onResize = () => close(false);
    document.addEventListener('keydown', onKey); document.addEventListener('pointerdown', onDown); addEventListener('resize', onResize);
    const f = setTimeout(() => { const b = box.current && (box.current.querySelector('.mt-opt.on') || box.current.querySelector('button')); if (b) b.focus(); }, 0);
    return () => { clearTimeout(f); document.removeEventListener('keydown', onKey); document.removeEventListener('pointerdown', onDown); removeEventListener('resize', onResize); };
  }, [isOpen]);
  const sheet = isOpen && !pos;
  return (
    <>
      <button ref={btn} type="button" className={'mt-pill' + (isOpen ? ' on' : '')} data-testid={'mt-pill-' + id} aria-haspopup="dialog" aria-expanded={isOpen} aria-controls={'mt-menu-' + id} onClick={() => setOpen(isOpen ? null : id)}>
        <span className="mt-sr">{label}</span><b className={glyph ? 'g' : undefined}>{value}</b><span className="mt-car" aria-hidden="true">▾</span>
      </button>
      {isOpen && ReactDOM.createPortal(<>
        {sheet && <div className="mt-scrim" aria-hidden="true"/>}
        <div ref={box} id={'mt-menu-' + id} data-testid={'mt-menu-' + id} role="dialog" aria-label={label} className={'mt-menu' + (sheet ? ' sheet' : '')} style={pos || undefined}>{children}</div>
      </>, document.body)}
    </>
  );
}
// "The Butler's Metronome" (her 12 Dec 20:53-21:02; Director's note 21:48): the dial below dressed as a pocket watch on cream:
// a thick navy ring with a thin inner ring, 60 ticks (every fifth longer), a watch bow on top, no needle; inside, the ORIGINAL
// side-profile butler cameo (_workspace/book-v3/level/cameo.svg, unchanged, inlined by make_all.py), BPM in coral, the number
// (Playfair Display 900) at the dial's centre, the tempo word in Playfair italic. Navy lines and text on cream; coral only for BPM
// and the beat dots. Start / Stop filled navy, cream text, spaced capitals.
// Before (her 12 Dec 18:58-19:06; Director's notes 18:59, 19:25; claude/idea-queue.md "Stand-alone metronome, her design"): the site's
// metronome (?tool=metronome&site=1) as a DIAL on cream. A still navy ring; inside it "BPM" in coral, the tempo large in navy, the
// Italian word small in italics; nothing else inside the ring (her 12 Dec 20:27, Director's note 20:28: the pendulum needle, its
// weight and pivot taken out, "깔끔하게"). Under it the beat dots (only the sounding one red: now the one motion),
// −1 / Tap / +1, three pills that open menus (time, the split of each beat, the sound), and one navy Start / Stop.
// Built on the 18:59 run's site view (9c53172: MtMenu, the pills' popover / bottom sheet, the language and address fixes).
// Only the site view: the app's own metronome (MetronomeDial without site=1) is unchanged.
const MD_CSS = `
.md{max-width:460px;margin:0 auto;text-align:center;color:#26296b;background:#f8f1de;border:1.5px solid rgba(38,41,107,.18);border-radius:28px;padding:18px 16px 24px;font-family:Inter,system-ui,sans-serif}
.md-dial{display:block;width:min(300px,78vw);height:auto;margin:0 auto;touch-action:none;cursor:ns-resize;user-select:none;-webkit-user-select:none}
.md-dots{display:flex;flex-wrap:wrap;justify-content:center;align-items:flex-start;gap:8px 4px;margin:14px 0 16px;min-height:34px}
.md-beat{display:flex;flex-direction:column;align-items:center;min-width:26px}
.md-dot{width:14px;height:14px;border-radius:50%;background:rgba(38,41,107,.18);transition:transform .06s,background .06s}
.md-dot.bar{width:18px;height:18px}.md-dot.weak{width:10px;height:10px}
.md-dot.on{background:#e4572e;transform:scale(1.25)}
.md-dl{font:700 11px/1 Inter,system-ui,sans-serif;color:#9ea0c2;margin-top:6px}
.md-pulses{display:grid;grid-template-columns:repeat(3,18px);justify-content:center;margin-top:6px}
.md-pulse{width:18px;height:18px;border:0;background:transparent;padding:0;cursor:pointer;display:flex;align-items:center;justify-content:center}
.md-pulse i{display:block;border-radius:50%;width:8px;height:8px;background:#8a8cb3}
.md-pulse.L i{width:11px;height:11px;background:#26296b}.md-pulse.S i{background:transparent;box-shadow:inset 0 0 0 1.5px #b9bbd3}
.md-n{display:flex;align-items:center;gap:2px;margin-top:4px}
.md-n button{width:20px;height:20px;border-radius:50%;border:1px solid #26296b;background:transparent;color:#26296b;font:700 13px/1 Inter,system-ui,sans-serif;padding:0;cursor:pointer}
.md-n b{font:800 12px/1 Inter,system-ui,sans-serif;min-width:12px}
.md-row{display:flex;justify-content:center;gap:10px;margin:4px 0 14px}
.md-btn{min-width:72px;height:48px;border-radius:16px;border:1.5px solid #26296b;background:transparent;color:#26296b;font:700 16px/1 Inter,system-ui,sans-serif;cursor:pointer;touch-action:manipulation;user-select:none;-webkit-user-select:none}
.md-btn:hover{background:rgba(38,41,107,.05)}.md-btn:active{background:rgba(38,41,107,.1)}
.md .mt-pills{margin:0 0 18px}
.md .mt-pill{color:#26296b;font-weight:800;gap:8px;padding:8px 16px;background:transparent;border-color:#26296b}
.md .mt-pill:hover,.md .mt-pill.on{background:rgba(38,41,107,.05)}
.md .mt-pill .mt-car{color:#26296b}
.md .mt-pill svg{display:block}
.md .mt-pill .mt-car{display:inline}
.md-go{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;max-width:320px;height:58px;margin:0 auto;border:0;border-radius:999px;background:#26296b;color:#f8f1de;font:800 16px/1 Inter,system-ui,sans-serif;letter-spacing:.24em;text-transform:uppercase;cursor:pointer}
.md-go:focus-visible,.md-btn:focus-visible,.md-pulse:focus-visible,.md-n button:focus-visible{outline:2px solid #e4572e;outline-offset:3px}
.md-opt-r{display:flex;align-items:center;justify-content:center;min-width:58px;height:26px}
.mt-opt.on .md-opt-r svg *{stroke:#f8f1de}.mt-opt.on .md-opt-r svg .f{fill:#f8f1de}.mt-opt.on .md-opt-r svg text{fill:#f8f1de;stroke:none}
/* the menus take the watch's look: cream sheet, navy lines and text, the chosen item filled navy */
.mt-menu{background:#f8f1de;border:1.5px solid #26296b}
.mt-menu h3{color:#26296b}
.mt-opt{background:transparent;border:1px solid rgba(38,41,107,.35)}
.mt-opt:hover{border-color:#26296b;background:rgba(38,41,107,.05)}
.mt-opt.on{background:#26296b;color:#f8f1de;border-color:#26296b}
.md-head{font-family:'Playfair Display',Georgia,serif}
.md-cust{background:transparent;border:1px solid rgba(38,41,107,.35);border-radius:12px;padding:10px 12px;margin-top:6px}
.md-cust .r{display:flex;align-items:center;justify-content:space-between;gap:8px;font:600 14px/1.2 Inter,system-ui,sans-serif;color:#26296b;margin:4px 0}
.md-cust .n{display:flex;align-items:center;gap:6px}
.md-cust .n button,.md-cust .rs{border:1.5px solid #26296b;background:transparent;color:#26296b;border-radius:10px;min-width:34px;height:34px;font:700 15px/1 Inter,system-ui,sans-serif;cursor:pointer}
.md-cust .rs{padding:0 12px;font-size:13px}
.md-sw{position:relative;width:44px;height:26px;border-radius:13px;border:1.5px solid #26296b;background:transparent;cursor:pointer;flex:0 0 44px}
.md-sw.on{background:#26296b}.md-sw i{position:absolute;top:2px;left:2px;width:19px;height:19px;border-radius:50%;background:#26296b;transition:left .15s}.md-sw.on i{left:20px;background:#f8f1de}
.md-line{font:600 12.5px/1.45 Inter,system-ui,sans-serif;color:#6d6f9c;margin:10px 0 0}
`;
// One beat split into pulses: onsets (fractions of the beat), the counting word of each (her way: + for "and"), and its tiny notation.
const MD_SUBS = [
  { id: 'beat', grp: 'even', en: 'Beat only', ko: '박만', on: [0], lab: ['#'], g: { n: 1 } },
  { id: 'q2', grp: 'even', en: 'Quavers (1 +)', ko: '8분음표 (1 +)', on: [0, 1 / 2], lab: ['#', '+'], g: { n: 2, beam: 1 } },
  { id: 't3', grp: 'even', en: 'Triplets (1 + a)', ko: '셋잇단음표 (1 + a)', on: [0, 1 / 3, 2 / 3], lab: ['#', '+', 'a'], g: { n: 3, beam: 1, tup: '3' } },
  { id: 's4', grp: 'even', en: 'Semiquavers (1 e + a)', ko: '16분음표 (1 e + a)', on: [0, 1 / 4, 1 / 2, 3 / 4], lab: ['#', 'e', '+', 'a'], g: { n: 4, beam: 1, sec: [[0, 3]] } },
  { id: 'swing', grp: 'dot', en: 'Swing quavers', ko: '스윙 8분음표', on: [0, 2 / 3], lab: ['#', '+'], g: { n: 2, beam: 1, swing: 1 } },
  { id: 'dqs', grp: 'dot', en: 'Dotted quaver and semiquaver', ko: '점8분음표와 16분음표', on: [0, 3 / 4], lab: ['#', 'a'], g: { n: 2, beam: 1, dots: [0], stub: [[1, -1]] } },
  { id: 'sdq', grp: 'dot', en: 'Semiquaver and dotted quaver', ko: '16분음표와 점8분음표', on: [0, 1 / 4], lab: ['#', 'e'], g: { n: 2, beam: 1, dots: [1], stub: [[0, 1]] } },
  { id: 'shuf', grp: 'dot', en: 'Triplet shuffle', ko: '셋잇단 셔플', on: [0, 2 / 3], lab: ['#', 'a'], g: { n: 2, crot: 1, flag: [1], tup: '3' } },
  { id: 'qss', grp: 'grp', en: 'Quaver and two semiquavers', ko: '8분음표와 16분음표 둘', on: [0, 1 / 2, 3 / 4], lab: ['#', '+', 'a'], g: { n: 3, beam: 1, sec: [[1, 2]] } },
  { id: 'ssq', grp: 'grp', en: 'Two semiquavers and quaver', ko: '16분음표 둘과 8분음표', on: [0, 1 / 4, 1 / 2], lab: ['#', 'e', '+'], g: { n: 3, beam: 1, sec: [[0, 1]] } },
  { id: 'q5', grp: 'grp', en: 'Quintuplets', ko: '다섯잇단음표', on: [0, 1 / 5, 2 / 5, 3 / 5, 4 / 5], lab: ['#', '', '', '', ''], g: { n: 5, beam: 1, sec: [[0, 4]], tup: '5' } },
  { id: 'x6', grp: 'grp', en: 'Sextuplets', ko: '여섯잇단음표', on: [0, 1 / 6, 2 / 6, 3 / 6, 4 / 6, 5 / 6], lab: ['#', '', '', '', '', ''], g: { n: 6, beam: 1, sec: [[0, 5]], tup: '6' } },
];
const MD_GROUPS = [['even', 'Even', '고르게'], ['dot', 'Dotted and swing', '점음표와 스윙'], ['grp', 'Groups', '묶음']];
const MD_CUST_KEY = 'pb_metro_custom_v1';
const MD_CUST0 = { each: false, n: 3, per: [], acc: {} };
function mdLoadCustom() { try { const c = JSON.parse(localStorage.getItem(MD_CUST_KEY) || 'null'); if (c && typeof c === 'object') return { ...MD_CUST0, ...c }; } catch (e) {} return { ...MD_CUST0 }; }
function mdSaveCustom(c) { try { localStorage.setItem(MD_CUST_KEY, JSON.stringify(c)); } catch (e) {} }
function mdCustN(c, b) { const v = c.each ? c.per[b] : c.n; return Math.max(1, Math.min(9, v || c.n || 1)); }
function mdAcc(c, b, p) { return (c.acc || {})[b + '-' + p] || (p === 0 ? 'L' : 'N'); }
// Tiny notation for a menu item or the pill: noteheads, stems up, beams, dots, a flag, a tuplet number. Inked in currentColor.
function MdRhythm({ g, h = 24 }) {
  if (!g) return null;
  if (g.custom) return <svg width="34" height={h} viewBox="0 0 34 24" aria-hidden="true"><text x="17" y="17" textAnchor="middle" fontSize="13" fontWeight="800" fill="currentColor" fontFamily="Inter,system-ui,sans-serif">1–9</text></svg>;
  const n = g.n, gap = n > 4 ? 8 : 10, x0 = 5, W = x0 * 2 + (n - 1) * gap + 8, top = 6, base = 19, el = [];
  const x = i => x0 + i * gap + 3.2;
  for (let i = 0; i < n; i++) {
    el.push(<ellipse key={'h' + i} className="f" cx={x(i) - 3} cy={base} rx="3.4" ry="2.5" transform={`rotate(-20 ${x(i) - 3} ${base})`} fill="currentColor"/>);
    el.push(<line key={'s' + i} x1={x(i)} y1={base - 1} x2={x(i)} y2={top} stroke="currentColor" strokeWidth="1.2"/>);
    if ((g.dots || []).includes(i)) el.push(<circle key={'d' + i} className="f" cx={x(i) + 2.6} cy={base + 0.5} r="1.2" fill="currentColor"/>);
  }
  if (g.beam) el.push(<line key="b1" x1={x(0) - 0.6} y1={top + 1} x2={x(n - 1) + 0.6} y2={top + 1} stroke="currentColor" strokeWidth="2.6"/>);
  (g.sec || []).forEach(([a, b], k) => el.push(<line key={'b2' + k} x1={x(a) - 0.6} y1={top + 4.6} x2={x(b) + 0.6} y2={top + 4.6} stroke="currentColor" strokeWidth="2.6"/>));
  (g.stub || []).forEach(([a, d], k) => el.push(<line key={'st' + k} x1={x(a)} y1={top + 4.6} x2={x(a) + d * 4.5} y2={top + 4.6} stroke="currentColor" strokeWidth="2.6"/>));
  (g.flag || []).forEach(i => el.push(<path key={'f' + i} d={`M${x(i)} ${top} q 1 4 5 6 q -2 -1 -5 -2`} fill="none" stroke="currentColor" strokeWidth="1.3"/>));
  if (g.tup) el.push(<text key="tu" x={(x(0) + x(n - 1)) / 2} y={top - 0.5} textAnchor="middle" fontSize="7" fontWeight="800" fill="currentColor" fontFamily="Inter,system-ui,sans-serif">{g.tup}</text>);
  if (g.swing) el.push(<text key="sw" x={(x(0) + x(n - 1)) / 2} y={top - 0.5} textAnchor="middle" fontSize="6.5" fontWeight="800" fontStyle="italic" fill="currentColor" fontFamily="Inter,system-ui,sans-serif">sw.</text>);
  return <svg width={W} height={h} viewBox={`0 -2 ${W} 24`} aria-hidden="true">{el}</svg>;
}
// The pulses of one bar: { pulse, level (2 bar / 1 beat or group / 0 weak pulse), num, ... } per counted dot of the bar.
function mdPulses(m, grp, cmode) {
  const out = [];
  if (m.kind === 'compound' && cmode !== 'dc') { for (let i = 0; i < m.beats * 3; i++) out.push({ level: i === 0 ? 2 : i % 3 === 0 ? 1 : 0, num: String(i + 1), voice: true }); return out; }
  if (m.kind === 'odd') { const g = m.groups[grp] || m.groups[0]; g.forEach(n => { for (let i = 0; i < n; i++) out.push({ level: out.length === 0 ? 2 : i === 0 ? 1 : 0, num: String(i + 1), voice: false }); }); return out; }
  for (let b = 0; b < m.beats; b++) out.push({ level: b === 0 ? 2 : 1, num: String(b + 1), voice: true });
  return out;
}
// Every sound of one bar, in pulse units from the bar's start. Pure (no audio): the live scheduler and the timing test both use it.
function mdBarEvents(pulses, subId, cust) {
  const ev = [];
  pulses.forEach((p, b) => {
    let on, lab, acc;
    if (subId === 'custom') { const n = mdCustN(cust, b); on = []; lab = []; acc = []; for (let j = 0; j < n; j++) { on.push(j / n); lab.push(j === 0 ? '#' : n === 2 ? '+' : ''); acc.push(mdAcc(cust, b, j)); } }
    else { const s = MD_SUBS.find(x => x.id === subId) || MD_SUBS[0]; on = s.on; lab = s.lab; acc = on.map((_, j) => j === 0 ? 'L' : 'N'); }
    on.forEach((o, j) => { if (acc[j] !== 'S') ev.push({ at: b + o, pulse: b, first: j === 0, level: p.level, acc: acc[j], word: lab[j] === '#' ? p.num : lab[j] === '+' ? 'and' : '', voice: p.voice }); });
  });
  return ev;
}
// The scheduler, also pure: given the start t0 and the pulse length, the next events up to `until`. state = { bar, i }.
function mdPump(state, evs, t0, unit, barUnits, until, emit) {
  if (!evs.length) return;
  for (let guard = 0; guard < 10000; guard++) {
    const e = evs[state.i], at = t0 + state.bar * barUnits * unit + e.at * unit;
    if (at > until) break;
    emit(e, at);
    state.i++; if (state.i >= evs.length) { state.i = 0; state.bar++; }
  }
}
function mdSound(ctx, e, at) {
  if (e.first && e.acc === 'L') {
    if (SOUND.count === 'voice' && e.voice && /^[1-8]$/.test(e.word) && sayCount(ctx, at, e.word, 1)) return;
    metroClick(ctx, at, e.level, e.level === 2 ? 0.34 : e.level === 1 ? 0.24 : 0.16);
    return;
  }
  if (SOUND.count === 'voice' && e.word === 'and' && e.acc !== 'L' && sayCount(ctx, at, 'and', 0.6)) return;
  if (e.acc === 'L') metroClick(ctx, at, 1, 0.22); else metroClick(ctx, at, 0, 0.1);
}
const MD_R = 134;   // the watch's thick ring (radius of its centre line)
const MD_CAMEO = 'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjggMTIgMTg0IDIzMiI+PGNsaXBQYXRoIGlkPSJiazEiPjxlbGxpcHNlIGN4PSIxMDAiIGN5PSIxMjgiIHJ4PSI4MCIgcnk9IjEwNCIvPjwvY2xpcFBhdGg+PGVsbGlwc2UgY3g9IjEwMCIgY3k9IjEyOCIgcng9Ijg4IiByeT0iMTEyIiBmaWxsPSIjZmZmZmZmIiBzdHJva2U9IiMyNjI5NmIiIHN0cm9rZS13aWR0aD0iMS42Ii8+PGVsbGlwc2UgY3g9IjEwMCIgY3k9IjEyOCIgcng9Ijg0IiByeT0iMTA4IiBmaWxsPSJub25lIiBzdHJva2U9IiMyNjI5NmIiIHN0cm9rZS13aWR0aD0iMC42Ii8+PGVsbGlwc2UgY3g9IjEwMCIgY3k9IjEyOCIgcng9IjgwIiByeT0iMTA0IiBmaWxsPSIjZmZmZmZmIi8+PGcgY2xpcC1wYXRoPSJ1cmwoI2JrMSkiPjxnIHRyYW5zZm9ybT0idHJhbnNsYXRlKDEyLjcgMjIpIHNjYWxlKDAuOSkiPjxwYXRoIGQ9Ik00MCAxMjIgQzM5IDExNCA0NCAxMDYgNTIgMTAwIEM2MCA5NCA3MCA4OCA4MiA4NSBDODAgNjIgODQgMzQgOTMgMTUgQzk3IDggMTA0IDkgMTA0IDE4IEMxMDQgNDAgMTAxIDY0IDEwMCA4MyBDMTAyIDg0IDEwNCA4NCAxMDYgODMgQzExMSA2MiAxMjAgNDAgMTI5IDI1IEMxMzMgMTkgMTQwIDIxIDEzOCAyOSBDMTMzIDUwIDEyNCA3NCAxMTggOTIgQzEyNyAxMDEgMTMwIDExNCAxMjcgMTI2IEMxMjQgMTM3IDExNyAxNDUgMTExIDE1MCBDMTEwIDE1NSAxMTEgMTU5IDExNSAxNjIgQzEzNCAxNjggMTUyIDE4MCAxNjAgMjAwIEMxNjUgMjEyIDE2NiAyMjYgMTY2IDI0MCBMMzQgMjQwIEMzNiAyMTYgNDQgMTk0IDU2IDE3OCBDNjAgMTcxIDY0IDE2NiA2OCAxNjEgQzcyIDE1NyA3OCAxNTIgODQgMTUwIEM3NiAxNDggNjQgMTQyIDU2IDEzNiBDNTEgMTMzIDQ2IDEzMCA0NCAxMjggQzQxIDEyNiA0MCAxMjQgNDAgMTIyIFoiIGZpbGw9IiMyNjI5NmIiLz48cGF0aCBkPSJNODggODAgQzg4IDU4IDkxIDM2IDk3IDIwIiBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS13aWR0aD0iMi4yIiBzdHJva2Utb3BhY2l0eT0iMC40NSIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIi8+PGcgdHJhbnNmb3JtPSJyb3RhdGUoMCA4MCAxMDQpIj48ZWxsaXBzZSBjeD0iODAiIGN5PSIxMDQiIHJ4PSI1LjQiIHJ5PSI0LjQiIGZpbGw9IiNmZmZmZmYiLz48Y2lyY2xlIGN4PSI3OS4yIiBjeT0iMTA0LjMiIHI9IjIuNzMiIGZpbGw9IiMyNjI5NmIiLz48Y2lyY2xlIGN4PSI3OC4yIiBjeT0iMTAzLjIiIHI9IjAuOSIgZmlsbD0iI2ZmZmZmZiIvPjwvZz48cGF0aCBkPSJNNDMgMTI1IEM0NiAxMjYgNDggMTI4IDQ5IDEzMSIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmZmZmIiBzdHJva2Utd2lkdGg9IjEuMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIi8+PHBhdGggZD0iTTg1IDE2MiBDOTEgMTU4IDEwMyAxNTggMTA5IDE2MiBMOTkgMjI4IEw5NSAyMjggWiIgZmlsbD0iI2ZmZmZmZiIvPjxnIGZpbGw9Im5vbmUiIHN0cm9rZT0iI2ZmZmZmZiIgc3Ryb2tlLXdpZHRoPSIxLjIiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCI+PHBhdGggZD0iTTgxIDE2MyBDODUgMTgyIDkwIDIwMCA5NCAyMzAiLz48cGF0aCBkPSJNMTEzIDE2MyBDMTA5IDE4MiAxMDQgMjAwIDEwMCAyMzAiLz48L2c+PHBhdGggZD0iTTEwOSAyMTggQzExNyAyMjIgMTI1IDIyMCAxMzMgMjEyIiBmaWxsPSJub25lIiBzdHJva2U9IiNmZmZmZmYiIHN0cm9rZS13aWR0aD0iMS4yIiBzdHJva2UtZGFzaGFycmF5PSIxLjMgMi40IiBzdHJva2UtbGluZWNhcD0icm91bmQiLz48Y2lyY2xlIGN4PSIxMzQuNSIgY3k9IjIxMC41IiByPSIyLjQiIGZpbGw9Im5vbmUiIHN0cm9rZT0iI2ZmZmZmZiIgc3Ryb2tlLXdpZHRoPSIxLjEiLz48ZyBzdHJva2U9IiMyNjI5NmIiIHN0cm9rZS13aWR0aD0iMC44IiBzdHJva2UtbGluZWNhcD0icm91bmQiIGZpbGw9Im5vbmUiPjxwYXRoIGQ9Ik00NiAxMjQgYy0xMCAtNCAtMjAgLTcgLTMyIC04Ii8+PHBhdGggZD0iTTQ2IDEyNiBjLTEyIDAgLTIyIDEgLTM0IDMiLz48cGF0aCBkPSJNNDcgMTI4IGMtOSA0IC0xOSA4IC0yOSAxMyIvPjwvZz48ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSg5NyAxNzApIHNjYWxlKDEuNSkiIHN0cm9rZT0iIzI2Mjk2YiIgc3Ryb2tlLXdpZHRoPSIwLjkiIHN0cm9rZS1saW5lam9pbj0icm91bmQiPjxwYXRoIGQ9Ik0wIDAgQy0zIC00IC04IC03IC0xNSAtOCBDLTE3LjUgLTQgLTE3LjUgNCAtMTUgOCBDLTggNyAtMyA0IDAgMCBaIiBmaWxsPSIjZTQ1NzJlIi8+PHBhdGggZD0iTTAgMCBDLTMgLTQgLTggLTcgLTE1IC04IEMtMTcuNSAtNCAtMTcuNSA0IC0xNSA4IEMtOCA3IC0zIDQgMCAwIFoiIGZpbGw9IiNlNDU3MmUiIHRyYW5zZm9ybT0ic2NhbGUoLTEgMSkiLz48cGF0aCBkPSJNLTYgLTMgQy05IC0yIC0xMSAwIC0xMyAwIE0tNiAzIEMtOSAyIC0xMSAwIC0xMyAwIE02IC0zIEM5IC0yIDExIDAgMTMgMCBNNiAzIEM5IDIgMTEgMCAxMyAwIiBmaWxsPSJub25lIiBzdHJva2Utb3BhY2l0eT0iMC40NSIgc3Ryb2tlLXdpZHRoPSIwLjciLz48cmVjdCB4PSItMy40IiB5PSItNC42IiB3aWR0aD0iNi44IiBoZWlnaHQ9IjkuMiIgcng9IjIiIGZpbGw9IiNlNDU3MmUiLz48L2c+PC9nPjwvZz48L3N2Zz4=';   // _workspace/book-v3/level/cameo.svg, byte for byte (make_all.py)
const MD_TICKS = Array.from({ length: 60 }, (_, i) => { const a = i * Math.PI / 30, long = i % 5 === 0, r1 = 121, r2 = long ? 110 : 115.5;
  return { x1: 150 + r1 * Math.sin(a), y1: 150 - r1 * Math.cos(a), x2: 150 + r2 * Math.sin(a), y2: 150 - r2 * Math.cos(a), long }; });
function MetroDialSite() {
  const [bpm, setBpm] = useState(88);
  const [run, setRun] = useState(false);
  const [mid, setMid] = useState('4/4');
  const [grp, setGrp] = useState(0);
  const [cmode, setCmode] = useState('q');
  const [sub, setSub] = useState('beat');
  const [cust, setCust] = useState(mdLoadCustom);
  const [cur, setCur] = useState(-1);
  const [open, setOpen] = useState(null);
  const [snd, setSnd] = useState(SOUND);
  const taps = useRef([]), clock = useRef(null);
  const m = METERS.find(x => x.id === mid) || METERS[2];
  const qMode = m.kind === 'compound' && cmode === 'q';
  const pulses = mdPulses(m, grp, cmode);
  const evs = mdBarEvents(pulses, sub, cust);
  const tmo = termForBpm(m.kind === 'odd' || qMode ? bpm / 2.5 : bpm);
  const showTerm = m.kind !== 'odd' && !qMode;
  const custKey = JSON.stringify(cust);
  const setC = (c) => { setCust(c); mdSaveCustom(c); };
  useEffect(() => {
    if (!run) return;
    const ctx = getAudio(); if (!ctx) return;
    stopClicks();
    const unit = 60 / bpm, lat = outLatency(ctx), t0 = ctx.currentTime + 0.1, st = { bar: 0, i: 0 }, vis = []; let alive = true;
    clock.current = { ctx, t0, unit, lat };
    const pump = () => {
      if (!alive) return;
      mdPump(st, evs, t0, unit, pulses.length, ctx.currentTime + 0.25, (e, at) => {
        mdSound(ctx, e, at);
        if (window.__mdLog) window.__mdLog.push(at - t0);   // automated timing tests only
        if (e.first) { const p = e.pulse; vis.push(setTimeout(() => { if (alive) setCur(p); }, Math.max(0, (at + lat - ctx.currentTime) * 1000))); }
      });
      if (vis.length > 64) vis.splice(0, vis.length - 64);
    };
    pump(); const iv = setInterval(pump, 40);
    return () => { alive = false; clearInterval(iv); vis.forEach(clearTimeout); stopClicks(); setCur(-1); clock.current = null; };
  }, [run, bpm, mid, grp, cmode, sub, custKey]);
  // −1 / +1: a tap is one step, holding repeats (14 a second, then faster after 1.5 s)
  const stepT = useRef(null), stepI = useRef(null), byPointer = useRef(false);
  const step = d => setBpm(b => Math.max(30, Math.min(240, b + d)));
  const stopHold = () => { clearTimeout(stepT.current); clearInterval(stepI.current); };
  useEffect(() => stopHold, []);
  const hold = d => ({
    onPointerDown: e => { if (e.pointerType === 'mouse' && e.button !== 0) return; byPointer.current = true; stopHold(); step(d); const t1 = performance.now(); stepT.current = setTimeout(() => { stepI.current = setInterval(() => step(performance.now() - t1 > 1500 ? d * 2 : d), 70); }, 420); },
    onPointerUp: stopHold, onPointerLeave: stopHold, onPointerCancel: stopHold, onContextMenu: e => e.preventDefault(),
    onClick: () => { if (byPointer.current) { byPointer.current = false; return; } step(d); },
  });
  // drag up / down on the dial changes the tempo (a quick way across the range)
  const drag = useRef(null);
  const dialDrag = {
    onPointerDown: e => { drag.current = { y: e.clientY, b: bpm }; try { e.currentTarget.setPointerCapture(e.pointerId); } catch (x) {} },
    onPointerMove: e => { if (!drag.current) return; const v = Math.round(drag.current.b + (drag.current.y - e.clientY) / 3); setBpm(Math.max(30, Math.min(240, v))); },
    onPointerUp: () => { drag.current = null; }, onPointerCancel: () => { drag.current = null; },
  };
  function tap() {
    const now = performance.now();
    taps.current = taps.current.filter(x => now - x < 3000).concat(now);
    const tt = taps.current;
    if (tt.length >= 3) { const gaps = tt.slice(1).map((x, i) => x - tt[i]); const avg = gaps.reduce((a, b) => a + b, 0) / gaps.length; setBpm(Math.max(30, Math.min(240, Math.round(60000 / avg)))); }
    const ctx = getAudio(); if (ctx) metroClick(ctx, ctx.currentTime + 0.01, 0, 0.2);
  }
  const pickMeter = (x, g) => { if (x.kind === 'compound' && m.kind !== 'compound') { setCmode('q'); setBpm(b => Math.min(240, b * 2)); } if (x.kind !== 'compound' && m.kind === 'compound' && cmode === 'q') setBpm(b => Math.max(30, Math.round(b / 2))); setMid(x.id); setGrp(g || 0); };
  const pickCmode = (v) => { if (v !== cmode) setBpm(b => v === 'dc' ? Math.max(30, Math.round(b / 3)) : Math.min(240, b * 3)); setCmode(v); };
  const choose = fn => () => { fn(); setOpen(null); };
  const soundPick = patch => () => { setSnd(mtSoundApply(snd, patch)); setOpen(null); };
  const clickNames = [['wood', t('Woodblock', '우드블록')], ['tick', t('Tick', '틱')], ['beep', t('Beep', '삐')]];
  const voiceNames = [['heart', t('Female (US)', '여성 (US)')], ['emma', t('Female (UK)', '여성 (UK)')], ['michael', t('Male', '남성')], ['myvoice', t('My voice', '내 목소리')]];
  const isVoice = snd.count === 'voice', myVoice = isVoice && snd.voice === 'myvoice';
  const subNow = sub === 'custom' ? { g: { custom: 1 }, en: 'Custom', ko: '직접 나누기' } : MD_SUBS.find(x => x.id === sub) || MD_SUBS[0];
  const tsLabel = m.id + (m.kind === 'odd' ? ' (' + m.groups[grp].join('+') + ')' : '');
  const cycle = (b, p) => { const a = mdAcc(cust, b, p), nx = a === 'L' ? 'N' : a === 'N' ? 'S' : 'L'; setC({ ...cust, acc: { ...cust.acc, [b + '-' + p]: nx } }); };
  const setPer = (b, d) => { const per = pulses.map((_, i) => mdCustN(cust, i)); per[b] = Math.max(1, Math.min(9, per[b] + d)); setC({ ...cust, per }); };
  return (
    <div data-testid="metro-site">
      <style>{MT_CSS + MD_CSS}</style>
      <div className="md" data-testid="md-card">
        <svg className="md-dial" data-testid="md-dial" viewBox="0 -34 300 334" role="img" aria-label={t(bpm + ' beats a minute', '1분에 ' + bpm + '박') + (showTerm ? ', ' + tmo.term : '')} {...dialDrag}>
          {/* the watch bow on top: a small ring and its stem (crown) */}
          <g data-testid="md-bow" fill="none" stroke="#26296b">
            <circle cx="150" cy="-17" r="12" strokeWidth="4"/>
            <rect x="144.5" y="-6" width="11" height="13" rx="2.5" fill="#26296b" strokeWidth="0"/>
            <rect x="141" y="5" width="18" height="6" rx="2" fill="#26296b" strokeWidth="0"/>
          </g>
          <circle cx="150" cy="150" r={MD_R} fill="#fffbf1"/>
          <circle data-testid="md-ring" cx="150" cy="150" r={MD_R} fill="none" stroke="#26296b" strokeWidth="8"/>
          <circle data-testid="md-ring-in" cx="150" cy="150" r="124.5" fill="none" stroke="#26296b" strokeWidth="1.2"/>
          <g data-testid="md-ticks" stroke="#26296b" strokeLinecap="round">{MD_TICKS.map((k, i) => <line key={i} x1={k.x1.toFixed(2)} y1={k.y1.toFixed(2)} x2={k.x2.toFixed(2)} y2={k.y2.toFixed(2)} strokeWidth={k.long ? 2.2 : 1}/>)}</g>
          <image data-testid="md-cameo" href={MD_CAMEO} x="129" y="47" width="42" height="52.96" preserveAspectRatio="xMidYMid meet"/>
          <text x="150" y="119" textAnchor="middle" fontSize="13" fontWeight="800" letterSpacing="3.2" fill="#e4572e" style={{fontFamily:"Inter,system-ui,sans-serif"}}>BPM</text>
          <text data-testid="md-bpm" x="150" y="173" textAnchor="middle" fontSize="64" fontWeight="900" fill="#26296b" style={{fontFamily:"'Playfair Display',Georgia,serif",fontVariantNumeric:'lining-nums tabular-nums'}}>{bpm}</text>
          {showTerm && <text data-testid="md-term" x="150" y="207" textAnchor="middle" fontSize="20" fontStyle="italic" fontWeight="700" fill="#26296b" style={{fontFamily:"'Playfair Display',Georgia,serif"}}>{tmo.term}</text>}
        </svg>
        <div className="md-dots" data-testid="md-dots">
          {pulses.map((p, b) => <div key={b} className="md-beat">
            <div style={{height:20,display:'flex',alignItems:'center'}}><div data-testid={'md-dot-' + b} className={'md-dot' + (p.level === 2 ? ' bar' : p.level === 0 ? ' weak' : '') + (b === cur ? ' on' : '')}/></div>
            <div className="md-dl">{p.num}</div>
            {sub === 'custom' && <div className="md-pulses" data-testid={'md-pulses-' + b} style={{gridTemplateColumns:'repeat(' + Math.min(3, mdCustN(cust, b)) + ',18px)'}}>
              {Array.from({ length: mdCustN(cust, b) }, (_, j) => { const a = mdAcc(cust, b, j); return <button key={j} type="button" className={'md-pulse ' + a} aria-label={t('Beat ' + (b + 1) + ', pulse ' + (j + 1) + ': ' + ({ L: 'loud', N: 'normal', S: 'silent' })[a], (b + 1) + '박 ' + (j + 1) + '번째: ' + ({ L: '세게', N: '보통', S: '쉼' })[a])} onClick={() => cycle(b, j)}><i/></button>; })}
            </div>}
            {sub === 'custom' && cust.each && <div className="md-n"><button type="button" aria-label={t('Fewer', '줄이기')} onClick={() => setPer(b, -1)}>−</button><b>{mdCustN(cust, b)}</b><button type="button" aria-label={t('More', '늘리기')} onClick={() => setPer(b, 1)}>+</button></div>}
          </div>)}
        </div>
        <div className="md-row">
          <button type="button" className="md-btn" data-testid="mt-minus" aria-label={t('Slower (hold to keep going)', '느리게 (누르고 있으면 계속)')} {...hold(-1)}>−1</button>
          <button type="button" className="md-btn" data-testid="mt-tap" aria-label={t('Tap the beat to set the tempo', '박에 맞춰 눌러 빠르기 정하기')} onClick={tap} style={{minWidth:96}}>{t('Tap', '탭')}</button>
          <button type="button" className="md-btn" data-testid="mt-plus" aria-label={t('Faster (hold to keep going)', '빠르게 (누르고 있으면 계속)')} {...hold(1)}>+1</button>
        </div>
        <div className="mt-pills">
          <MtMenu id="time" label={t('Time signature', '박자표')} value={tsLabel} open={open} setOpen={setOpen}>
            <h3>{t('Time signature', '박자표')}</h3>
            <div className="mt-grid" style={{gridTemplateColumns:'repeat(3,1fr)'}}>
              {METERS.flatMap(x => x.kind === 'odd' ? x.groups.map((g, gi) => [x, gi, x.id + ' (' + g.join('+') + ')']) : [[x, 0, x.id]]).map(([x, gi, l]) => { const on = x.id === m.id && (x.kind !== 'odd' || gi === grp); return <button key={l} type="button" className={'mt-opt ts' + (on ? ' on' : '')} aria-pressed={on} onClick={choose(() => pickMeter(x, gi))} style={{fontSize:x.kind === 'odd' ? 14 : 16}}>{l}</button>; })}
            </div>
            {m.kind === 'compound' && <>
              <h3>{t('Count', '세는 법')}</h3>
              <div className="mt-grid">{[['q', t('Every quaver, 1 to ' + m.beats * 3, '8분음표마다, 1부터 ' + m.beats * 3 + '까지')], ['dc', t('In dotted crotchets (fast)', '점4분음표로 (빠를 때)')]].map(([v, l]) =>
                <button key={v} type="button" className={'mt-opt' + (cmode === v ? ' on' : '')} aria-pressed={cmode === v} onClick={choose(() => pickCmode(v))}>{l}</button>)}</div>
            </>}
          </MtMenu>
          <MtMenu id="beat" label={t('Split each beat', '한 박 나누기')} value={<MdRhythm g={subNow.g} h={22}/>} glyph open={open} setOpen={setOpen}>
            {MD_GROUPS.map(([gid, en, ko]) => <React.Fragment key={gid}>
              <h3>{t(en, ko)}</h3>
              <div className="mt-grid">{MD_SUBS.filter(s => s.grp === gid).map(s => <button key={s.id} type="button" data-testid={'md-sub-' + s.id} className={'mt-opt' + (sub === s.id ? ' on' : '')} aria-pressed={sub === s.id} onClick={choose(() => setSub(s.id))}><span className="md-opt-r"><MdRhythm g={s.g}/></span>{t(s.en, s.ko)}</button>)}</div>
            </React.Fragment>)}
            <h3>{t('Custom', '직접 나누기')}</h3>
            <button type="button" data-testid="md-sub-custom" className={'mt-opt' + (sub === 'custom' ? ' on' : '')} aria-pressed={sub === 'custom'} onClick={() => setSub('custom')}><span className="md-opt-r"><MdRhythm g={{ custom: 1 }}/></span>{t('Custom: tap the pulses under the dots', '직접: 점 아래 작은 박을 눌러요')}</button>
            {sub === 'custom' && <div className="md-cust" data-testid="md-custom">
              {!cust.each && <div className="r"><span>{t('Split every beat into', '한 박을 나누기')}</span><span className="n"><button type="button" aria-label={t('Fewer', '줄이기')} onClick={() => setC({ ...cust, n: Math.max(1, cust.n - 1), acc: {} })}>−</button><b data-testid="md-cust-n" style={{minWidth:16}}>{cust.n}</b><button type="button" aria-label={t('More', '늘리기')} onClick={() => setC({ ...cust, n: Math.min(9, cust.n + 1), acc: {} })}>+</button></span></div>}
              <div className="r"><span>{t('Different for each beat', '박마다 다르게')}</span><button type="button" role="switch" aria-checked={cust.each} data-testid="md-each" className={'md-sw' + (cust.each ? ' on' : '')} onClick={() => setC({ ...cust, each: !cust.each, per: pulses.map(() => cust.n) })}><i/></button></div>
              <div className="r"><span style={{fontSize:12.5,color:'#6d6f9c',fontWeight:600}}>{t('Tap a pulse: loud, normal, silent.', '작은 박을 누르면: 세게, 보통, 쉼.')}</span><button type="button" className="rs" data-testid="md-reset" onClick={() => { setC({ ...MD_CUST0 }); setSub('beat'); setOpen(null); }}>{t('Reset', '처음으로')}</button></div>
            </div>}
          </MtMenu>
          <MtMenu id="sound" label={t('Sound', '소리')} value={isVoice ? t('Voice', '목소리') : t('Click', '클릭')} open={open} setOpen={setOpen}>
            <h3>{t('Click', '클릭')}</h3>
            <div className="mt-grid" style={{gridTemplateColumns:'repeat(3,1fr)'}}>{clickNames.map(([c, l]) => { const on = !isVoice && (snd.click || 'wood') === c; return <button key={c} type="button" className={'mt-opt' + (on ? ' on' : '')} style={{justifyContent:'center'}} aria-pressed={on} onClick={soundPick({ count: 'click', click: c })}>{l}</button>; })}</div>
            <h3>{t('Voice', '목소리')}</h3>
            <div className="mt-grid" style={{gridTemplateColumns:'repeat(2,1fr)'}}>{voiceNames.map(([v, l]) => { const on = isVoice && (snd.voice || 'heart') === v; return <button key={v} type="button" className={'mt-opt' + (on ? ' on' : '')} style={{justifyContent:'center'}} aria-pressed={on} onClick={soundPick({ count: 'voice', voice: v })}>{l}</button>; })}</div>
          </MtMenu>
        </div>
        <button type="button" className="md-go" data-testid="mt-go" aria-pressed={run} onClick={() => setRun(r => !r)}>
          {run ? <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><rect x="2" y="2" width="12" height="12" rx="2" fill="#f8f1de"/></svg> : <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 1.8 L14 8 L3 14.2 Z" fill="#f8f1de"/></svg>}
          {run ? t('Stop', '멈춤') : t('Start', '시작')}
        </button>
      </div>
      {myVoice && <div className="mt-voice" data-testid="mt-myvoice" style={{maxWidth:460,margin:'18px auto 0'}}>
        <h3>{t('My voice', '내 목소리')}</h3>
        <MyVoiceRecorder/>
        <div data-testid="metro-private" className="md-line">{t('Your recordings stay on this device only and are never uploaded. The browser asks for the microphone the first time you record.', '녹음은 이 기기에만 저장되고 어디에도 올라가지 않아요. 처음 녹음할 때 브라우저가 마이크 사용을 물어봐요.')}</div>
      </div>}
    </div>
  );
}

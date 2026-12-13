#!/usr/bin/env python3
"""The Butler's Metronome (site view), her 13 Dec 15:03 (Director's note 15:06):
1. the watch centred and inside the cream panel at every width (the dial was a fixed 300 px, wider than the panel's
   content box on phones, so it overflowed to the right): width 100%, max 300 px;
2. the drag is discoverable: a small navy up and down mark inside the ring at 12 and 6 o'clock, one grey line under the
   dial until the first drag that changes the tempo (remembered in localStorage, inside try/catch), and the tick ring
   turns with the drag (one tick per beat a minute; up = clockwise), settling on the nearest upright position on release.
Exact-once replacements; stops if any is not found exactly once. Usage: patch.py <drills.src.html> [--write]"""
import sys, pathlib
f = pathlib.Path(sys.argv[1]); s = f.read_text()
R = [
 # 1. centring
 (".md-dial{display:block;width:min(300px,78vw);height:auto;margin:0 auto;touch-action:none;cursor:ns-resize;",
  ".md-dial{display:block;width:100%;max-width:300px;height:auto;margin:0 auto;touch-action:none;cursor:ns-resize;"),
 (".md-dots{display:flex;",
  ".md-hint{font:600 12.5px/1.4 Inter,system-ui,sans-serif;color:#7a7c9e;margin:6px auto 0;max-width:300px}\n.md-dots{display:flex;"),
 # 2. state
 ("  const [snd, setSnd] = useState(SOUND);\n  const taps = useRef([]), clock = useRef(null);\n  const m = METERS.find(x => x.id === mid) || METERS[2];\n  const qMode",
  "  const [snd, setSnd] = useState(SOUND);\n  const [rot, setRot] = useState(0);   // the tick ring's turn while dragging (degrees)\n"
  "  const [hintGone, setHintGone] = useState(() => { try { return localStorage.getItem(MD_HINT_KEY) === '1'; } catch (e) { return false; } });\n"
  "  const taps = useRef([]), clock = useRef(null);\n  const m = METERS.find(x => x.id === mid) || METERS[2];\n  const qMode"),
 # the drag
 ("""    onPointerDown: e => { drag.current = { y: e.clientY, b: bpm }; try { e.currentTarget.setPointerCapture(e.pointerId); } catch (x) {} },
    onPointerMove: e => { if (!drag.current) return; const v = Math.round(drag.current.b + (drag.current.y - e.clientY) / 3); setBpm(Math.max(30, Math.min(240, v))); },
    onPointerUp: () => { drag.current = null; }, onPointerCancel: () => { drag.current = null; },""",
  """    onPointerDown: e => { if (e.pointerType === 'mouse' && e.button !== 0) return; drag.current = { y: e.clientY, b: bpm, r: rot, moved: false }; try { e.currentTarget.setPointerCapture(e.pointerId); } catch (x) {} },
    onPointerMove: e => { const d = drag.current; if (!d) return; const v = Math.max(30, Math.min(240, Math.round(d.b + (d.y - e.clientY) / 3))); if (v !== d.b) d.moved = true; setBpm(v); setRot(d.r + (v - d.b) * 6); },
    onPointerUp: () => { const d = drag.current; drag.current = null; setRot(r => Math.round(r / 30) * 30); if (d && d.moved && !hintGone) { setHintGone(true); try { localStorage.setItem(MD_HINT_KEY, '1'); } catch (x) {} } },
    onPointerCancel: () => { drag.current = null; setRot(r => Math.round(r / 30) * 30); },"""),
 # ticks turn; up and down marks; cameo 4 units lower to make room for the up mark
 ("""<g data-testid="md-ticks" stroke="#26296b" strokeLinecap="round">""",
  """<g data-testid="md-ticks" transform={'rotate(' + rot + ' 150 150)'} stroke="#26296b" strokeLinecap="round">"""),
 ("""          <image data-testid="md-cameo" href={MD_CAMEO} x="129" y="47" width="42\"""",
  """          {/* drag up or down: a small mark just inside the ticks at 12 and 6 o'clock (her 13 Dec 15:03) */}
          <g data-testid="md-arrows" fill="#26296b" aria-hidden="true"><path d="M150 42.5 L154.6 49 L145.4 49 Z"/><path d="M150 257.5 L154.6 251 L145.4 251 Z"/></g>
          <image data-testid="md-cameo" href={MD_CAMEO} x="129" y="51" width="42\""""),
 # the line under the dial
 ("""        </svg>
        <div className="md-dots" data-testid="md-dots">""",
  """        </svg>
        {!hintGone && <p className="md-hint" data-testid="md-hint">{t('Drag the watch up or down to change the speed', '시계를 위아래로 끌면 빠르기가 바뀌어요')}</p>}
        <div className="md-dots" data-testid="md-dots">"""),
 # the storage key
 ("const MD_R = 134;", "const MD_HINT_KEY = 'pb_metro_drag_hint_v1';   // '1' once a drag has changed the tempo (the hint line then stays hidden)\nconst MD_R = 134;"),
]
for a, b in R:
    n = s.count(a)
    if n != 1: sys.exit('STOP: found %d times: %s' % (n, a[:90]))
    s = s.replace(a, b)
if '--write' in sys.argv: f.write_text(s); print('written', f)
else: print('dry run OK (%d replacements)' % len(R))

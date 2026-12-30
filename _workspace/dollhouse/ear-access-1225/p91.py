#!/usr/bin/env python3
"""p91 (30 Dec 2026, her 16:55 "롱노트가 소리가 끌리지 않고 끊겨"): a long note sounds for its whole length. Two causes: in Rhythm reading every tap sounded for 0.3 s whatever the note; and the piano
files from F sharp 4 up die away much faster than a piano does (G4: 26 dB down after one second; the files below it 8 to 12 dB). Now a caught tap rings to the end of the written note (the next tap
ends it), and a long note is held up, so that it fades like the lower files, never louder than its own start. Run after p90, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'pianoHold' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:110]))
    s = s.replace(a, b)
sub("function pianoNote(ctx, t, freq, len, vol) {\n", """// p91: how each file fades (dB under its loudest, every 0.1 s from its start), and how far a long note is held up so that it fades as the files round middle C do:
// about 10 dB in the first second. At most 20 dB, and never above the note's own start
const _pianoFade = {}, PIANO_FADE = [0, -1, -2.4, -3.6, -4.6, -5.6, -6.6, -7.6, -8.6, -9.6, -10.5, -11.3, -12.1, -12.9, -13.7, -14.5, -15.3, -16.1, -16.9, -17.7, -18.5, -19.4, -20.3, -21.2, -22.1, -23];
function pianoFade(m) { if (_pianoFade[m]) return _pianoFade[m]; const b = _piano.buf[m], d = b.getChannelData(0), sr = b.sampleRate, w = Math.round(sr * 0.1), i0 = Math.round((_piano.on[m] || 0) * sr), e = [];
  for (let i = i0; i + w <= d.length; i += w) { let x = 0; for (let j = i; j < i + w; j += 3) x += d[j] * d[j]; e.push(Math.sqrt(x / (w / 3)) + 1e-6); }
  const top = Math.max(1e-6, ...e.slice(0, 4)), db = e.map(x => 20 * Math.log10(x / top)); return (_pianoFade[m] = db.map((x, i) => i ? (db[i - 1] + x + (db[i + 1] == null ? x : db[i + 1])) / 3 : x)); }
function pianoHold(m, rate, sec) { const a = pianoFade(m), at = (l, k) => { const i = Math.floor(k), y = l[Math.min(i, l.length - 1)], z = l[Math.min(i + 1, l.length - 1)]; return y + (z - y) * (k - i); }, k = Math.max(0, sec * 10 - 0.5);   // the middle of its tenth
  return Math.pow(10, Math.max(0, Math.min(20, at(PIANO_FADE, k) - at(a, k * rate))) / 20); }
function pianoNote(ctx, t, freq, len, vol) {
""")
sub("const release = () => { const now = ctx.currentTime; if (now >= end) return; try { out.gain.cancelScheduledValues(now); out.gain.setValueAtTime(0.9 * vel, now);", "let hold = () => 1; const release = () => { const now = ctx.currentTime; if (now >= end) return; try { out.gain.cancelScheduledValues(now); out.gain.setValueAtTime(0.9 * vel * hold(now - t), now);")
sub("""  out.gain.setValueAtTime(0.9 * vel, t);
  out.gain.setValueAtTime(0.9 * vel, end);
  out.gain.exponentialRampToValueAtTime(0.0008, end + 0.28); // damper
  if (loaded.length) {
    const near = loaded.reduce((b, m) => Math.abs(m - midi) < Math.abs(b - midi) ? m : b, loaded[0]);
""", """  const near = loaded.length ? loaded.reduce((b, m) => Math.abs(m - midi) < Math.abs(b - midi) ? m : b, loaded[0]) : null, L = end - t;
  out.gain.setValueAtTime(0.9 * vel, t);
  if (near != null && L > 0.45) { const rate = Math.pow(2, (midi - near) / 12), g = (x) => pianoHold(near, rate, Math.max(0, x)); hold = g; out.gain.setValueAtTime(0.9 * vel, t + 0.2);
    for (let x = 0.3; x < L - 0.02; x += 0.1) out.gain.linearRampToValueAtTime(0.9 * vel * g(x), t + x); out.gain.linearRampToValueAtTime(0.9 * vel * g(L), end); }
  else out.gain.setValueAtTime(0.9 * vel, end);
  out.gain.exponentialRampToValueAtTime(0.0008, end + 0.28); // damper
  if (loaded.length) {
""")
# Rhythm reading: the tap rings for the note it caught
sub("const tp = r.now(); taps.current.push(tp); const ctx = getAudio(); if (ctx) blip(ctx, ctx.currentTime, SRH_HZ, 0.3, 0.22, 'triangle'); live.hit(tp); }, [phase]);",
    "const tp = r.now(); taps.current.push(tp); const j = live.hit(tp), x = j == null ? null : snd[j], ctx = getAudio(); if (ring.current) ring.current();\n    ring.current = ctx ? blip(ctx, ctx.currentTime, SRH_HZ, x ? Math.max(0.2, r.at[r.lead] + (x.b + x.d) * r.spb - tp - Math.min(0.12, x.d * r.spb * 0.15)) : 0.2, 0.22, 'triangle') : null; }, [phase, pat]);   // a caught note rings to its written end")
sub("  const run = useRef(null), taps = useRef([]);\n  const L = RR_LEVELS[lv], items = pat.items,", "  const run = useRef(null), taps = useRef([]), ring = useRef(null);\n  const L = RR_LEVELS[lv], items = pat.items,")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p91')

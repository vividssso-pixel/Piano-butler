#!/usr/bin/env python3
"""Series chip on the AMEB lists (her 21 Dec 14:19-14:22: "시리즈만 보이면 될 거 같애").
Only the chip's words, size and colour change: S19 -> "Series 19", S1 (Leisure) -> "Series 1",
Manual -> "Manual list", AustAnth / Aust Anthology / Anthology -> "Australian Anthology".
Data, filters, order and everything else unchanged. Every replacement must match exactly once."""
import sys, pathlib
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')

FN = ("function pbSeriesLabel(s) { /* series chip words (21 Dec) */ "
      "if (!s) return s; var m = /^S(?:eries\\s*)?(\\d+)$/.exec(s); if (m) return 'Series ' + m[1]; "
      "if (s === 'Manual') return 'Manual list'; "
      "if (s === 'AustAnth' || s === 'Aust Anthology' || s === 'Anthology') return 'Australian Anthology'; "
      "return s; }\n")
CHIP_STYLE = "{{fontSize:12,lineHeight:'18px',background:'#ebebf4',color:'#26296b'}}"

def sub(text, old, new, f):
    n = text.count(old)
    if n != 1:
        sys.exit(f'STOP {f}: expected 1 match, found {n}: {old[:80]}')
    return text.replace(old, new)

grade = ['Prelim/piano-repertoire_prelim.html'] + [f'G{i}/piano-repertoire_g{i}.html' for i in range(1, 9)]
A = '{p.s && <span className="text-[10px] font-bold px-2 py-0.5 rounded-full bg-slate-100 text-slate-500">{p.s}</span>}'
A2 = '{p.s && <span className="font-bold px-2.5 py-0.5 rounded-full" style=' + CHIP_STYLE + '>{pbSeriesLabel(p.s)}</span>}'
B = "{p.s && <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${p.l === 'Collab' ? 'tag-collab' : 'bg-slate-100 text-slate-500'}`}>{p.s}</span>}"
B2 = ("{p.s && <span className={`font-bold px-2.5 py-0.5 rounded-full ${p.l === 'Collab' ? 'tag-collab' : ''}`} "
      "style={p.l === 'Collab' ? {fontSize:12,lineHeight:'18px'} : " + CHIP_STYLE[1:-1] + "}>{pbSeriesLabel(p.s)}</span>}")
for f in grade:
    p = root / f; t = p.read_text(encoding='utf-8')
    if 'pbSeriesLabel' in t: sys.exit(f'STOP {f}: already patched')
    t = sub(t, '<script type="text/babel">\n', '<script type="text/babel">\n' + FN, f)
    t = sub(t, B, B2, f) if B in t else sub(t, A, A2, f)
    p.write_text(t, encoding='utf-8'); print('ok', f)

OLD_BADGE = """        const map = {
            S19:      { bg:'#dbe8f5', color:'#2a5a8a', label:'S19' },
            S18:      { bg:'#e0daf5', color:'#4a2a9a', label:'S18' },
            S17:      { bg:'#ead8f5', color:'#6a2a9a', label:'S17' },
            AustAnth: { bg:'#fdf0d8', color:'#8a6a20', label:'AustAnth' },
            Manual:   { bg:'#eeeef6', color:'#6d6f9c', label:'Manual' },
            S4:       { bg:'#d8f0e8', color:'#1a7a50', label:'S4' },
            S3:       { bg:'#d8f0e8', color:'#1a7a50', label:'S3' },
            S2:       { bg:'#d8f0e8', color:'#1a7a50', label:'S2' },
            S1:       { bg:'#d8f0e8', color:'#1a7a50', label:'S1' },
        };
        return map[p.s] || null;"""
NEW_BADGE = """        return { label: pbSeriesLabel(p.s) };"""
OLD_USE = "{seriesBadge && bdg(seriesBadge.bg, seriesBadge.color, seriesBadge.label)}"
NEW_USE = ("{seriesBadge && <span style={{display:'inline-flex',alignItems:'center',fontSize:11,fontWeight:800,"
           "padding:'2px 8px',borderRadius:6,background:'#ebebf4',color:'#26296b',lineHeight:1.5}}>{seriesBadge.label}</span>}")
OLD_DICE = "{p.s && <span><b style={{color:'#8a8cb0'}}>Series</b> {p.s}</span>}"
NEW_DICE = ("{p.s && (/^Series /.test(pbSeriesLabel(p.s)) ? <span><b style={{color:'#8a8cb0'}}>Series</b> "
            "{pbSeriesLabel(p.s).slice(7)}</span> : <span><b style={{color:'#8a8cb0'}}>{pbSeriesLabel(p.s)}</b></span>)}")
for f in ['index.html', 'home-preview.html']:
    p = root / f; t = p.read_text(encoding='utf-8')
    if 'pbSeriesLabel' in t: sys.exit(f'STOP {f}: already patched')
    t = sub(t, 'function PieceCard({ p, openVideo }) {\n', FN + 'function PieceCard({ p, openVideo }) {\n', f)
    t = sub(t, OLD_BADGE, NEW_BADGE, f)
    t = sub(t, OLD_USE, NEW_USE, f)
    t = sub(t, OLD_DICE, NEW_DICE, f)
    p.write_text(t, encoding='utf-8'); print('ok', f)

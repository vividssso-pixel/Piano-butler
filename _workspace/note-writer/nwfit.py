# Build nw1.py, measure every page in Chrome, drop a row where a page overflows, repeat; report.
# python3 nwfit.py letters|doremi [book number, default 1]
import json, subprocess, sys, asyncio
from playwright.async_api import async_playwright
names = sys.argv[1] if len(sys.argv) > 1 else 'letters'
bk = sys.argv[2] if len(sys.argv) > 2 else '1'   # book number: nw<bk>.py
async def measure(path):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 900, 'height': 1200}); await pg.goto('file://' + path); await pg.wait_for_timeout(1200)
        r = await pg.evaluate('''() => [...document.querySelectorAll('.page')].map(p => {
            const R = p.getBoundingClientRect(), mm = R.height / 297, kids = [...p.children].filter(e => !e.classList.contains('pn') && !e.classList.contains('grow'));
            const foot = p.querySelector('.foot'); const g = p.querySelector('.grow');
            // anything that sticks out: of a framed box (rx=2), of its picture's width, or of the page's text column
            const out = [];
            p.querySelectorAll('svg.fig').forEach(sv => {
                const SR = sv.getBoundingClientRect();
                const frames = [...sv.querySelectorAll('rect')].filter(r => r.getAttribute('rx') === '2').map(r => r.getBoundingClientRect());
                sv.querySelectorAll('ellipse,path,text,line,circle,rect').forEach(el => {
                    if (el.getAttribute('rx') === '2') return;
                    let q = el.getBoundingClientRect(); if (!q.width && !q.height) return;
                    if (el.tagName === 'text') {   // the ink of the glyph, not its font box
                        const M = el.getScreenCTM(), pt = sv.createSVGPoint(); pt.x = +el.getAttribute('x'); pt.y = +el.getAttribute('y'); const P = pt.matrixTransform(M);
                        const cs = getComputedStyle(el), cv = document.createElement('canvas').getContext('2d');
                        cv.font = `${cs.fontWeight} ${parseFloat(el.getAttribute('font-size')) * M.a}px ${cs.fontFamily}`;
                        cv.textAlign = {middle: 'center', end: 'right'}[el.getAttribute('text-anchor')] || 'left';
                        const m = cv.measureText(el.textContent);
                        q = {left: P.x - m.actualBoundingBoxLeft, right: P.x + m.actualBoundingBoxRight, top: P.y - m.actualBoundingBoxAscent, bottom: P.y + m.actualBoundingBoxDescent};
                    }
                    const cx = (q.left + q.right) / 2, cy = (q.top + q.bottom) / 2, t = 0.25 * mm;
                    for (const f of frames) if (cx > f.left && cx < f.right && cy > f.top && cy < f.bottom &&
                        (q.left < f.left - t || q.right > f.right + t || q.top < f.top - t || q.bottom > f.bottom + t)) { out.push('box:' + el.tagName + ':' + (el.textContent || '').slice(0, 3)); break; }
                    if (q.left < SR.left - t || q.right > SR.right + t) out.push('fig:' + el.tagName);
                    if (q.left < R.left + 13 * mm || q.right > R.right - 13 * mm) out.push('page:' + el.tagName);
                });
            });
            return {key: p.dataset.key, over: +((p.scrollHeight - p.clientHeight) / mm).toFixed(1), free: g ? +(g.getBoundingClientRect().height / mm).toFixed(1) : null,
                    footgap: foot ? +((R.bottom - foot.getBoundingClientRect().bottom) / mm).toFixed(1) : null, out: [...new Set(out)]};
        })''')
        await b.close(); return r

FITF = f'nw{bk}-{names}-fit.json'
fit = {}
json.dump(fit, open(FITF, 'w'))
for it in range(8):
    r_ = subprocess.run(['python3', f'nw{bk}.py', '--names', names], capture_output=True, text=True)
    if r_.returncode: print(r_.stderr[-3000:]); sys.exit(1)
    res = asyncio.run(measure(f'/home/claude/nw/nw{bk}-{names}.html'))
    bad = [r for r in res if r['over'] > 0.2]
    if not bad: break
    for r in bad: fit[r['key']] = fit.get(r['key'], 0) + 1
    json.dump(fit, open(FITF, 'w')); print('iteration', it, 'overflow on', [(r['key'], r['over']) for r in bad])
print('fit', fit)
print('big free space (>25 mm):', [(r['key'], r['free']) for r in res if r['free'] and r['free'] > 25])
print('still over:', [(r['key'], r['over']) for r in res if r['over'] > 0.2])
print('sticking out:', [(r['key'], r['out']) for r in res if r['out']])
print('pages', len(res))

# Finds anything clipped or touching the page foot: each .page's content vs its box, and elements past the foot
import sys, asyncio
from playwright.async_api import async_playwright
async def main(path):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 900, 'height': 1200})
        await pg.goto('file://' + path); await pg.wait_for_timeout(1500)
        res = await pg.evaluate('''() => [...document.querySelectorAll('.page')].map((p, i) => {
            const r = p.getBoundingClientRect(); const mm = r.height / 297;
            const pn = p.querySelector('.pn'); const foot = p.querySelector('.foot');
            let worst = 0, what = '';
            p.querySelectorAll('.act, .foot, .timer, .card, .week, svg.fig, h1').forEach(e => {
                const q = e.getBoundingClientRect(); const over = (q.bottom - (r.bottom - 7 * mm)) / mm;
                if (over > worst) { worst = over; what = e.className.baseVal !== undefined ? 'svg' : e.className; }
            });
            const free = foot ? (foot.getBoundingClientRect().top - Math.max(...[...p.querySelectorAll('.act, .card, .timer')].map(e => e.getBoundingClientRect().bottom), r.top)) / mm : 0;
            return {page: i + 1, overflow_mm: +worst.toFixed(1), what, scroll: p.scrollHeight > p.clientHeight + 2, free_mm: +free.toFixed(1)};
        })''')
        await b.close()
        bad = [r for r in res if r['overflow_mm'] > 0 or r['scroll']]
        for r in res: print(r)
        print('PROBLEMS', len(bad))
asyncio.run(main(sys.argv[1]))

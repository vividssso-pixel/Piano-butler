# Practice Diary covers (her pick 5 Dec): white, 'Practice Diary', the length as a big coral number centred on a staff.
N,C,CR='#26296b','#e4572e','#fffefa'
FONT=open('/tmp/oc/cov.py').read().split("FONT='''")[1].split("'''")[0]
def cover(n,u,W,H,extra=''):
    s=W/180; sy=H/255
    st=''.join(f'<line x1="0" x2="{W}" y1="{(136+i*12)*sy}" y2="{(136+i*12)*sy}" stroke="{N}" stroke-opacity=".4" stroke-width="{max(1*s,1)}"/>' for i in range(5))
    return f'''<section class="cv" style="width:{W}px;height:{H}px;background:{CR};position:relative;overflow:hidden;page-break-after:always"><svg width="{W}" height="{H}" style="position:absolute;inset:0">{st}</svg>
<div style="position:absolute;left:{14*s}px;top:{16*sy}px;font-family:PF;font-weight:800;color:{N};font-size:{34*s}px;line-height:.92;letter-spacing:-.02em">Practice<br>Diary</div>{extra}
<div style="position:absolute;left:0;right:0;top:{108*sy}px;text-align:center;font-family:PF;font-weight:800;color:{C};font-size:{92*s}px;line-height:1;font-feature-settings:'lnum';letter-spacing:-.03em"><span style="position:relative">{n}<span style="position:absolute;left:100%;bottom:{22*s}px;margin-left:{6*s}px;font-family:Atk;font-size:{8*s}px;font-weight:800;letter-spacing:.25em;text-transform:uppercase;color:{N};white-space:nowrap">{u}</span></span></div>
<div style="position:absolute;left:{14*s}px;bottom:{12*sy}px;font-family:Atk;font-size:{6.5*s}px;letter-spacing:.35em;color:{N};opacity:.75">THE PIANO BUTLER</div></section>'''
def page(html,W,H): return f'<!doctype html><html><head><meta charset="utf-8"><style>{FONT}@page{{size:{'A4' if W==794 else 'A5'};margin:0}}body{{margin:0}}</style></head><body>{html}</body></html>'
if __name__=='__main__':
    D=[('1','week'),('12','weeks'),('52','weeks'),('88','keys')]
    css=f'{FONT}body{{margin:0;padding:24px;background:#f6f1e4;display:flex;gap:16px}}.cv{{border-radius:3px 7px 7px 3px;box-shadow:0 6px 14px rgba(28,30,79,.2);flex:none}}'
    open('/tmp/oc/final.html','w').write(f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>'+''.join(cover(n,u,180,255) for n,u in D)+'</body></html>')

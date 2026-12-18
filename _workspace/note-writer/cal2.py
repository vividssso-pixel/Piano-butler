import base64
F='node_modules/@fontsource/'
b=lambda p: base64.b64encode(open(F+p,'rb').read()).decode()
css=f"@font-face{{font-family:NM;src:url(data:font/woff2;base64,{b('noto-music/files/noto-music-music-400-normal.woff2')})}}@font-face{{font-family:NM2;src:url(data:font/woff2;base64,{b('noto-music/files/noto-music-latin-400-normal.woff2')})}}"
S=5
o=''.join(f'<line x1="5" x2="100" y1="{10+i*S}" y2="{10+i*S}" stroke="#26296b" stroke-width="0.3"/>' for i in range(5))
# notes on the middle line y=20; accidentals at font-size 4S with baseline offsets to test
for i,(g,dy) in enumerate([('♯',0),('♭',0),('♮',0)]):
    x=20+i*25
    o+=f'<ellipse cx="{x}" cy="20" rx="4" ry="2.5" fill="#26296b"/>'
    o+=f'<text x="{x-11}" y="{20+dy}" font-family="NM,NM2" font-size="{4*S}" fill="#e4572e">{g}</text>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 40" width="440mm" height="160mm">{o}</svg>'
open('cal2.html','w').write(f'<html><head><style>{css} body{{margin:0}}</style></head><body>{svg}</body></html>')

import base64
F='node_modules/@fontsource/'
b=lambda p: base64.b64encode(open(F+p,'rb').read()).decode()
css=f"@font-face{{font-family:NM;src:url(data:font/woff2;base64,{b('noto-music/files/noto-music-music-400-normal.woff2')})}}"
S=5
def staff(y0,clef,fs,base_line):
    o=''.join(f'<line x1="5" x2="100" y1="{y0+i*S}" y2="{y0+i*S}" stroke="#26296b" stroke-width="0.3"/>' for i in range(5))
    o+=f'<text x="8" y="{y0+base_line*S}" font-family="NM" font-size="{fs}" fill="#26296b">{clef}</text>'
    return o
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 120" width="440mm" height="480mm">'+staff(15,'\U0001D11E',20,4)+staff(55,'\U0001D122',20,3.57)+'</svg>'
open('cal.html','w').write(f'<html><head><style>{css} body{{margin:0}}</style></head><body>{svg}</body></html>')

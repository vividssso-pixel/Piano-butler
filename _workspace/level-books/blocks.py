import pymupdf as f, re, sys
def blocks(p):
    L=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']).strip()
            if t: L.append((round(l['spans'][0]['origin'][1],1),l['spans'][0]['origin'][0],t,l['spans'][0]['size']))
    L.sort(); H=[]
    for y,x,t,s in L:
        if s>12.5 and x<75 and 90<y<780 and not re.fullmatch(r'\d+',t):
            n=[q for q in L if abs(q[0]-y)<2 and q[1]<50 and re.match(r'\d+',q[2])]
            if n: H.append((y,re.match(r'\d+',n[0][2]).group(0),re.sub(r'^\d+\s*','',t)))
    out=[]
    for k,(y,n,h) in enumerate(H):
        e=H[k+1][0] if k+1<len(H) else 790
        out.append((n,h,y,e,' '.join(t for yy,x,t,s in L if y+2<yy<e-2)))
    return out
if __name__=='__main__':
    W=f.open(sys.argv[1])
    for i,p in enumerate(W):
        B=blocks(p); 
        if not B: continue
        tick=[b for b in B if 'ick a circle' in b[4]]; sw=[b for b in B if b[1]=='Secret word']
        if len(B)>4 or len(tick)>1 or len(sw)>1:
            print(f'--- p.{i+1}', [l for l in p.get_text().split('\n') if ' · ' in l][:1])
            for b in B: print('  ',b[0],b[1],f'({b[3]-b[2]:.0f}pt)','TICK' if b in tick else '',b[4][:190])

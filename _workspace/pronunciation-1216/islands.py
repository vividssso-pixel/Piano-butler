import subprocess,numpy as np,sys,json
SR=16000
def load(p):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32)
def islands(a,t0,t1,thr=0.012,mingap=0.30):
    seg=a[int(t0*SR):int(t1*SR)]; hop=int(SR*.01)
    e=np.array([np.abs(seg[i:i+hop]).max() if len(seg[i:i+hop]) else 0 for i in range(0,len(seg),hop)])
    on=e>thr; out=[]; i=0; n=len(on)
    while i<n:
        if on[i]:
            j=i
            while True:
                k=j
                while k<n and on[k]: k+=1
                g=k
                while g<n and not on[g]: g+=1
                if g<n and (g-k)*.01<mingap: j=g; continue
                out.append((round(t0+i*.01,2),round(t0+k*.01,2))); i=g; break
        else: i+=1
    return out
if __name__=='__main__':
    occ=json.load(open('occ.json')); U='/mnt/user-data/uploads/Piano Butler/books/read/'
    for f in sys.argv[1:]:
        a=load(U+f); seen=set()
        for o in occ:
            if o['f']!=f or (o['t0'],o['text']) in seen: continue
            seen.add((o['t0'],o['text']))
            print(o['t0'],o['t1'],o['text'][:110]); print('   ',islands(a,o['t0'],o['t1']))

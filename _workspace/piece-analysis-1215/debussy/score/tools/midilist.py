# list notes per bar per track from a LilyPond MIDI (9/8, quaver positions)
import sys, mido
NAMES=['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B']
def nm(p): return NAMES[p%12]+str(p//12-1)
def load(path):
    m=mido.MidiFile(path); tpq=m.ticks_per_beat
    out=[]
    for ti,tr in enumerate(m.tracks):
        t=0; on={}; name=''
        for msg in tr:
            t+=msg.time
            if msg.type=='track_name': name=msg.name
            if msg.type=='note_on' and msg.velocity>0: on.setdefault(msg.note,[]).append((t,msg.velocity))
            elif msg.type in('note_off','note_on'):
                if on.get(msg.note):
                    s,v=on[msg.note].pop(0); out.append((s/tpq*2, (t-s)/tpq*2, msg.note, v, ti, name))  # in quavers
    return sorted(out)
if __name__=='__main__':
    notes=load(sys.argv[1])
    bars={}
    for s,d,p,v,ti,name in notes:
        b=int(s//9)+1; bars.setdefault(b,[]).append((s-9*(b-1),d,p,v,ti))
    for b in sorted(bars):
        line=[]
        for ti in sorted(set(x[4] for x in bars[b])):
            ev={}
            for q,d,p,v,t in bars[b]:
                if t==ti: ev.setdefault((round(q,3),round(d,3)),[]).append(p)
            line.append('T%d: '%ti+' '.join('%g/%g:%s'%(q,d,'+'.join(nm(p) for p in sorted(ps))) for (q,d),ps in sorted(ev.items())))
        print('bar %d | '%b+' || '.join(line))

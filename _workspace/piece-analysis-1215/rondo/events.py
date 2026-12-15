import mido, json, sys
m=mido.MidiFile(sys.argv[1]); tpb=m.ticks_per_beat
ev=[]
for ti,tr in enumerate(m.tracks):
    t=0; on={}
    for msg in tr:
        t+=msg.time
        if msg.type=='note_on' and msg.velocity>0: on[msg.note]=(t,msg.velocity)
        elif msg.type in('note_off','note_on') and msg.note in on:
            s,v=on.pop(msg.note); ev.append((ti,s/tpb,(t-s)/tpb,msg.note,v))
ev.sort(key=lambda e:(e[1],e[0],e[3]))
json.dump(ev,open(sys.argv[2],'w'))
print(len(ev), set(e[0] for e in ev))

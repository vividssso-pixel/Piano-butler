import sys,re,json
root=sys.argv[1]
S=root+'/_workspace/moving-pictures-1214/h1-moving.src.html'; P=root+'/learn/h1-moving-preview.html'
src=open(S,encoding='utf-8').read(); page=open(P,encoding='utf-8').read()
m=re.search(r'CLIPS=(\[.*?\]);\n',page) or re.search(r'CLIPS=(\[.*?\]);',page)
clips=json.loads(m.group(1))
# rebuild check: src with page's own CLIPS and treble must equal page
i=src.index('{{TREBLE}}'); pre=src[:i]; j=page.index(pre)+len(pre) if page.startswith(pre) else None
assert j is not None
post=src[i+len('{{TREBLE}}'):]; k=post.index('{'+'{CLIPS}}')
mid=post[:k]
tre=page[len(pre):page.index(mid,len(pre))]
rebuild=src.replace('{{TREBLE}}',tre).replace('{{CLIPS}}',json.dumps(clips,ensure_ascii=False,separators=(',',':')))
print('rebuild == live page:',rebuild==page)
assert rebuild==page
tot=sum(c['s'] for c in clips); print('parts',[c['s'] for c in clips],'total',tot)
E=[("The Butler and Clara, about two and a half minutes. Press play:","The Butler and Clara, in five short parts: about two and a half minutes in all. Press play:"),
   ('<span class="tm" id="tm">0:00 / 0:39</span>','<span class="tm" id="tm">0:00 / %d:%02d</span>'%(tot//60,tot%60)),
   ("document.getElementById('tm').textContent=fmt(t)+' / '+fmt(d)}","var off=0,tot=0;for(i=0;i<CLIPS.length;i++){if(i<c)off+=CLIPS[i].s;tot+=CLIPS[i].s}document.getElementById('tm').textContent=fmt(off+t)+' / '+fmt(tot)}")]
for a,b in E:
    assert src.count(a)==1, a
    src=src.replace(a,b)
new=src.replace('{{TREBLE}}',tre).replace('{{CLIPS}}',json.dumps(clips,ensure_ascii=False,separators=(',',':')))
if len(sys.argv)>2 and sys.argv[2]=='--go':
    open(S,'w',encoding='utf-8').write(src); open(P,'w',encoding='utf-8').write(new); print('written')

"""The covers drawn on the site pages, the same look as the PDFs' covers (free_1229.py). Safe to run again."""
import re
BW='<span class="bw"><svg viewBox="0 0 40 24" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="%s"/></svg></span>'
CSS='''/* one cover for every book (29 Dec 2026): white for practice, red for the Writers */
.cv.n{padding:4.2% 4.2% 4.2% calc(4.2% + 6px)} .cv.n.red{background:#e4572e;box-shadow:inset 6px 0 0 rgba(0,0,0,.18),0 8px 18px rgba(28,30,79,.22)}
.cv.n .fr{position:relative;display:block;padding:0;outline:0;border:1.5px solid #26296b;color:#26296b;text-align:center} .cv.n.red .fr{border-color:#f7c4b3;color:#26296b}
.cv.n .fr>*{position:absolute;left:0;right:0;margin:0}
.cv.n .bw{top:20%} .cv.n .bw svg{width:17cqw;height:auto;display:block;margin:0 auto}
.cv.n .ti{top:30.5%;font-size:14.5cqw;line-height:1} .cv.n .ti.l{top:31.5%;font-size:12cqw} .cv.n.red .ti{color:#fffdf7}
.cv.n .dv{top:42.5%;left:43%;right:43%;width:auto;border-top:2px solid #e4572e} .cv.n.red .fr .dv{border-top-color:#26296b}
.cv.n .md{top:55.5%;font-family:'Playfair Display',Georgia,serif;font-weight:900;font-size:8.4cqw;line-height:1.1;color:#e4572e} .cv.n.red .md{color:#26296b}
.cv.n .bl{top:64%;padding:0 6%;font-size:4.8cqw;line-height:1.4;opacity:1}
.cv.n .ul{bottom:4.5%;font-size:3.9cqw;font-weight:700;letter-spacing:.14em} .cv.n.red .ul{color:#fffdf7}
'''
def cov(t,md,bl,red=False):
    bw=BW%(('#fffdf7','#fffdf7','#26296b') if red else ('#26296b','#26296b','#e4572e'))
    return f'<span class="cv n {"red" if red else "white"}"><span class="fr">{bw}<span class="ti{" l" if len(t)>8 else ""}">{t}</span><span class="dv"></span><span class="md">{md}</span><span class="bl">{bl}</span><span class="ul">THEPIANOBUTLER.COM</span></span></span>'
MA=cov('Scales','Major','Five fingers, chromatic,<br>all 12 majors'); MI=cov('Scales','Minor','Natural, harmonic, melodic,<br>all 12 minors'); CH=cov('Chords','A chord on every note','Thirds, triads, sevenths'); PD=cov('Practice Diary','12 weeks','Plan it, play it, tick it off')
NW=cov('Note Writer','Book 1','Around middle C',True)
OLD=r'<span class="cv (?:cream|white|n )[^>]*><span class="fr">.*?</span></span></span>(?=<span class="(?:cap|dl)|</div>)'
def page(f,L,more=()):
    s=open(f,encoding='utf-8').read(); i=[0]
    def one(m): i[0]+=1; return L[i[0]-1]
    s=re.sub(OLD,one,s); assert i[0]==len(L),(f,i)
    if '.cv.n{' in s: s=re.sub(r"/\* one cover for every book.*?\.cv\.n\.red \.ul\{color:#fffdf7\}\n",lambda m:CSS,s,flags=re.S)
    else: k=s.index('</style>'); s=s[:k]+CSS+s[k:]
    for a,b in more:
        if b not in s: assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(f,'w',encoding='utf-8').write(s); print(f,i[0])
R='../../'
page(R+'printables.html',[MA,MI,CH,PD])
page(R+'printables/scales.html',[MA,MI])
page(R+'printables/chords.html',[CH])
page(R+'printables/note-writer.html',[NW])
page(R+'printables/practice-diary.html',[PD],[('<b>Before the next lesson,</b> jot down','<b>At the end of the week,</b> jot down'),('Bring the diary to your lesson, or use it to plan your next week.','Use it to plan your next week, or bring the diary to your lesson.')])

# 10 Dec 2026 (nightly rooms run, Library): the diploma list pages, income plan step 3 (her OK 9 Dec 20:46).
# Baseline: _workspace/director/gsc-diploma-baseline-2026-12-10.md (Search Console, 28 days 10 Nov - 7 Dec).
# Same pattern as seo-intro-2026-11-30.py: a short page-specific section after #root, counts read from the
# page's own list, plus the exam's programme rules read from the boards' own syllabus PDFs on the Mac:
#   Trinity: Trinity/Syllabus/Classical Music Performance Diplomas Syllabus.pdf (online edition, March 2026),
#            pp. 10-13 (Recital: minimum two works; list, own choice or both; ATCL 32-38, LTCL 37-43, FTCL 42-48 min;
#            marks for ATCL and LTCL only) and p. 15 of the PDF's text (not required from memory).
#   ABRSM:   ABRSM/Syllabus/Performance LRSM and FRSM Qualification Specification from 2024 English.pdf, pp. 5, 11
#            (LRSM 45 min, FRSM 55 min, each +-10%; at least 50% from the published lists; Unit 2 written
#            2000/3500 words or spoken 10/17 min; lists valid from November 2023).
#   AMEB:    AMEB Syllabus/Piano Syllabus 2026.pdf, piano foreword p. 50 and pp. 79, 81 (AMusA 25-40 min,
#            LMusA 35-50 min, CertP 25-35 min; list rules; LMusA one complete work from memory) and the
#            time table (CertP piano exam 45 min; AMusA 50, LMusA 60).
# Dry run by default; --go writes. Idempotent (an old seo-intro block is replaced).
import re,collections,os,html,sys
GO='--go' in sys.argv
TCL='Trinity College London'
PAGES={
'Trinity/Diploma/piano-repertoire_trinity_atcl.html':dict(board=TCL,name='ATCL',full='ATCL (Associate of Trinity College London)',syl='2026',
  rules='The ATCL recital is 32 to 38 minutes of music, with at least two works. Trinity lets you take the whole programme from this list, mix listed and own-choice pieces, or play only own-choice pieces (unlisted works need Trinity\'s programme approval). A written programme and the planning of the programme are marked too (4 of 100 marks); nothing has to be played from memory.',
  src='Source: Trinity\'s Classical Music Performance Diplomas syllabus (online edition, March 2026).',
  near=[('LTCL piano','Trinity/Diploma/piano-repertoire_trinity_ltcl.html'),('FTCL piano','Trinity/Diploma/piano-repertoire_trinity_ftcl.html'),('Trinity Grade 8','Trinity/G8/piano-repertoire_trinity_g8.html'),('ABRSM LRSM','ABRSM/Diploma/piano-repertoire_abrsm_lrsm.html'),('AMEB AMusA','AMusA/piano-repertoire_amusa.html')]),
'Trinity/Diploma/piano-repertoire_trinity_ltcl.html':dict(board=TCL,name='LTCL',full='LTCL (Licentiate of Trinity College London)',syl='2026',
  rules='The LTCL recital is 37 to 43 minutes of music, with at least two works. Trinity lets you take the whole programme from this list, mix listed and own-choice pieces, or play only own-choice pieces (unlisted works need Trinity\'s programme approval). A written programme and the planning of the programme are marked too (4 of 100 marks); nothing has to be played from memory.',
  src='Source: Trinity\'s Classical Music Performance Diplomas syllabus (online edition, March 2026).',
  near=[('ATCL piano','Trinity/Diploma/piano-repertoire_trinity_atcl.html'),('FTCL piano','Trinity/Diploma/piano-repertoire_trinity_ftcl.html'),('Trinity Grade 8','Trinity/G8/piano-repertoire_trinity_g8.html'),('ABRSM LRSM','ABRSM/Diploma/piano-repertoire_abrsm_lrsm.html'),('AMEB LMusA','LMusA/piano-repertoire_lmusa.html')]),
'Trinity/Diploma/piano-repertoire_trinity_ftcl.html':dict(board=TCL,name='FTCL',full='FTCL (Fellowship of Trinity College London)',syl='2026',
  rules='The FTCL recital is 42 to 48 minutes of music, with at least two works. Trinity lets you take the whole programme from this list, mix listed and own-choice pieces, or play only own-choice pieces (unlisted works need Trinity\'s programme approval). FTCL is not given marks (Trinity marks ATCL and LTCL only), and nothing has to be played from memory.',
  src='Source: Trinity\'s Classical Music Performance Diplomas syllabus (online edition, March 2026).',
  near=[('ATCL piano','Trinity/Diploma/piano-repertoire_trinity_atcl.html'),('LTCL piano','Trinity/Diploma/piano-repertoire_trinity_ltcl.html'),('ABRSM FRSM','ABRSM/Diploma/piano-repertoire_abrsm_frsm.html'),('AMEB LMusA','LMusA/piano-repertoire_lmusa.html')]),
'ABRSM/Diploma/piano-repertoire_abrsm_lrsm.html':dict(board='ABRSM',name='LRSM',full='LRSM (Licentiate of the Royal Schools of Music)',syl='valid from November 2023',
  rules='The LRSM performance is 45 minutes (plus or minus 10%), and at least half of the pieces must come from this published list; the rest may be own choice of the right standard. It is 80% of the diploma; the other 20% is Unit 2, Performance in Context: 2,000 written words or a 10-minute spoken video connected to your programme.',
  src='Source: ABRSM\'s Performance LRSM and FRSM Qualification Specification (from 2024).',
  near=[('ABRSM FRSM','ABRSM/Diploma/piano-repertoire_abrsm_frsm.html'),('ABRSM Grade 8','ABRSM/G8/piano-repertoire_abrsm_g8.html'),('Trinity LTCL','Trinity/Diploma/piano-repertoire_trinity_ltcl.html'),('AMEB LMusA','LMusA/piano-repertoire_lmusa.html')]),
'ABRSM/Diploma/piano-repertoire_abrsm_frsm.html':dict(board='ABRSM',name='FRSM',full='FRSM (Fellowship of the Royal Schools of Music)',syl='valid from November 2023',
  rules='The FRSM performance is 55 minutes (plus or minus 10%), and at least half of the pieces must come from this published list; the rest may be own choice of the right standard. It is 80% of the diploma; the other 20% is Unit 2, Research and Reflection: 3,500 written words or a 17-minute spoken video connected to your programme.',
  src='Source: ABRSM\'s Performance LRSM and FRSM Qualification Specification (from 2024).',
  near=[('ABRSM LRSM','ABRSM/Diploma/piano-repertoire_abrsm_lrsm.html'),('ABRSM Grade 8','ABRSM/G8/piano-repertoire_abrsm_g8.html'),('Trinity FTCL','Trinity/Diploma/piano-repertoire_trinity_ftcl.html'),('AMEB LMusA','LMusA/piano-repertoire_lmusa.html')]),
'AMusA/piano-repertoire_amusa.html':dict(board='AMEB',name='AMusA',full='AMusA (Associate in Music, Australia)',syl='2026 syllabus',
  rules='The AMusA program is 25 to 40 minutes, including gaps between pieces: one work from List A and at least three from Lists B, C or D, covering at least three styles or periods. The exam has two sections, the pieces and General Knowledge, with 50 minutes allowed in all.',
  src='Source: the AMEB Piano Syllabus 2026.',
  near=[('AMEB LMusA','LMusA/piano-repertoire_lmusa.html'),('AMEB Certificate of Performance','CertP/piano-repertoire_certp.html'),('AMEB Grade 8','G8/piano-repertoire_g8.html'),('Trinity ATCL','Trinity/Diploma/piano-repertoire_trinity_atcl.html')]),
'LMusA/piano-repertoire_lmusa.html':dict(board='AMEB',name='LMusA',full='LMusA (Licentiate in Music, Australia)',syl='2026 syllabus',
  rules='The LMusA program is 35 to 50 minutes at a concert standard, including gaps between pieces: one work from List A and at least three from Lists B, C or D, covering at least three styles or periods, and at least one complete work from memory. The exam has two sections, the pieces and General Knowledge, with 60 minutes allowed in all.',
  src='Source: the AMEB Piano Syllabus 2026.',
  near=[('AMEB AMusA','AMusA/piano-repertoire_amusa.html'),('AMEB Grade 8','G8/piano-repertoire_g8.html'),('Trinity LTCL','Trinity/Diploma/piano-repertoire_trinity_ltcl.html'),('ABRSM LRSM','ABRSM/Diploma/piano-repertoire_abrsm_lrsm.html')]),
'CertP/piano-repertoire_certp.html':dict(board='AMEB',name='Certificate of Performance',full='Certificate of Performance (the top of AMEB Level 2, after Grade 8)',syl='2026 syllabus',
  rules='The program is 25 to 35 minutes, including gaps between pieces: one work from each of Lists A, B, C and D, the rest from Lists A, C or D, covering at least three styles or periods. The exam has two sections, the pieces and General Knowledge, with 45 minutes allowed in all.',
  src='Source: the AMEB Piano Syllabus 2026.',
  near=[('AMEB Grade 8','G8/piano-repertoire_g8.html'),('AMEB AMusA','AMusA/piano-repertoire_amusa.html'),('AMEB LMusA','LMusA/piano-repertoire_lmusa.html')]),
}
FIX_DESC={'CertP/piano-repertoire_certp.html':(
 'Browse the full AMEB Certificate of Performance Piano repertoire for 2026. Lists A, B, C and D — 128 works. Level 2, 45-minute recital programme.',
 'Browse the full AMEB Certificate of Performance Piano repertoire for 2026. Lists A, B, C and D — 128 works. Level 2: a 25–35 minute program in a 45-minute exam.')}
def g(c): return c.lower().strip() not in ('anon.','anon','traditional','trad.') and '/' not in c and ' arr. ' not in c  # arrangements are not counted as composers
for p,d in PAGES.items():
    s=open(p,encoding='utf-8').read(); s0=s
    s=re.sub(r'\n?<!--seo-intro:start-->.*?<!--seo-intro:end-->','',s,flags=re.S)
    ns=s[s.index('<noscript>'):s.index('</noscript>')]
    lists=re.findall(r'<h2>(?:List )?([^<—]*?) — (\d+) pieces</h2>',ns)
    items=re.findall(r'<li><strong>([^<]*)</strong> — .*?\(([^,()]*), ([^()]*)\)(?:</em>)?</li>',ns)
    n=len(items); assert n==sum(int(b) for _,b in lists), (p,n,lists)
    eras=collections.Counter(e for _,e,_ in items); comp=collections.Counter(html.unescape(c).strip() for c,_,_ in items)
    top=[f'{c.title()} ({k})' for c,k in comp.most_common(6) if k>1 and g(c)][:3]
    nats=collections.Counter(x.strip() for _,_,x in items); nc=len([c for c in comp if g(c)])
    era_s=', '.join(f'{k} {e}' for e,k in eras.most_common(5))
    nat_s=', '.join(f'{x} ({k})' for x,k in nats.most_common(3))
    parts=[f'List {a.strip()} ({b})' for a,b in lists if a.strip()!='Open Pool']
    lst=(': '+', '.join(parts[:-1])+' and '+parts[-1]) if len(parts)>1 else ''
    root='../'*p.count('/')
    for _,h in d['near']: assert os.path.exists(h),h
    near=' · '.join(f'<a href="{root}{h}">{t}</a>' for t,h in d['near'])
    esc=lambda t: html.escape(t,quote=False)
    txt=(f'<!--seo-intro:start--><section style="max-width:900px;margin:28px auto 40px;padding:0 16px;font-family:Inter,system-ui,sans-serif;color:#26296b;font-size:15px;line-height:1.6">'
         f'<h2 style="font-size:18px;margin:0 0 6px">About the {d["board"]} {d["name"]} piano repertoire list</h2>'
         f'<p style="margin:0 0 6px">This page lists all {n} works on the {d["board"]} {esc(d["full"])} piano repertoire list ({d["syl"]}){lst}. '
         f'By period: {era_s}.'+(f' Composers with the most works: {", ".join(top)}.' if top else '')+f' {nc} composers in all, most often {nat_s}.</p>'
         f'<p style="margin:0 0 6px">{esc(d["rules"])} {esc(d["src"])} Always check the board\'s current syllabus before you enter.</p>'
         f'<p style="margin:0">Related lists: {near}</p></section><!--seo-intro:end-->')
    s=re.sub(r'(<div id="root"></div>)',lambda m:m.group(1)+'\n'+txt,s,count=1)
    if p in FIX_DESC:
        a,b=FIX_DESC[p]; assert s.count(a)==1 or s.count(b)==1,p; s=s.replace(a,b)
    print(p,n,'|',lst[:50],'|',era_s,'|',top,'|',nc,'|',nat_s,'| changed' if s!=s0 else '| same')
    if GO and s!=s0: open(p,'w',encoding='utf-8').write(s)

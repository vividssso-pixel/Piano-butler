#!/usr/bin/env python3
# Home band, line, footer and "New: the free Scales book" (her 10 Dec 17:11-17:12 and 20:43, relayed by the Director room).
# python3 patch.py <in.html> <out.html> : the same four changes for index.html and home-preview.html. Fails if any anchor is missing.
import sys
src, out = sys.argv[1], sys.argv[2]; s = open(src).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)
# (1) band navy: the Handbook cover navy (shelf --dk); only the band
rep('.pb-band{background:#26296b;box-shadow:0 0 0 100vmax #26296b;', '.pb-band{background:#1c1e4f;box-shadow:0 0 0 100vmax #1c1e4f;')
# (2) the line under Piano Butler names the three rooms; description and og:description gain a clause at the end
rep('<p className="kw">Piano exam repertoire lists for AMEB, ABRSM and Trinity, from the first grade to the diplomas.</p>',
    '<p className="kw">Piano exam repertoire lists for AMEB, ABRSM and Trinity, tools to learn and practise, and free books and sheets to print.</p>')
rep('<meta name="description" content="Search 4,500+ piano exam pieces across AMEB, ABRSM, and Trinity College London syllabuses. Filter by grade, era, composer, and nationality. Free for pianists and teachers.">',
    '<meta name="description" content="Search 4,500+ piano exam pieces across AMEB, ABRSM, and Trinity College London syllabuses. Filter by grade, era, composer, and nationality. Free for pianists and teachers, with practice tools and free printable books.">')
rep('<meta property="og:description" content="Search 4,500+ piano exam pieces across AMEB, ABRSM, and Trinity College London syllabuses. Free for pianists and teachers.">',
    '<meta property="og:description" content="Search 4,500+ piano exam pieces across AMEB, ABRSM, and Trinity College London syllabuses. Free for pianists and teachers, with practice tools and free printable books.">')
# (3) footer wording and three room links beside Contact and Privacy
rep('<div>Piano Butler is an independent repertoire reference tool. Syllabus information is sourced from publicly available AMEB, ABRSM, and Trinity syllabuses.</div>',
    '<div>Piano Butler is an independent site for piano exam repertoire, practice tools and free books and sheets. Syllabus information is sourced from publicly available AMEB, ABRSM, and Trinity syllabuses.</div>')
BTN = "{background:'#fff',border:'1px solid #cfcfe2',borderRadius:8,padding:'7px 18px',cursor:'pointer',color:'#6d6f9c',fontSize:12,fontWeight:600,letterSpacing:'0.02em',transition:'all 0.15s',textDecoration:'none',display:'inline-block'}"
HOV = "onMouseEnter={e=>{e.currentTarget.style.borderColor='#26296b';e.currentTarget.style.color='#26296b';}}\n                        onMouseLeave={e=>{e.currentTarget.style.borderColor='#cfcfe2';e.currentTarget.style.color='#6d6f9c';}}"
links = ''.join('''                    <a href="%s" style={%s}
                        %s>
                        %s
                    </a>
''' % (h, BTN, HOV, t) for h, t in [('/', 'Find pieces'), ('/practise.html?from=home-foot', 'Learn &amp; Practise'), ('/printables.html?from=home-foot', 'Books &amp; Sheets')])
rep("                <div style={{marginTop:12,display:'flex',gap:8,justifyContent:'center',flexWrap:'wrap'}}>\n                    <button onClick={()=>setShowContact(true)}",
    "                <div style={{marginTop:12,display:'flex',gap:8,justifyContent:'center',flexWrap:'wrap'}}>\n" + links + "                    <button onClick={()=>setShowContact(true)}")
# (4) one quiet line for the new free book, under the line, above "Pick a card"; counted like the cards (home_card)
rep('<p className="pk">Pick a card</p>',
    '''<a className="pb-new" href="/printables/scales.html?from=home-new" onClick={() => { try { gtag('event','home_card',{card:'new_scales'}); } catch(e){} }}><span>New</span> The free Scales book →</a>
                            <p className="pk">Pick a card</p>''')
rep('.pb-band .pk{font-size:13px;color:#a9aad4;margin:26px 0 24px;',
    '.pb-new{display:inline-flex;align-items:center;gap:8px;margin:14px auto 0;font-size:13.5px;font-weight:600;color:#f6b49f;text-decoration:none}.pb-new span{font-size:10.5px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#1c1e4f;background:#f6b49f;border-radius:999px;padding:2px 8px}.pb-new:hover,.pb-new:focus-visible{text-decoration:underline;outline:none}\n.pb-band .pk{font-size:13px;color:#a9aad4;margin:26px 0 24px;')
open(out, 'w').write(s); print('ok', out)

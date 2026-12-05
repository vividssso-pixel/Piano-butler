#!/usr/bin/env python3
# Home page, idea D (her "d 좋네", 4 Dec): a menu across the top (the same four sections as the Learn pages) and a
# feature band with the card deck above the entry cards. Prepared, not public:
#   python3 _workspace/home-learn-d-1204.py preview   writes home-preview.html (noindex) so she can look at the real thing
#   learn-go-public-1204.py applies the same change to index.html when she says go.
import os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if '_workspace' in os.path.abspath(__file__) else os.getcwd()
CSS = '''<style id="pb-learn-home">
.pb-topnav{display:flex;gap:20px;margin-left:18px;font-size:14px;font-weight:600;white-space:nowrap;overflow-x:auto;min-width:0}
.pb-topnav a{color:#26296b;text-decoration:none}.pb-topnav a.on{color:#e4572e}.pb-topnav a:focus-visible{outline:2px solid #e4572e;outline-offset:3px;border-radius:4px}
.pb-new{font-size:9px;font-weight:800;letter-spacing:.08em;color:#fff;background:#e4572e;border-radius:6px;padding:2px 5px;margin-left:5px;vertical-align:2px}
.pb-learnband{max-width:680px;margin:0 auto 14px;display:flex;align-items:center;gap:22px;background:#fffdf8;border:1.5px solid #26296b;border-radius:16px;padding:20px 24px;box-shadow:0 6px 16px rgba(38,41,107,.10);text-decoration:none;color:#26296b;transition:transform .15s,box-shadow .15s}
.pb-learnband:hover{transform:translateY(-2px);box-shadow:0 10px 22px rgba(38,41,107,.16)}
.pb-deck{flex:none;display:flex;padding-right:8px}
.pb-mc{position:relative;display:block;width:62px;height:87px;margin-left:-22px;background:#fffdf8;border:1px solid #d9d5c7;border-radius:7px;box-shadow:0 3px 8px rgba(38,41,107,.18)}
.pb-mc:first-child{margin-left:0}
.pb-mc i{position:absolute;left:6px;top:5px;font:700 10px/1 Georgia,serif;font-style:normal;text-align:center}
.pb-mc b{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;font-family:'Playfair Display',Georgia,serif;font-size:34px;font-weight:700;font-variant-numeric:lining-nums}
.pb-lb-tx{flex:1;min-width:0;display:block}
.pb-lb-k{display:block;font-size:11px;font-weight:800;letter-spacing:.1em;color:#e4572e}
.pb-lb-t{display:block;font-family:'Playfair Display',Georgia,serif;font-size:24px;font-weight:900;line-height:1.15;margin:3px 0 6px}
.pb-lb-d{display:block;font-size:13.5px;color:#6d6f9c;line-height:1.55}
.pb-lb-b{display:inline-block;margin-top:12px;background:#e4572e;color:#fff;font-weight:800;font-size:14px;border-radius:999px;padding:9px 18px}
header .pb-serif{white-space:nowrap}
@media (max-width:380px){header .pb-serif{display:none}.pb-topnav{margin-left:0}}
@media (max-width:640px){.pb-topnav{gap:10px;font-size:12px;margin-left:2px}.pb-topnav .pb-new{display:none}header .pb-serif{font-size:16px!important}.pb-learnband{flex-direction:column;align-items:flex-start;gap:14px;padding:18px 16px}.pb-lb-t{font-size:21px}}
</style>
'''
NAV = '''<nav className="pb-topnav" aria-label="Sections">
                        <a href="/" className="on">Find pieces</a>
                        <a href="/learn/">Learn<span className="pb-new">NEW</span></a>
                        <a href="/drills.html">Practise</a>
                        <a href="/printables/practice-diary.html">Print</a>
                    </nav>
                    '''
BAND = '''{/* Learn: the card deck (idea D, 4 Dec) */}
                        <a href="/learn/" className="pb-learnband" onClick={() => { try { gtag('event', 'home_learn_click'); } catch (e) {} }}>
                            <span className="pb-deck" aria-hidden="true">
                                <span className="pb-mc" style={{color:'#26296b',transform:'rotate(-8deg)'}}><i>1<br/>♯</i><b>1</b></span>
                                <span className="pb-mc" style={{color:'#d9482b',transform:'rotate(2deg)'}}><i>2<br/>♩</i><b>2</b></span>
                                <span className="pb-mc" style={{color:'#26296b',transform:'rotate(10deg)'}}><i>3<br/>♫</i><b>3</b></span>
                            </span>
                            <span className="pb-lb-tx">
                                <span className="pb-lb-k">NEW · FREE</span>
                                <span className="pb-lb-t">Learn piano theory, one card at a time</span>
                                <span className="pb-lb-d">Listen to the Butler and Clara, then check it with ten quick questions.</span>
                                <span className="pb-lb-b">Open the deck →</span>
                            </span>
                        </a>

                        '''
A_NAV = "<div style={{marginLeft:'auto',display:'flex',gap:8,alignItems:'center'}}>"
A_BAND = '{/* Two entry points */}'
A_CSS = '<style id="pb-staff-theme">'
A_ROW = '<a href="/">Home</a> | '
def apply(h):
    assert 'pb-learn-home' not in h, 'idea D is already in this page'
    for a in (A_NAV, A_BAND, A_CSS, A_ROW): assert h.count(a) == 1, ('anchor not found once', a[:40])
    h = h.replace(A_CSS, CSS + A_CSS).replace(A_NAV, NAV + A_NAV).replace(A_BAND, BAND + A_BAND)
    if '/learn/">Learn piano theory</a>' not in h: h = h.replace(A_ROW, A_ROW + '<a href="/learn/">Learn piano theory</a> | ')
    return h
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'preview':
    h = apply(open(R + '/index.html', encoding='utf-8').read()); a = '<meta name="robots" content="index, follow">'; assert h.count(a) == 1
    open(R + '/home-preview.html', 'w', encoding='utf-8').write(h.replace(a, '<meta name="robots" content="noindex, nofollow"><!-- preview of the home page with Learn (idea D); not public -->'))
    print('home-preview.html written (noindex). index.html is untouched.')

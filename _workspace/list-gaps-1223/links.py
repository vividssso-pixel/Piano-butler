#!/usr/bin/env python3
"""Composer links on the list pages that opened the wrong person, or no page (her 23 Dec 00:21 "계속 잔처리 부탁해").
Titles checked against Wikipedia's own API in Chrome, 23 Dec 2026. No page there -> a Wikipedia search, as the pages already do.
links.py <repo> [--write] [--with-g5]"""
import sys,re,subprocess,os
from urllib.parse import quote,unquote
repo=sys.argv[1]; W='--write' in sys.argv
PAGE={'Ernst_von_Dohányi':'Ernst_von_Dohnányi','Alexander_Alexandrov_(composer)':'Alexander_Vasilyevich_Alexandrov','T%C5%8Oru_Takemitsu':'Tōru_Takemitsu','Maté Seiber':'Mátyás_Seiber',
'Carl_Albert_Loeschhorn':'Carl_Albert_Löschhorn','Christian_Pezold':'Christian_Petzold_(composer)','Jean_Duvernoy':'Jean-Baptiste_Duvernoy','Henry_Lemoine_(musician)':'Henry_Lemoine','Samuel_Arnold':'Samuel_Arnold_(composer)',
'Arthur_Benjamin_(composer)':'Arthur_Benjamin','Ding_Shan-de':'Ding_Shande','Marianna_Martínez':'Marianna_Martines','Alexander_Ilynsky':'Alexander_Ilyinsky','Heinrich_Hofmann':'Heinrich_Hofmann_(composer)','George_Chadwick':'George_Whitefield_Chadwick',
'Frank_Martin':'Frank_Martin_(composer)','Spencer_Williams_(composer)':'Spencer_Williams','Luke_Evans':'Lindley_Evans','Michael_Hyde_(composer)':'Miriam_Hyde','Martin_Isaacs':'Mark_Isaacs','Mervyn_Hill':'Alfred_Hill_(composer)','Alfred_Hill':'Alfred_Hill_(composer)',
'Christopher_Norton_(composer)':'Christopher_Norton','Caroline_Norton':'Christopher_Norton','Chris_Norton':'Christopher_Norton','Ferdinand_Morton':'Jelly_Roll_Morton','Louis_Daquin':'Louis-Claude_Daquin','Johann_Tobias_Krebs':'Johann_Ludwig_Krebs',
'James+Bastien':'James_Bastien','Dave_Holland':'Dulcie_Holland','Michael_Easton':'Michael_Easton_(composer)','Paul_Williams':'Paul_Williams_(songwriter)','Richard_Edwards':'Ross_Edwards_(composer)','George_Forrest':'George_Forrest_(author)','Robert_Wright':'Robert_Wright_(musical_writer)',
'Klement_Slavícký':'Klement_Slavický','Anonymous_music':'Anonymous_work'}
FIND={'Kathryn_Bailey_(composer)':'Kerin Bailey','Kathryn_Bailey':'Kerin Bailey','Kerry_Bailey':'Kerin Bailey','Kerin_Bailey':'Kerin Bailey','Barbara_Durham':'Durham Australian','Bryn_Durham':'Durham Australian','Anthony_Handel':'Handel "Dreamboat blues"','Alvin_Handle':'Handel "Dreamboat blues"',
'Marc_Brandman':'Margaret Brandman','Clarissa_Bowman':'Bowman Australian','Mitch_Cornick':'Mike Cornick','Michael_Cornick':'Mike Cornick','Bill_Boyd':'Bill Boyd jazz','Billy_Miller':'Miller','Patrick_Hurley':'Hurley Australian','Michael_Gibson':'Gibson Australian','K._Olson':'Kevin Olson','Kevin_Olson_(composer)':'Kevin Olson',
'Richard_Keane':'Robert Keane Australian','Ros_Keane':'Robert Keane Australian','Tudor_Peter':'Peter-Horas','Greg_Smith_(composer)':'Smith Australian','Jessica_Terry':'Terry Australian','Jane_Pearson':'Pearson','Carron_Cowan':'Cowan Australian','Marjorie_Cowan':'Marie Cowan Waltzing Matilda','Stella_Greenaway':'Greenaway Australian',
'Serge_de_Jong':'de Jong Australian','Michael_Eagles':'Eagles Australian','Tao_Sang':'Sang Tong','Pamela_Wilcher':'Wilcher Australian','Christopher_McCombe':'Christine McCombe','James_Levitt_(composer)':'Levitt','Timothy_Brown_(composer)':'Brown Australian','Michael_Pollard_(composer)':'Pollard Australian','Karol_Monorosi':'Monorosi',
'Eduard_Hřádek':'Emil Hradecky','Inês_de_Souza_e_Cairos-Rego':'Iris de Cairos-Rego','Alasdair_Nicolson':'Alasdair Nicolson','Akira_Yuyama':'Akira Yuyama','Hermann_Wollenhaupt':'Hermann Wollenhaupt','Geoff_Russell-Smith':'Geoffry Russell-Smith','Jean-Louis_Gobbaerts':'Streabbog Gobbaerts','Robert_D._Vandall':'Robert Vandall',
'Elissa_Milne':'Elissa Milne','Carol_Barratt':'Carol Barratt','Michael_Hannan':'Michael Hannan Australian','Dennis_Alexander':'Dennis Alexander'}
norm=lambda s:unquote(s) if re.fullmatch(r'(?:[^%]|%[0-9A-Fa-f]{2})*',s) else s
fs=subprocess.check_output(['git','-C',repo,'ls-files','Prelim/*.html','G?/*.html','AMusA/*.html','LMusA/*.html','CertP/*.html','ABRSM/**/*.html','Trinity/**/*.html'],text=True).split('\n')
tot=0; used=set()
for f in fs:
    if not f or 'preview' in f or (f.startswith('G5/') and '--with-g5' not in sys.argv): continue
    t=open(os.path.join(repo,f),encoding='utf-8').read(); orig=t
    def sub(m):
        global tot
        k=norm(m[2])
        if k in PAGE: new='https://en.wikipedia.org/wiki/'+quote(PAGE[k],safe="_(),-.'")
        elif k in FIND: new='https://en.wikipedia.org/w/index.php?search='+quote(FIND[k]+' composer piano').replace('%20','+')
        else: return m[0]
        used.add(k); tot+=1; return m[1]+new+'"'
    t=t.replace('"HILL, M.":      "https://en.wikipedia.org/wiki/Alfred_Hill"','"HILL, M.":      "https://en.wikipedia.org/wiki/Mirrie_Hill"')  # Mirrie, not Alfred
    t2=re.sub(r'(:\s*")https?://en\.wikipedia\.org/wiki/([^"#?]+)"',sub,t)
    if t2!=orig:
        print(f, sum(a!=b for a,b in zip(orig.split('\n'),t2.split('\n'))),'lines')
        if W: open(os.path.join(repo,f),'w',encoding='utf-8').write(t2)
print('links changed',tot,'not found:',sorted((set(PAGE)|set(FIND))-used))

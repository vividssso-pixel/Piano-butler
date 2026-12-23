#!/usr/bin/env python3
"""Wrong keys / numbers in the AMEB lists, found by ameb_strict.py against the 2026 PDFs. ameb_fix.py <repo> [--write]"""
import sys,html
repo=sys.argv[1]; W='--write' in sys.argv
X={('G7/data_g7.js','G7/piano-repertoire_g7.html'):[('No 13 in B♭ major','No 7 in B♭ major'),('Andantino con moto No 8','Andantino con moto No 2 from Frühlingsblumen Op. 2B')],
('G7/data_g7_leisure.js','G7/piano-repertoire_g7.html'):[('Nocturne in G minor Op. 37 No 1/CT 109','Nocturne in G minor Op. 37 No 1/CT 118')],
('G8/data_g8.js','G8/piano-repertoire_g8.html'):[('Two musical sketches WoO 15','Two musical sketches WoO 19')],
('CertP/data_certp.js','CertP/piano-repertoire_certp.html'):[('Study (Moderato) in D major No 3 from 84','Study (Moderato) in D♭ major No 3 from 84'),('Polonaise in C minor Op. 26 No 1','Polonaise in C♯ minor Op. 26 No 1'),('Andante cantabile in F minor No 3','Andante cantabile in F♯ minor No 3')],
('AMusA/data_amusa.js','AMusA/piano-repertoire_amusa.html'):[('Sonata in A♭ minor D 537','Sonata in A minor D 537'),('Sonata in A major D 557','Sonata in A♭ major D 557'),('Sonata in A♭ major D 664','Sonata in A major D 664'),('Prelude and Fugue in A♭ major No. 7','Prelude and Fugue in A major No. 7'),('Etude in C minor No. 7 from Etudes Op. 25','Etude in C♯ minor No. 7 from Etudes Op. 25'),('Elégie in E minor No. 1','Elégie in E♭ minor No. 1'),('Prelude in G minor No. 12 from 13','Prelude in G♯ minor No. 12 from 13')],
('LMusA/data_lmusa.js','LMusA/piano-repertoire_lmusa.html'):[('E♭ major BWV 865','A minor BWV 865'),('E major BWV 865','A minor BWV 865'),('D♭ major BWV 874','D major BWV 874'),('Toccata in D♯ major BWV 912','Toccata in D major BWV 912'),('Intermezzo in E minor No. 6 from Klavier','Intermezzo in E♭ minor No. 6 from Klavier')]}
for (d,p),R in X.items():
    for f in(d,p):
        t=open(f'{repo}/{f}',encoding='utf-8',newline='').read()
        for a,b in R:
            k=t.count(a); t=t.replace(a,b)
            if k!=(1 if f==d else 2): print('COUNT',f,a,k)
        if f==d and 'No 7 in B♭ major' in t:
            i=t.index('No 7 in B♭ major'); t=t[:i]+t[i:].replace('"key": "C minor"','"key": "B♭ major"',1)
        if W: open(f'{repo}/{f}','w',encoding='utf-8',newline='').write(t)

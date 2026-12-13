# Cross-check: every page's RH / LH (both-hands table) against the open one-page scale fingering chart
# (printables/pdf/sheets/scale-fingering-chart.pdf, transcribed below) and its stated exceptions. From 14 Dec the fingers are read
# from the one keyboard per form (g.fn data-h r / l, in note order); the enharmonic twins are checked against their twin's row.
# Known and expected: G# minor melodic LH = the book's natural LH (Scales p. 37); the chart's footnote names only the natural.
# python3 check-fingers.py <repo root>
import re,html,glob,sys
def d(s): return [int(c) for c in s if c.isdigit()]
MAJ={'c':'123·12345|54321·321','d-flat':'23·1234·12|321·4321·3','d':'123·12345|54321·321','e-flat':'2·1234·123|321·4321·3','e':'123·12345|54321·321','f':'1234·1234|54321·321','g-flat':'234·123·12|4321·321·2','g':'123·12345|54321·321','a-flat':'23·123·123|321·4321·3','a':'123·12345|54321·321','b-flat':'2·123·1234|321·4321·3','b':'123·12345|4321·4321'}
HM={'c':'123·12345|54321·321','d':'123·12345|54321·321','e':'123·12345|54321·321','f':'1234·1234|54321·321','g':'123·12345|54321·321','a':'123·12345|54321·321','b':'123·12345|4321·4321','c-sharp':'23·123·123|321·4321·3','e-flat':'2·1234·123|21·4321·32','f-sharp':'23·123·123|4321·321·4','g-sharp':'23·123·123|321·4321·3','b-flat':'2·123·1234|21·321·432'}
EXC={('g-sharp','natural','L'):'321·321·43',('c-sharp','melodic','R'):'23·1234·12',('f-sharp','melodic','R'):'23·1234·12'}
bad=0; n=0
TW={('f-sharp','major'):'g-flat',('c-sharp','major'):'d-flat',('d-sharp','minor'):'e-flat',('a-sharp','minor'):'b-flat'}
for f in sorted(glob.glob(sys.argv[1]+'/printables/scale-*.html')):
    s=open(f).read(); sl=f.split('scale-')[1][:-5]; key,mode=sl.rsplit('-',1)
    key=TW.get((key,mode),key)
    for m in re.finditer(r'<div class="form"[^>]*data-form="(\w+)".*?<svg class="kb"(.*?)</svg>',s,re.S):
        form,sv=m.groups()
        rh=[int(x) for x in re.findall(r'<g class="fn" data-h="r"[^>]*>(?:<circle[^>]*/>)?<text[^>]*>(\d)</text>',sv)]
        lh=[int(x) for x in re.findall(r'<g class="fn" data-h="l"[^>]*>(?:<circle[^>]*/>)?<text[^>]*>(\d)</text>',sv)]
        n+=1
        exp=(MAJ if mode=='major' else HM)[key].split('|'); er,el=d(exp[0]),d(exp[1])
        if (key,form,'L') in EXC: el=d(EXC[(key,form,'L')])
        if (key,form,'R') in EXC: er=d(EXC[(key,form,'R')])
        ok = rh==er and lh==el
        if not ok: bad+=1; print('DIFF',sl,form,rh,er,lh,el)
print('forms checked:',n,'diffs:',bad)

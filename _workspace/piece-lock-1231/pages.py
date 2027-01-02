"""Puts the lock's line in the piece pages:  python3 pages.py <site root>   (again after a rebuild of a page; a page that has it is left alone)"""
import sys
P={'bach-sinfonia-13-a-minor-bwv-799':'bach-bwv799','beethoven-fur-elise':'beethoven-fur-elise','burgmuller-arabesque-op100-2':'burgmuller-arabesque','debussy-la-fille-aux-cheveux-de-lin':'debussy-flaxen-hair',
   'mozart-minuet-f-major-k2':'mozart-k2','mozart-rondo-d-major-k485':'mozart-k485','mozart-sonata-c-major-k545-first-movement':'mozart-k545-1','satie-gymnopedie-1':'satie-gymnopedie-1'}
# by the number of small pieces: up to 8 A$8, 9 to 18 A$12, 19 or more A$15 (her 1 Jan 2027); the shop's own prices are in migration Q
A={'mozart-k2':8,'burgmuller-arabesque':8,'mozart-k485':15}
for slug,i in P.items():
    for f in (slug,slug+'-practice'):
        p=f'{sys.argv[1]}/analysis/{f}.html'; s=open(p).read()
        if 'lib/pb-lock.js' in s: print('has it ',f); continue
        assert s.count('</style></head>')==1,f
        open(p,'w').write(s.replace('</style></head>',f'</style><script src="/lib/pb-lock.js?v=0102b" data-id="piece/{i}" data-price="A${A.get(i,12)}"></script></head>')); print('added  ',f)

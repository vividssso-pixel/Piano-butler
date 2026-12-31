"""Puts the calmer look in the piece pages that have the lock:  python3 look_pages.py <site root>   (again after a rebuild, after piece-lock-1231/pages.py)"""
import sys, glob
T='<link rel="stylesheet" href="/lib/pb-piece.css?v=1231"><script src="/lib/pb-piece.js?v=1231"></script>'; K='</style><script src="/lib/pb-lock.js'
for p in sorted(glob.glob(sys.argv[1]+'/analysis/*.html')):
    s=open(p).read()
    if K in s: open(p,'w').write(s.replace(K,'</style>'+T+K[8:],1)); print('added',p.split('/')[-1])

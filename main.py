import os,bisect,itertools
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f,=os.listdir(I);q=map(int,open(I+'/'+f).read().split());next(q);r=[]
for n in q:
 a=[]
 for x in itertools.islice(q,n):j=bisect.bisect_left(a,x);a[j:j+1]=x,
 r+=len(a),
open(O+'/'+f[:-2]+'out','w').write('\n'.join(map(str,r)))

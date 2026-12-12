import os,bisect
I=os.getenv('MAKEFUN_INPUT_DIR','/input');f,=os.listdir(I);o=open(I[:-5]+'output/'+f[:-2]+'out','w');r=[]
for l in[*open(I+'/'+f)][2::2]:
 a=[]
 for x in map(int,l.split()):j=bisect.bisect_left(a,x);a[j:j+1]=x,
 r+=len(a),
open(I[:-5]+'output/'+f[:-2]+'out','w').write('\n'.join(map(str,r)))

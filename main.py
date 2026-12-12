import os,bisect
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f,=os.listdir(I);o=open(I+'/'+f);next(o);r=''
for _,l in zip(o,o):
 a=[]
 for x in map(int,l.split()):j=bisect.bisect_left(a,x);a[j:j+1]=x,
 r+=f'{len(a)}\n'
open(O+'/'+f[:-2]+'out','w').write(r)

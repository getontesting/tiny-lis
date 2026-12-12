import os,bisect
I=os.getenv('MAKEFUN_INPUT_DIR','/input');f,=os.listdir(I);o=open(I[:-5]+'output/'+f[:-2]+'out','w')
for l in[*open(I+'/'+f)][2::2]:
 w=[]
 for x in map(int,l.split()):j=bisect.bisect_left(w,x);w[j:j+1]=x,
 print(len(w),file=o)

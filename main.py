import os,bisect
d=os.getenv('MAKEFUN_INPUT_DIR','/input');q,=os.listdir(d)
for l in[*open(d+'/'+q)][2::2]:
 a=[]
 for x in map(int,l.split()):j=bisect.bisect_left(a,x);a[j:j+1]=x,
 print(len(a),file=open(d[:-5]+'output/'+q[:-2]+'out','a'))

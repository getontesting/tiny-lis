import bisect,glob
f,=glob.glob('/input/*')
o=open(f.replace('in','out'),'w')
for l in [*open(f)][2::2]:
 n=[]
 for x in map(int,l.split()):k=bisect.bisect_left(n,x);n[k:k+1]=x,
 print(len(n),file=o)

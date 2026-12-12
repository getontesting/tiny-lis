import bisect,glob
f,=glob.glob('/input/*');o=open(f.replace('in','out'),'w')
for l in open(f).readlines()[2::2]:
 a=[]
 for x in map(int,l.split()):k=bisect.bisect_left(a,x);a[k:k+1]=x,
 print(len(a),file=o)

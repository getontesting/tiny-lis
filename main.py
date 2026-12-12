import sys,bisect
q=sys.stdin.read().split();j=1
for i in range(int(q[0])):
 n=int(q[j]);a=[]
 for x in map(int,q[j+1:j+n+1]):k=bisect.bisect_left(a,x);a[k:k+1]=x,
 j+=n+1
 print(len(a))
